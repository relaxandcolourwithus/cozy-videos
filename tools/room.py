"""The room: a real window with snowfall outside, a sill with candles, a wooden table with the page."""
import math
import numpy as np
import cv2
import cairocffi as cairo
from helpers import *

# window geometry (screen px)
WIN = dict(x0=70, x1=1010, y1=560, fw=30)
IN_X0, IN_X1, IN_Y0, IN_Y1 = 100, 980, 0, 530
MUL_X, MUL_Y = (528, 552), (250, 270)
PANES = [(IN_X0, IN_Y0, MUL_X[0], MUL_Y[0]), (MUL_X[1], IN_Y0, IN_X1, MUL_Y[0]),
         (IN_X0, MUL_Y[1], MUL_X[0], IN_Y1), (MUL_X[1], MUL_Y[1], IN_X1, IN_Y1)]
SILL_Y = 530
TABLE_Y = 635
CANDLES = [(872, 572, 74, 128), (958, 572, 54, 82)]   # x centre, base y, width, height
BULBS = []
for i in range(15):
    x = IN_X0 + 25 + i * (IN_X1 - IN_X0 - 50) / 14
    y = 38 + 26 * math.sin(math.pi * ((x - IN_X0) % 300) / 300)
    BULBS.append((x, y + 16, ['#f4c552', '#e9775f', '#9cc48a', '#f7e0a0'][i % 4]))

def panes_path(c):
    for x0, y0, x1, y1 in PANES:
        c.rectangle(x0, y0, x1 - x0, y1 - y0)

def _outside(c, rng):
    g = cairo.LinearGradient(0, 0, 0, IN_Y1)
    g.add_color_stop_rgb(0, *hexc('#16233d')); g.add_color_stop_rgb(0.7, *hexc('#2e4468')); g.add_color_stop_rgb(1, *hexc('#4a6189'))
    c.set_source(g); c.rectangle(IN_X0, 0, IN_X1 - IN_X0, IN_Y1); c.fill()
    # moon glow
    mx, my = 760, 120
    gl = cairo.RadialGradient(mx, my, 0, mx, my, 160)
    gl.add_color_stop_rgba(0, 1, 0.96, 0.8, 0.35); gl.add_color_stop_rgba(1, 1, 0.96, 0.8, 0)
    c.set_source(gl); c.arc(mx, my, 160, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc('#f8ecc4')); c.arc(mx, my, 34, 0, 2 * math.pi); c.fill()
    # far hills
    c.set_source_rgb(*hexc('#8ea3c4'))
    c.move_to(IN_X0, 380); c.curve_to(300, 330, 450, 350, 600, 380); c.curve_to(750, 340, 880, 345, IN_X1, 370)
    c.line_to(IN_X1, IN_Y1); c.line_to(IN_X0, IN_Y1); c.close_path(); c.fill()
    # pines far
    for i in range(16):
        x = IN_X0 + rng.uniform(0, IN_X1 - IN_X0); y = 395 + rng.uniform(-10, 15); s = rng.uniform(0.5, 0.9)
        c.set_source_rgb(*hexc('#2c4156'))
        for k in range(3):
            t = y - 70 * s + k * 20 * s; hw = (14 + k * 8) * s
            p_poly(c, [(x, t), (x + hw, t + 34 * s), (x - hw, t + 34 * s)]); c.fill()
        c.set_source_rgba(0.9, 0.94, 1, 0.8)
        p_poly(c, [(x, y - 70 * s), (x + 6 * s, y - 58 * s), (x - 6 * s, y - 58 * s)]); c.fill()
    # little houses with warm windows
    for hx, hy, hw, hh in ((210, 430, 90, 60), (330, 445, 70, 50), (690, 425, 100, 65), (830, 445, 75, 48)):
        c.set_source_rgb(*hexc('#3b3f55')); c.rectangle(hx, hy, hw, hh); c.fill()
        c.set_source_rgb(*hexc('#e9eef7')); p_poly(c, [(hx - 12, hy + 4), (hx + hw / 2, hy - 38), (hx + hw + 12, hy + 4)]); c.fill()
        for wx in (hx + hw * 0.22, hx + hw * 0.6):
            gl = cairo.RadialGradient(wx + 8, hy + 26, 0, wx + 8, hy + 26, 40)
            gl.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.45); gl.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
            c.set_source(gl); c.arc(wx + 8, hy + 26, 40, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(*hexc('#ffd37a')); c.rectangle(wx, hy + 16, 16, 18); c.fill()
    # snowy ground
    c.set_source_rgb(*hexc('#dfe7f3'))
    c.move_to(IN_X0, 470); c.curve_to(350, 440, 600, 480, IN_X1, 455); c.line_to(IN_X1, IN_Y1); c.line_to(IN_X0, IN_Y1); c.close_path(); c.fill()
    c.set_source_rgba(0.75, 0.82, 0.92, 0.6)
    c.move_to(IN_X0, 500); c.curve_to(400, 485, 650, 510, IN_X1, 495); c.line_to(IN_X1, IN_Y1); c.line_to(IN_X0, IN_Y1); c.close_path(); c.fill()

def _frost(c):
    for x0, y0, x1, y1 in PANES:
        for cx, cy in ((x0, y1), (x1, y1)):
            g = cairo.RadialGradient(cx, cy, 0, cx, cy, 120)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.55); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
        # snow resting on the bottom of the pane
        c.set_source_rgb(*hexc('#f2f5fa'))
        c.move_to(x0, y1); c.curve_to(x0 + 40, y1 - 16, x0 + 90, y1 - 6, (x0 + x1) / 2, y1 - 10)
        c.curve_to(x1 - 90, y1 - 14, x1 - 40, y1 - 4, x1, y1 - 12); c.line_to(x1, y1); c.close_path(); c.fill()

