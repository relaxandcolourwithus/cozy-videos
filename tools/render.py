import sys, math, json, subprocess, os, time
import numpy as np, cv2, cairocffi as cairo
import importlib
from helpers import *
import room

# usage: render.py <motif> video|stills [seconds...]
MOTIF = importlib.import_module('motifs.' + sys.argv[1])
REGIONS, ORDER, SHADE = MOTIF.REGIONS, MOTIF.ORDER, MOTIF.SHADE

FPS = 30
INTRO, COLOR_S, OUTRO_MOVE, HOLD = 1.0, 38.0, 1.2, 3.8
TOTAL_F = int(round((INTRO + COLOR_S + OUTRO_MOVE + HOLD) * FPS))
rng = np.random.default_rng(11)

def a8_from_bool(m):
    h, w = m.shape
    s = cairo.ImageSurface(cairo.FORMAT_A8, w, h)
    st = s.get_stride()
    a = np.ndarray((h, st), np.uint8, s.get_data())
    a[:, :w] = m.astype(np.uint8) * 255
    s.mark_dirty()
    return s

def zigzag(mask, ox, oy, ang, sp):
    """mask: bool crop; returns list of runs [(p0,p1)] in global coords forming a zigzag."""
    h, w = mask.shape
    ux, uy = math.cos(ang), math.sin(ang)
    vx, vy = -uy, ux
    corners = [(0, 0), (w, 0), (0, h), (w, h)]
    vs = [x * vx + y * vy for x, y in corners]
    us = [x * ux + y * uy for x, y in corners]
    runs = []
    v = min(vs) + sp * 0.5
    ts = np.arange(min(us) - 2, max(us) + 2, 2.0)
    while v < max(vs):
        xs = ts * ux + v * vx; ys = ts * uy + v * vy
        ok = (xs >= 0) & (xs < w) & (ys >= 0) & (ys < h)
        hit = np.zeros_like(ok)
        hit[ok] = mask[ys[ok].astype(int), xs[ok].astype(int)]
        idx = np.nonzero(hit)[0]
        if len(idx):
            a, b = ts[idx[0]] - 2, ts[idx[-1]] + 2
            p0 = (a * ux + v * vx + ox, a * uy + v * vy + oy)
            p1 = (b * ux + v * vx + ox, b * uy + v * vy + oy)
            if len(runs) % 2: p0, p1 = p1, p0
            runs.append((p0, p1))
        v += sp
    # jitter
    out = []
    for p0, p1 in runs:
        j = rng.normal(0, 1.2, 4)
        out.append(((p0[0] + j[0], p0[1] + j[1]), (p1[0] + j[2], p1[1] + j[3])))
    return out

