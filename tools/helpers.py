"""Shared drawing helpers: page placement, path shapes, label map, line art, marker."""
import math
import numpy as np
import cairocffi as cairo

W, H = 1080, 1920
PAGE_W, PAGE_H = 840, 1100
K = 0.93                 # page scale on screen
ROT = math.radians(-1.3)
PCX, PCY = 540, 1262     # page centre on screen
LINE = (0.17, 0.14, 0.12)

def hexc(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def page_matrix():
    m = cairo.Matrix()
    m.translate(PCX, PCY); m.rotate(ROT); m.scale(K, K); m.translate(-PAGE_W / 2, -PAGE_H / 2)
    return m

def to_screen(x, y):
    return page_matrix().transform_point(x, y)

def p_rect(c, x, y, w, h, r=0):
    if r == 0:
        c.rectangle(x, y, w, h); return
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

def p_ellipse(c, cx, cy, rx, ry):
    c.save(); c.translate(cx, cy); c.scale(rx, ry)
    c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.close_path()

def p_circle(c, cx, cy, r):
    c.new_sub_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.close_path()

def p_poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()

def p_arch(c, x0, x1, ybot, cy, r):
    c.move_to(x0, ybot); c.line_to(x0, cy)
    c.arc((x0 + x1) / 2, cy, r, math.pi, 2 * math.pi)
    c.line_to(x1, ybot); c.close_path()

def eo(fn):
    fn.eo = True
    return fn

def fill_path(c, fn):
    c.new_path(); fn(c)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD if getattr(fn, 'eo', False) else cairo.FILL_RULE_WINDING)

def label_map(regions):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_NONE)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.set_matrix(page_matrix())
    for i, (name, fn, *_r) in enumerate(regions):
        fill_path(c, fn); c.set_source_rgb((i + 1) / 255, 0, 0); c.fill()
    s.flush()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    return a[:, :, 2].copy()

def line_layer(regions, top_details=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_matrix(page_matrix())
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for name, fn, col, sh, det in regions:
        fill_path(c, fn); c.set_operator(cairo.OPERATOR_CLEAR); c.fill()
        c.set_operator(cairo.OPERATOR_OVER); c.set_source_rgb(*LINE)
        c.new_path(); fn(c); c.set_line_width(4.2); c.stroke()
        if det:
            c.new_path(); det(c); c.set_line_width(3.0); c.stroke()
    if top_details:
        c.set_source_rgb(*LINE); c.new_path(); top_details(c); c.set_line_width(3.0); c.stroke()
    return s

def page_mask():
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H)
    c = cairo.Context(s); c.set_matrix(page_matrix()); c.rectangle(0, 0, PAGE_W, PAGE_H); c.fill(); s.flush()
    st = s.get_stride()
    return np.ndarray((H, st), np.uint8, s.get_data())[:, :W] > 0

def draw_marker(c, tx, ty, ang, col, lifted=0.0, length=440):
    """Marker with tip at (tx,ty); body extends in direction ang."""
    c.save()
    off = 16 + 40 * lifted
    c.save(); c.translate(tx + off, ty + off * 1.2); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.22 - 0.08 * lifted)
    p_rect(c, 20, -22, length, 44, 20); c.fill(); c.restore()
    c.translate(tx, ty); c.rotate(ang)
    c.set_source_rgb(*[v * 0.85 for v in col])
    c.move_to(0, -4); c.line_to(26, -13); c.line_to(26, 13); c.line_to(0, 4); c.close_path(); c.fill()
    c.set_source_rgb(0.86, 0.85, 0.82); p_rect(c, 24, -16, 40, 32, 6); c.fill()
    g = cairo.LinearGradient(0, -21, 0, 21)
    g.add_color_stop_rgb(0, 0.30, 0.30, 0.33); g.add_color_stop_rgb(0.35, 0.22, 0.22, 0.25); g.add_color_stop_rgb(1, 0.12, 0.12, 0.14)
    c.set_source(g); p_rect(c, 60, -21, length - 120, 42, 10); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); p_rect(c, 70, -15, length - 140, 6, 3); c.fill()
    c.set_source_rgb(*col); c.rectangle(60, -21, 18, 42); c.fill()
    g2 = cairo.LinearGradient(0, -22, 0, 22)
    g2.add_color_stop_rgb(0, *[min(1, v * 1.15) for v in col]); g2.add_color_stop_rgb(1, *[v * 0.7 for v in col])
    c.set_source(g2); p_rect(c, length - 64, -22, 64, 44, 14); c.fill()
    c.restore()