def _wood(h, w, base, seed, plank_w=270, vertical=True):
    rng = np.random.default_rng(seed)
    img = np.zeros((h, w, 3), np.float32)
    y = np.arange(h, dtype=np.float32)[:, None]
    for p in range(w // plank_w + 1):
        x0 = p * plank_w; x1 = min(w, x0 + plank_w)
        if x1 <= x0: continue
        tone = 1 + rng.uniform(-0.09, 0.09)
        xs = np.arange(x0, x1, dtype=np.float32)[None, :]
        grain = np.zeros((h, x1 - x0), np.float32)
        for _ in range(9):
            f = rng.uniform(0.02, 0.08); ph = rng.uniform(0, 6.28); amp = rng.uniform(3, 12)
            cx = rng.uniform(x0, x1)
            d = np.abs(xs - cx - amp * np.sin(y * f * 0.05 + ph))
            grain += np.exp(-d / rng.uniform(2, 6)) * rng.uniform(0.04, 0.10)
        img[:, x0:x1] = np.array(base, np.float32) * tone * (1 - grain)[..., None]
        img[:, max(0, x0 - 2):x0 + 2] *= 0.6
    noise = cv2.resize(rng.normal(0, 3, (max(1, h // 4), w // 4)).astype(np.float32), (w, h))
    img += noise[..., None]
    return img

def static_background(props_markers=True):
    rgb = np.zeros((H, W, 3), np.float32)
    rgb[TABLE_Y:] = _wood(H - TABLE_Y, W, [92, 62, 41], 3)
    # wall: warm plaster lit by the candles
    yy, xx = np.mgrid[0:TABLE_Y, 0:W].astype(np.float32)
    d = np.sqrt((xx - 880) ** 2 + (yy - 430) ** 2)
    wall = np.array([86, 62, 50], np.float32)[None, None] * (0.75 + 0.45 * np.exp(-d / 500))[..., None]
    rgb[:TABLE_Y] = wall
    # table vignette (darker far from candle and at bottom)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.5 * (((xx - W / 2) / W) ** 2 * 1.6 + ((yy - 1150) / H) ** 2 * 1.8)
    rgb[TABLE_Y:] *= np.clip(v[TABLE_Y:], 0.5, 1)[..., None]
    rgb = np.clip(rgb, 0, 255).astype(np.uint8)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    a[..., 0] = rgb[..., 2]; a[..., 1] = rgb[..., 1]; a[..., 2] = rgb[..., 0]; a[..., 3] = 255
    s.mark_dirty()
    c = cairo.Context(s)
    rng = np.random.default_rng(21)
    # window outside + frost
    c.save(); panes_path(c); c.clip(); _outside(c, rng); _frost(c); c.restore()
    # frame (wood, painted cream)
    fx0, fx1, fy1, fw = WIN['x0'], WIN['x1'], WIN['y1'], WIN['fw']
    c.set_source_rgb(*hexc('#d9c7aa'))
    c.rectangle(fx0, 0, fx1 - fx0, fy1); panes_path(c); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.set_source_rgba(0, 0, 0, 0.18)
    for x0, y0, x1, y1 in PANES:  # inner shadow lines
        c.rectangle(x0, y0, x1 - x0, 4); c.rectangle(x0, y0, 4, y1 - y0); c.fill()
    # sill
    g = cairo.LinearGradient(0, SILL_Y, 0, TABLE_Y)
    g.add_color_stop_rgb(0, *hexc('#b98a5e')); g.add_color_stop_rgb(0.62, *hexc('#a27349')); g.add_color_stop_rgb(0.63, *hexc('#6f4a2e')); g.add_color_stop_rgb(1, *hexc('#4d3220'))
    c.set_source(g); c.rectangle(30, SILL_Y, W - 60, TABLE_Y - SILL_Y); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(0, TABLE_Y, W, 10); c.fill()
    # fairy light wire
    c.set_source_rgb(0.12, 0.1, 0.08); c.set_line_width(2.2)
    c.move_to(IN_X0 - 10, 30)
    for i, (x, y, col) in enumerate(BULBS):
        c.line_to(x, y - 14)
    c.line_to(IN_X1 + 10, 30); c.stroke()
    # page shadow + paper
    c.set_matrix(page_matrix())
    for i in range(14):
        c.set_source_rgba(0, 0, 0, 0.035)
        p_rect(c, 4 + i * 0.6, 8 + i * 0.9, PAGE_W + 6 - i * 1.2, PAGE_H + 4 - i * 1.2, 10); c.fill()
    c.set_source_rgb(*hexc('#efe6d6')); p_rect(c, 6, 6, PAGE_W, PAGE_H, 4); c.fill()
    c.set_source_rgb(*hexc('#fbf6ec')); p_rect(c, 0, 0, PAGE_W, PAGE_H, 4); c.fill()
    c.identity_matrix()
    s.flush()
    # paper texture
    n = cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 0.8), (W, H))
    lm = page_mask()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    f = np.where(lm, 1 + 0.018 * n, 1.0)
    for ch in range(3):
        a[:, :, ch] = np.clip(a[:, :, ch] * f, 0, 255).astype(np.uint8)
    s.mark_dirty()
    c = cairo.Context(s)
    # table props: fir sprig with berries top-left, markers bottom
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    bx, by, ang, L = -20, 700, 0.12, 190
    ex, ey = bx + L * math.cos(ang), by + L * math.sin(ang)
    c.set_source_rgb(*hexc('#5a3e2a')); c.set_line_width(5); c.move_to(bx, by); c.line_to(ex, ey); c.stroke()
    for t in np.linspace(0.05, 0.98, 18):
        px, py = bx + (ex - bx) * t, by + (ey - by) * t
        for sg in (-1, 1):
            a2 = ang + sg * 0.9; l = 28 * (1 - 0.4 * t)
            c.set_source_rgb(*hexc('#3d6b4c' if sg > 0 else '#4f7d58')); c.set_line_width(4.5)
            c.move_to(px, py); c.line_to(px + l * math.cos(a2), py + l * math.sin(a2)); c.stroke()
    for bx2, by2 in ((120, 712), (95, 735)):
        c.set_source_rgb(*hexc('#b83a33')); c.arc(bx2, by2, 10, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5); c.arc(bx2 - 3, by2 - 3, 3, 0, 2 * math.pi); c.fill()
    if props_markers:
        for (mx, my, a3, col) in ((60, 1812, -0.05, '#b9493f'), (95, 1866, -0.03, '#5d8c60')):
            draw_marker(c, mx, my, a3, hexc(col), lifted=0.0, length=420)
    return s


def foreground():
    """Things in front of the falling snow: curtains, plant and candle bodies."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    # curtains (soft fabric) on both sides
    for side in (0, 1):
        x0 = -10 if side == 0 else W - 150
        g = cairo.LinearGradient(x0, 0, x0 + 160, 0)
        for k in range(7):
            tone = 0.85 + 0.15 * math.sin(k * 1.9)
            g.add_color_stop_rgb(k / 6, 0.62 * tone, 0.28 * tone, 0.24 * tone)
        c.set_source(g)
        if side == 0:
            c.move_to(-10, 0); c.line_to(150, 0); c.curve_to(120, 200, 80, 380, 120, 600); c.line_to(-10, 600); c.close_path()
        else:
            c.move_to(W + 10, 0); c.line_to(W - 150, 0); c.curve_to(W - 120, 200, W - 80, 380, W - 120, 600); c.line_to(W + 10, 600); c.close_path()
        c.fill()
    # plant on sill
    c.set_source_rgb(*hexc('#b4684a')); p_poly(c, [(150, 515), (240, 515), (230, 580), (160, 580)]); c.fill()
    c.set_source_rgb(*hexc('#c97a58')); c.rectangle(144, 505, 102, 16); c.fill()
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.33
        L = 70 + 20 * math.sin(k * 2.3)
        cx, cy = 195 + L * 0.6 * math.cos(a), 505 + L * 0.6 * math.sin(a)
        c.save(); c.translate(cx, cy); c.rotate(a + math.pi / 2)
        c.set_source_rgb(*hexc('#5f8f5c' if k % 2 else '#4c7a4c')); p_ellipse(c, 0, 0, 13, L * 0.45); c.fill(); c.restore()
    # candles on sill (bodies; flames are dynamic)
    for cx, by, cw, ch in CANDLES:
        c.set_source_rgba(0, 0, 0, 0.25); p_ellipse(c, cx + 8, by + 4, cw * 0.62, 10); c.fill()
        g = cairo.LinearGradient(cx - cw / 2, 0, cx + cw / 2, 0)
        g.add_color_stop_rgb(0, *hexc('#f6e6c8')); g.add_color_stop_rgb(0.4, *hexc('#fff4de')); g.add_color_stop_rgb(1, *hexc('#d8c09a'))
        c.set_source(g); c.rectangle(cx - cw / 2, by - ch, cw, ch); c.fill()
        p_ellipse(c, cx, by, cw / 2, 7); c.fill()
        c.set_source_rgb(*hexc('#fbefd6')); p_ellipse(c, cx, by - ch, cw / 2, 8); c.fill()
        c.set_source_rgb(*hexc('#e9d3ab')); p_ellipse(c, cx, by - ch + 1, cw / 2 - 8, 5); c.fill()
        c.set_source_rgb(0.15, 0.12, 0.1); c.set_line_width(2.5); c.move_to(cx, by - ch); c.line_to(cx, by - ch - 10); c.stroke()
    return s

def glow_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    x, y = 880, 430
    g = cairo.RadialGradient(x, y, 0, x, y, 1300)
    g.add_color_stop_rgba(0, 1.0, 0.72, 0.38, 0.32)
    g.add_color_stop_rgba(0.3, 1.0, 0.62, 0.30, 0.13)
    g.add_color_stop_rgba(1, 1.0, 0.55, 0.25, 0.0)
    c.set_source(g); c.paint()
    return s

class Snow:
    def __init__(self, rng, n=170):
        self.f = [dict(x=rng.uniform(IN_X0, IN_X1), y=rng.uniform(-20, IN_Y1), z=rng.uniform(0.3, 1.0),
                       ph=rng.uniform(0, 6.28)) for _ in range(n)]

    def draw(self, c, t):
        c.save(); c.new_path(); panes_path(c); c.clip()
        for k in sorted(self.f, key=lambda k: k['z']):
            z = k['z']
            y = (k['y'] + t * (28 + 70 * z)) % (IN_Y1 + 40) - 20
            x = k['x'] + (10 + 18 * z) * math.sin(t * (0.5 + 0.6 * z) + k['ph']) + t * 6 * z
            x = IN_X0 + (x - IN_X0) % (IN_X1 - IN_X0)
            r = 1.4 + 4.2 * z
            c.set_source_rgba(1, 1, 1, 0.22 * z); c.arc(x, y, r * 2.0, 0, 2 * math.pi); c.fill()
            c.set_source_rgba(1, 1, 1, 0.45 + 0.5 * z); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
        c.restore()

def draw_dynamic(c, t, f, flick, snow, fg):
    snow.draw(c, t)
    c.set_source_surface(fg); c.paint()
    # fairy lights with gentle twinkle
    for i, (x, y, col) in enumerate(BULBS):
        tw = 0.75 + 0.25 * math.sin(t * 1.3 + i * 1.7)
        r, g_, b = hexc(col)
        gl = cairo.RadialGradient(x, y, 0, x, y, 42)
        gl.add_color_stop_rgba(0, r, g_, b, 0.55 * tw); gl.add_color_stop_rgba(1, r, g_, b, 0)
        c.set_source(gl); c.arc(x, y, 42, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(0.15, 0.13, 0.1); c.rectangle(x - 4, y - 16, 8, 7); c.fill()
        c.set_source_rgb(min(1, r * (0.8 + 0.3 * tw)), min(1, g_ * (0.8 + 0.3 * tw)), min(1, b * (0.8 + 0.3 * tw)))
        p_ellipse(c, x, y, 7, 10); c.fill()
        c.set_source_rgba(1, 1, 1, 0.6 * tw); p_ellipse(c, x - 2, y - 3, 2.2, 3); c.fill()
    # candle flames
    for i, (cx, by, cw, ch) in enumerate(CANDLES):
        fx, fy = cx, by - ch - 22
        sway = 2.2 * math.sin(t * 6.3 + i) + 1.4 * math.sin(t * 10.7 + 2 * i)
        hgt = 1 + 0.08 * math.sin(t * 9 + i * 3) + 0.06 * (flick - 0.85)
        gl = cairo.RadialGradient(fx, fy, 0, fx, fy, 130)
        gl.add_color_stop_rgba(0, 1, 0.82, 0.45, 0.5 * flick); gl.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
        c.set_source(gl); c.arc(fx, fy, 130, 0, 2 * math.pi); c.fill()
        c.save(); c.translate(fx, fy + 12); c.scale(1, hgt)
        c.set_source_rgb(1, 0.68, 0.25)
        c.move_to(0, 10); c.curve_to(-11, 0, -9, -16, sway, -30); c.curve_to(9, -16, 11, 0, 0, 10); c.close_path(); c.fill()
        c.set_source_rgb(1, 0.93, 0.7)
        c.move_to(0, 8); c.curve_to(-5, 1, -4, -8, sway * 0.6, -17); c.curve_to(4, -8, 5, 1, 0, 8); c.close_path(); c.fill()
        c.restore()