def build():
    lm = label_map(REGIONS)
    names = [r[0] for r in REGIONS]
    passes = []   # dict(region, kind, runs, width, color, target, ox, oy, mask)
    k3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    for name in ORDER:
        i = names.index(name)
        _, fn, col, sh, _d = REGIONS[i]
        full = (lm == i + 1).astype(np.uint8)
        ys, xs = np.nonzero(full)
        pad = 8
        x0, x1 = max(0, xs.min() - pad), min(W, xs.max() + pad)
        y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad)
        crop = full[y0:y1, x0:x1]
        dil = cv2.dilate(crop, k3) > 0
        msurf = a8_from_bool(dil)
        area = crop.sum()
        width = 40 if area > 60000 else (30 if area > 4000 else 20)
        sp = width * 0.95
        ncomp, lab, stats, cents = cv2.connectedComponentsWithStats(crop)
        comps = [j for j in range(1, ncomp) if stats[j, cv2.CC_STAT_AREA] > 20]
        # order components by nearest neighbour
        order = []; cur = None
        rem = comps[:]
        while rem:
            if cur is None: j = min(rem, key=lambda j: cents[j][0] + cents[j][1])
            else: j = min(rem, key=lambda j: (cents[j][0] - cur[0]) ** 2 + (cents[j][1] - cur[1]) ** 2)
            rem.remove(j); order.append(j); cur = cents[j]
        ang = rng.uniform(0.45, 0.95) * (1 if rng.random() < 0.6 else -1)
        base_runs = []
        comp_runs = []
        for j in order:
            m = cv2.dilate((lab == j).astype(np.uint8), k3) > 0
            r = zigzag(m, x0, y0, ang, sp)
            comp_runs.append(r); base_runs += r
        tw, th = x1 - x0, y1 - y0
        tgt = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw, th)
        c = cairo.Context(tgt); c.translate(-x0, -y0)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        rgb = hexc(col)
        def paint_runs(c, runs, rgb, alpha, wd):
            c.set_line_width(wd)
            for p0, p1 in runs:
                c.set_source_rgba(*rgb, alpha); c.move_to(*p0); c.line_to(*p1); c.stroke()
        # light even base so no paper gaps, then streaky strokes
        c.save(); c.identity_matrix(); c.set_source_rgba(*rgb, 0.5); c.mask_surface(msurf, 0, 0); c.restore()
        paint_runs(c, base_runs, rgb, 0.4, width)
        c.identity_matrix(); c.set_operator(cairo.OPERATOR_DEST_IN); c.set_source_surface(msurf, 0, 0); c.paint()
        for r in comp_runs:
            passes.append(dict(name=name, runs=r, width=width, color=rgb, target=tgt, ox=x0, oy=y0, mask=msurf))
        if sh:
            (dx, dy), frac = SHADE[name]
            tgt2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw, th)
            c2 = cairo.Context(tgt2); c2.set_source_surface(tgt, 0, 0); c2.paint()
            yy, xx = np.mgrid[0:th, 0:tw]
            shm_all = np.zeros((th, tw), bool)
            shade_runs = []
            ang2 = ang + (0.5 if ang < 0 else -0.5) + math.pi / 2 * 0.0
            for j in order:
                m = lab == j
                p = (xx * dx + yy * dy)
                thr = np.quantile(p[m], 1 - frac)
                # wavy boundary
                wav = 6 * np.sin((xx * dy - yy * dx) * 0.045)
                shm = m & (p + wav > thr)
                shm = cv2.dilate(shm.astype(np.uint8), k3) > 0
                shm &= dil
                shm_all |= shm
                shade_runs.append(zigzag(shm, x0, y0, -ang * 0.8 + 0.3, width * 0.7))
            shsurf = a8_from_bool(shm_all)
            grp = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw, th)
            cg = cairo.Context(grp); cg.translate(-x0, -y0); cg.set_line_cap(cairo.LINE_CAP_ROUND)
            for r in shade_runs: paint_runs(cg, r, hexc(sh), 0.42, width * 0.95)
            cg.identity_matrix(); cg.set_operator(cairo.OPERATOR_DEST_IN); cg.set_source_surface(shsurf, 0, 0); cg.paint()
            c2.set_source_surface(grp, 0, 0); c2.paint()
            for r in shade_runs:
                if r: passes.append(dict(name=name + '_sh', runs=r, width=width, color=hexc(sh), target=tgt2, ox=x0, oy=y0, mask=msurf))
    passes = [p for p in passes if p['runs']]
    for p in passes:
        pts = [p['runs'][0][0]]
        for p0, p1 in p['runs']:
            pts.append(p0); pts.append(p1)
        pts = np.array(pts[1:], float)
        seg = np.hypot(*np.diff(pts, axis=0).T)
        p['pts'] = pts; p['cum'] = np.concatenate([[0], np.cumsum(seg)]); p['len'] = p['cum'][-1]
    return passes

def timeline(passes):
    start_pos = (W + 120, H - 250)
    travel = []; pos = start_pos
    for p in passes:
        d = math.dist(pos, p['pts'][0]); travel.append(d); pos = p['pts'][-1]
    tr_frames = [min(7, max(2, d / 110)) for d in travel]
    tr_frames[0] = INTRO * FPS
    total_len = sum(p['len'] for p in passes)
    avail = COLOR_S * FPS - sum(tr_frames[1:])
    lo, hi = 1.0, 5000.0
    for _ in range(60):
        speed = (lo + hi) / 2
        need = sum(max(3, p['len'] / speed) for p in passes)
        if need > avail: lo = speed
        else: hi = speed
    ev = []; t = 0; pos = start_pos
    for p, tf in zip(passes, tr_frames):
        ev.append(('move', t, t + tf, pos, tuple(p['pts'][0]), p['color']))
        t += tf
        df = max(3, p['len'] / speed)
        ev.append(('draw', t, t + df, p))
        t += df; pos = tuple(p['pts'][-1])
    ev.append(('move', t, t + OUTRO_MOVE * FPS, pos, (W + 200, H + 300), passes[-1]['color']))
    print('total len', int(total_len), 'travel frames', int(sum(tr_frames)))
    print('speed px/frame %.1f, colour end at %.1fs' % (speed, t / FPS))
    return ev

def sub_poly(p, d0, d1):
    pts, cum = p['pts'], p['cum']
    def at(d):
        k = np.searchsorted(cum, d) - 1; k = min(max(k, 0), len(pts) - 2)
        f = (d - cum[k]) / max(1e-6, cum[k + 1] - cum[k])
        return pts[k] + (pts[k + 1] - pts[k]) * f, k
    a, ka = at(d0); b, kb = at(d1)
    return [a] + [pts[k] for k in range(ka + 1, kb + 1)] + [b]

def smooth(x): return x * x * (3 - 2 * x)

def main(mode):
    t0 = time.time()
    bg = room.static_background(); lines = line_layer(REGIONS); glow = room.glow_surface(); snow = room.Snow(rng); fg = room.foreground()
    passes = build()
    ev = timeline(passes)
    # every straight marker stroke with its timing, for the sound design
    strokes = []
    for e in ev:
        if e[0] != 'draw': continue
        p = e[3]; s0, s1 = e[1] / FPS, e[2] / FPS
        cum, pts = p['cum'], p['pts']
        for k in range(len(pts) - 1):
            a = s0 + (s1 - s0) * cum[k] / p['len']; b = s0 + (s1 - s0) * cum[k + 1] / p['len']
            strokes.append(dict(t0=round(a, 4), t1=round(b, 4), len=round(float(cum[k + 1] - cum[k]), 1),
                                w=p['width'], x=round(float((pts[k][0] + pts[k + 1][0]) / 2 / W), 3), first=(k == 0)))
    json.dump(strokes, open('strokes.json', 'w'))
    ends = {}
    for e in ev:
        if e[0] == 'draw': ends[e[3]['name']] = e[2]
    snow_clip = getattr(MOTIF, 'page_snow_clip', None)
    sky_end = ends.get(getattr(MOTIF, 'PAGE_SNOW_AFTER', ''), 1e9)
    flame_end = ends.get(getattr(MOTIF, 'PAGE_GLOW_AFTER', ''), 1e9)
    # snowflakes in the window (page coords)
    flakes = [dict(x=rng.uniform(180, 660), y=rng.uniform(40, 580), v=rng.uniform(0.6, 1.6), r=rng.uniform(2.2, 5.0),
                   ph=rng.uniform(0, 6.28), sw=rng.uniform(4, 12)) for _ in range(85)]
    print('built', len(passes), 'passes in %.1fs' % (time.time() - t0))
    color = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cc = cairo.Context(color)
    scratch = cairo.ImageSurface(cairo.FORMAT_A8, W, H)
    sc = cairo.Context(scratch); sc.set_line_cap(cairo.LINE_CAP_ROUND); sc.set_line_join(cairo.LINE_JOIN_ROUND)
    frame = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fc = cairo.Context(frame)
    stills = {int(float(s) * FPS) for s in sys.argv[3:]} if mode == 'stills' else set()
    proc = None
    if mode == 'video':
        proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
                                 '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                                 '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'video_tmp.mp4'], stdin=subprocess.PIPE)
    pen_log = []
    pen = (W + 120, H - 250); pen_col = passes[0]['color']; lifted = 1.0
    flick_noise = np.cumsum(rng.normal(0, 0.18, TOTAL_F + 10));
    last = max(stills) if stills else TOTAL_F - 1
    for f in range(TOTAL_F):
        ta, tb = f, f + 1
        moving_len = 0.0; down = False
        for e in ev:
            if e[2] <= ta or e[1] >= tb: continue
            if e[0] == 'draw':
                p = e[3]
                d0 = (max(ta, e[1]) - e[1]) / (e[2] - e[1]) * p['len']
                d1 = (min(tb, e[2]) - e[1]) / (e[2] - e[1]) * p['len']
                if d1 <= d0: continue
                poly = sub_poly(p, d0, d1)
                arr = np.array(poly); w = p['width']
                bx0, by0 = arr.min(0) - w; bx1, by1 = arr.max(0) + w
                sc.save(); sc.rectangle(bx0, by0, bx1 - bx0, by1 - by0); sc.clip()
                sc.set_operator(cairo.OPERATOR_CLEAR); sc.paint()
                sc.set_operator(cairo.OPERATOR_OVER); sc.set_source_rgba(0, 0, 0, 1); sc.set_line_width(w * 1.08)
                sc.move_to(*poly[0])
                for q in poly[1:]: sc.line_to(*q)
                sc.stroke()
                sc.set_operator(cairo.OPERATOR_IN); sc.set_source_surface(p['mask'], p['ox'], p['oy']); sc.paint()
                sc.restore()
                cc.save(); cc.rectangle(bx0, by0, bx1 - bx0, by1 - by0); cc.clip()
                cc.set_operator(cairo.OPERATOR_SOURCE); cc.set_source_surface(p['target'], p['ox'], p['oy'])
                cc.mask_surface(scratch, 0, 0); cc.restore()
                pen = tuple(poly[-1]); pen_col = p['color']; lifted = 0.0; down = True; moving_len += d1 - d0
            else:
                _, s0, s1, a, b, col = e
                u = smooth(min(1, (tb - s0) / (s1 - s0)))
                newpen = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
                lifted = math.sin(math.pi * u) if f > INTRO * FPS else min(1, (s1 - tb) / 8)
                pen = newpen; pen_col = col
        pen_log.append([round(moving_len, 1), int(down)])
        if mode == 'stills' and f not in stills:
            if f > last: break
            continue
        fc.set_operator(cairo.OPERATOR_SOURCE); fc.set_source_surface(bg); fc.paint()
        fc.set_operator(cairo.OPERATOR_MULTIPLY); fc.set_source_surface(color); fc.paint()
        # falling snow behind the window lines, fades in once the sky is coloured
        sa = min(1.0, max(0.0, (f - sky_end) / 30))
        if sa > 0 and snow_clip:
            fc.save(); fc.set_matrix(page_matrix()); fc.set_operator(cairo.OPERATOR_OVER)
            fc.new_path(); snow_clip(fc); fc.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fc.clip()
            tt = f / FPS
            for fk in flakes:
                yy = 30 + (fk['y'] + tt * 38 * fk['v']) % 560
                xx = fk['x'] + fk['sw'] * math.sin(tt * 0.9 * fk['v'] + fk['ph'])
                fc.set_source_rgba(1, 1, 1, 0.35 * sa); fc.arc(xx, yy, fk['r'] * 1.8, 0, 2 * math.pi); fc.fill()
                fc.set_source_rgba(1, 1, 1, 0.9 * sa); fc.arc(xx, yy, fk['r'], 0, 2 * math.pi); fc.fill()
            fc.restore()
        fc.set_operator(cairo.OPERATOR_OVER); fc.set_source_surface(lines); fc.paint()
        fl = 0.82 + 0.18 * math.sin(flick_noise[f]) * 0.6 + 0.08 * math.sin(f * 0.9)
        fc.set_source_surface(glow); fc.paint_with_alpha(min(1, max(0.5, fl)))
        room.draw_dynamic(fc, f / FPS, f, fl, snow, fg)
        ga = min(1.0, max(0.0, (f - flame_end) / 20))
        if ga > 0:
            fx, fy = to_screen(*MOTIF.PAGE_GLOW)
            g = cairo.RadialGradient(fx, fy, 0, fx, fy, 150)
            g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.55 * ga * fl); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
            fc.set_source(g); fc.arc(fx, fy, 150, 0, 2 * math.pi); fc.fill()
        if pen[0] < W + 60 and pen[1] < H + 60 or True:
            wob = 0.04 * math.sin(f * 0.37)
            draw_marker(fc, pen[0], pen[1], 0.78 + wob, pen_col, lifted=lifted)
        frame.flush()
        if mode == 'video':
            proc.stdin.write(bytes(frame.get_data()))
        else:
            frame.write_to_png(f'still_{f:04d}.png')
    if proc:
        proc.stdin.close(); rc = proc.wait()
        if rc == 0: os.replace('video_tmp.mp4', 'video.mp4')
    json.dump(pen_log, open('pen_log.json', 'w'))
    print('done in %.1fs' % (time.time() - t0), 'frames', TOTAL_F)

if __name__ == '__main__':
    main(sys.argv[2])
