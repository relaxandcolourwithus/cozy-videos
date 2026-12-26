"""Cozy winter colouring scene: geometry, static layers, masks."""
import math, random
import numpy as np
import cairocffi as cairo
import cv2

W, H = 1080, 1920
PAGE_W, PAGE_H = 840, 1100
K = 1.13            # page scale
ROT = math.radians(-1.3)
PCX, PCY = 540, 965  # page centre on screen
LINE = (0.17, 0.14, 0.12)

def hexc(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

def page_matrix():
    m = cairo.Matrix()
    m.translate(PCX, PCY)
    m.rotate(ROT)
    m.scale(K, K)
    m.translate(-PAGE_W / 2, -PAGE_H / 2)
    return m

def to_screen(x, y):
    return page_matrix().transform_point(x, y)

# ---------------- region paths (page coords) ----------------
def p_rect(c, x, y, w, h, r=0):
    if r == 0:
        c.rectangle(x, y, w, h); return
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

def p_arch(c, x0, x1, ybot, cy, r):
    c.move_to(x0, ybot); c.line_to(x0, cy)
    c.arc((x0 + x1) / 2, cy, r, math.pi, 2 * math.pi)
    c.line_to(x1, ybot); c.close_path()

ARCH_CY = 300
def glass(c):  p_arch(c, 192, 648, 572, ARCH_CY, 228)
def outer(c):  p_arch(c, 165, 675, 600, ARCH_CY, 255)
def mullions(c):
    c.rectangle(411, 72, 18, 500); c.rectangle(192, 330, 456, 18)

def wall(c): c.rectangle(40, 40, 760, 615)
def sky(c): glass(c)
def moon(c):
    c.new_sub_path(); c.arc(540, 150, 36, 0, 2 * math.pi); c.close_path()
SNOW = [(250,150),(320,110),(300,230),(470,120),(590,240),(230,300),(360,280),(620,330),(500,250),(270,390),(560,400),(390,170),(450,380)]
def snowdots(c):
    for x, y in SNOW:
        c.new_sub_path(); c.arc(x, y, 7, 0, 2 * math.pi); c.close_path()
def far_hill(c):
    c.move_to(170, 470); c.curve_to(260, 420, 340, 430, 420, 470)
    c.curve_to(500, 420, 600, 410, 670, 445); c.line_to(670, 580); c.line_to(170, 580); c.close_path()
def near_hill(c):
    c.move_to(170, 520); c.curve_to(300, 480, 430, 500, 520, 530)
    c.curve_to(590, 510, 640, 505, 670, 512); c.line_to(670, 580); c.line_to(170, 580); c.close_path()
PINES = [(260, 500, 1.0), (330, 480, 0.75), (580, 470, 0.9)]
def pines(c):
    for x, y, s in PINES:
        for i in range(3):
            top = y - 120 * s + i * 32 * s; half = (32 + i * 13) * s
            c.move_to(x, top); c.line_to(x + half, top + 52 * s); c.line_to(x - half, top + 52 * s); c.close_path()
def frame(c):
    outer(c); glass(c); mullions(c)
BULBS = []
WR = 266
def wire_pt(a): return 420 + WR * math.cos(a), ARCH_CY + WR * math.sin(a)
for i in range(7):
    a = math.pi + math.pi * (i + 1) / 8
    x, y = wire_pt(a)
    BULBS.append((x, y + 20, i % 3))
def bulbs(k):
    def f(c):
        for x, y, g in BULBS:
            if g == k: p_ellipse(c, x, y, 11, 15)
    return f
def curtain_l(c):
    c.move_to(55, 42); c.line_to(215, 42)
    c.curve_to(200, 200, 160, 300, 175, 380)
    c.curve_to(195, 470, 230, 560, 215, 650)
    c.line_to(70, 650); c.curve_to(85, 520, 50, 380, 70, 300); c.curve_to(85, 200, 50, 120, 55, 42); c.close_path()
def curtain_r(c):
    c.move_to(785, 42); c.line_to(625, 42)
    c.curve_to(640, 200, 680, 300, 665, 380)
    c.curve_to(645, 470, 610, 560, 625, 650)
    c.line_to(770, 650); c.curve_to(755, 520, 790, 380, 770, 300); c.curve_to(755, 200, 790, 120, 785, 42); c.close_path()
def curtains(c): curtain_l(c); curtain_r(c)
def ties(c):
    p_rect(c, 62, 380, 125, 26, 12); p_rect(c, 653, 380, 125, 26, 12)
def rod(c): p_rect(c, 40, 42, 760, 18, 9)
def sill(c): p_rect(c, 95, 598, 650, 52, 6)
def pot(c):
    c.move_to(192, 535); c.line_to(258, 535); c.line_to(250, 598); c.line_to(200, 598); c.close_path()
def fir(c):
    for i in range(3):
        top = 410 + i * 38; half = 26 + i * 14
        c.move_to(225, top); c.line_to(225 + half, top + 58); c.line_to(225 - half, top + 58); c.close_path()
def star(c):
    cx, cy = 225, 405
    for i in range(10):
        r = 15 if i % 2 == 0 else 6.5
        a = -math.pi / 2 + i * math.pi / 5
        (c.move_to if i == 0 else c.line_to)(cx + r * math.cos(a), cy + r * math.sin(a))
    c.close_path()
def table(c): c.rectangle(40, 650, 760, 410)
def plate(c): p_ellipse(c, 205, 905, 145, 58)
COOKIES = [(150, 895, 52, 30), (250, 885, 50, 29), (205, 925, 52, 30)]
def cookies(c):
    for x, y, rx, ry in COOKIES: p_ellipse(c, x, y, rx, ry)
CHIPS = [(135,888),(165,900),(150,878),(240,878),(265,892),(232,895),(190,925),(220,932),(205,915),(130,905)]
def chips(c):
    for x, y in CHIPS: p_ellipse(c, x, y, 6, 4)
def mug(c):
    c.move_to(330, 722); c.line_to(330, 880)
    c.curve_to(330, 915, 360, 935, 420, 935); c.curve_to(480, 935, 510, 915, 510, 880)
    c.line_to(510, 722); c.close_path()
def handle(c):
    p_ellipse(c, 520, 815, 48, 58); p_ellipse(c, 520, 815, 26, 36)
def mug_rim(c): p_ellipse(c, 420, 722, 90, 24)
def cocoa(c): p_ellipse(c, 420, 724, 76, 17)
def marsh(c):
    p_rect(c, 375, 712, 30, 18, 6); p_rect(c, 418, 706, 30, 18, 6); p_rect(c, 440, 722, 28, 16, 6)
def heart(c):
    c.move_to(420, 845); c.curve_to(380, 818, 385, 785, 408, 788); c.curve_to(416, 789, 420, 796, 420, 800)
    c.curve_to(420, 796, 424, 789, 432, 788); c.curve_to(455, 785, 460, 818, 420, 845); c.close_path()
def jar(c): p_rect(c, 592, 790, 100, 140, 18)
def wax(c): c.rectangle(604, 810, 76, 18)
def label(c): p_rect(c, 602, 852, 80, 46, 6)
def flame(c):
    c.move_to(642, 728); c.curve_to(660, 755, 656, 782, 642, 790); c.curve_to(628, 782, 624, 755, 642, 728); c.close_path()

def eo(f):
    f.eo = True; return f
frame.eo = True; handle.eo = True

# details: extra lines drawn after a region's outline
def d_wall(c):
    pass
def d_curtains(c):
    for x0, sgn in ((130, 1), (710, -1)):
        for dx in (-25, 25):
            c.move_to(x0 + dx, 70); c.curve_to(x0 + dx - 10 * sgn, 200, x0 + dx + 8, 300, x0 + dx, 370)
            c.move_to(x0 + dx, 420); c.curve_to(x0 + dx + 10, 500, x0 + dx - 8, 580, x0 + dx + 4 * sgn, 640)
def d_table(c):
    for y, a in ((720, 0), (790, 1), (880, 2), (980, 0), (1030, 1)):
        c.move_to(40, y);
        for i in range(1, 9):
            x = 40 + i * 95
            c.curve_to(x - 60, y + 6 * math.sin(i + a), x - 30, y - 6 * math.sin(i + a), x, y + 2 * math.cos(i * 1.7 + a))
def d_plate(c): p_ellipse(c, 205, 905, 112, 42)
def d_steam(c):
    for x0 in (395, 430, 460):
        c.move_to(x0, 690); c.curve_to(x0 - 18, 665, x0 + 18, 640, x0, 615); c.curve_to(x0 - 14, 595, x0 + 10, 580, x0 + 2, 565)
def d_frame(c):
    pass
def d_bulbs_wire(c):
    c.move_to(*wire_pt(math.pi * 0.97))
    for i in range(61):
        a = math.pi * 0.97 + math.pi * 1.06 * i / 60
        c.line_to(*wire_pt(a))
def d_caps(k):
    def f(c):
        for x, y, g in BULBS:
            if g == k: c.rectangle(x - 5, y - 22, 10, 8)
    return f
def d_sill(c):
    c.move_to(95, 612); c.line_to(745, 612)

# painter order: name, path fn, color, shade color or None, detail fn
REGIONS = [
    ('wall', wall, '#ecc9a8', '#ddb18c', d_wall),
    ('sky', sky, '#344f78', '#25395c', None),
    ('moon', moon, '#f7e6a8', None, None),
    ('snow', snowdots, '#eaf0fa', None, None),
    ('farhill', far_hill, '#c3d1e6', '#a9bcd8', None),
    ('nearhill', near_hill, '#eef2f8', '#d9e2ef', None),
    ('pines', pines, '#3f6150', '#2f4b3e', None),
    ('frame', frame, '#f4eadb', '#e0cfb4', d_bulbs_wire),
    ('bulb_y', bulbs(0), '#f4c552', None, d_caps(0)),
    ('bulb_r', bulbs(1), '#d9584b', None, d_caps(1)),
    ('bulb_g', bulbs(2), '#84a96f', None, d_caps(2)),
    ('curtains', curtains, '#b9493f', '#963830', d_curtains),
    ('ties', ties, '#e9c46a', None, None),
    ('sill', sill, '#a96c44', '#8b5535', d_sill),
    ('pot', pot, '#c9704b', None, None),
    ('fir', fir, '#5d8c60', '#476f4b', None),
    ('star', star, '#f4c552', None, None),
    ('table', table, '#c68c5b', '#ad7447', d_table),
    ('plate', plate, '#e7edf2', '#d3dde6', d_plate),
    ('cookies', cookies, '#d79f5e', '#bf8547', None),
    ('chips', chips, '#5b3a26', None, None),
    ('handle', handle, '#8fb4a1', None, None),
    ('mug', mug, '#8fb4a1', '#6f9583', d_steam),
    ('heart', heart, '#e98b8b', None, None),
    ('rim', mug_rim, '#a7c7b5', None, None),
    ('cocoa', cocoa, '#7b4a2e', None, None),
    ('marsh', marsh, '#fbe7ee', None, None),
    ('jar', jar, '#dca56b', '#c48a52', None),
    ('label', label, '#f3e6d0', None, None),
    ('wax', wax, '#f6e7c8', None, None),
    ('flame', flame, '#f5b041', None, None),
]
# colouring order (by name)
ORDER = ['sky', 'moon', 'farhill', 'nearhill', 'pines', 'snow', 'frame', 'bulb_y', 'bulb_r', 'bulb_g',
         'curtains', 'ties', 'wall', 'sill', 'fir', 'pot', 'star', 'table', 'mug', 'handle', 'rim', 'cocoa',
         'marsh', 'heart', 'plate', 'cookies', 'chips', 'jar', 'label', 'wax', 'flame']
# where the shade goes: direction (dx,dy) towards shaded side, fraction
SHADE = {'wall': ((0, -1), 0.30), 'sky': ((0, -1), 0.35), 'farhill': ((0, 1), 0.5), 'nearhill': ((0, 1), 0.4),
         'pines': ((1, 0), 0.45), 'frame': ((1, 0), 0.25), 'curtains': ((0, 1), 0.35), 'sill': ((0, 1), 0.4),
         'fir': ((1, 0), 0.45), 'table': ((0, 1), 0.3), 'plate': ((0, 1), 0.4), 'cookies': ((1, 1), 0.35),
         'mug': ((1, 0), 0.35), 'jar': ((1, 0), 0.35)}

def fill_path(c, fn):
    c.new_path(); fn(c)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD if getattr(fn, 'eo', False) else cairo.FILL_RULE_WINDING)

# ---------------- static layers ----------------
def label_map():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_NONE)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.set_matrix(page_matrix())
    for i, (name, fn, *_r) in enumerate(REGIONS):
        fill_path(c, fn); c.set_source_rgb((i + 1) / 255, 0, 0); c.fill()
    s.flush()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    return a[:, :, 2].copy()

def line_layer():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_matrix(page_matrix())
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for name, fn, col, sh, det in REGIONS:
        fill_path(c, fn); c.set_operator(cairo.OPERATOR_CLEAR); c.fill()
        c.set_operator(cairo.OPERATOR_OVER); c.set_source_rgb(*LINE)
        c.new_path(); fn(c); c.set_line_width(4.2); c.stroke()
        if det:
            c.new_path(); det(c); c.set_line_width(3.0); c.stroke()
    # bulb wire on top of frame
    c.new_path(); d_bulbs_wire(c); c.set_line_width(2.6); c.stroke()
    for x, y, g in BULBS:
        c.rectangle(x - 5, y - 21, 10, 7); c.fill()
    return s

def wood_background(seed=3):
    rng = np.random.default_rng(seed)
    img = np.zeros((H, W, 3), np.float32)
    base = np.array([88, 60, 40], np.float32)  # RGB
    plank_w = 270
    y = np.arange(H, dtype=np.float32)[:, None]
    for p in range(W // plank_w + 1):
        x0 = p * plank_w; x1 = min(W, x0 + plank_w)
        tone = 1 + rng.uniform(-0.09, 0.09)
        xs = np.arange(x0, x1, dtype=np.float32)[None, :]
        grain = np.zeros((H, x1 - x0), np.float32)
        for _ in range(9):
            f = rng.uniform(0.02, 0.08); ph = rng.uniform(0, 6.28); amp = rng.uniform(3, 12)
            cx = rng.uniform(x0, x1)
            d = np.abs(xs - cx - amp * np.sin(y * f * 0.05 + ph))
            grain += np.exp(-d / rng.uniform(2, 6)) * rng.uniform(0.04, 0.10)
        img[:, x0:x1] = base * tone * (1 - grain)[..., None]
        img[:, max(0, x0 - 2):x0 + 2] *= 0.6
    noise = rng.normal(0, 3, (H // 4, W // 4)).astype(np.float32)
    noise = cv2.resize(noise, (W, H), interpolation=cv2.INTER_CUBIC)
    img += noise[..., None]
    # warm vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.45 * (((xx - W / 2) / W) ** 2 + ((yy - H * 0.45) / H) ** 2) * 2.2
    img *= np.clip(v, 0.45, 1)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)

def static_background():
    rgb = wood_background()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    a[:, :, 0] = rgb[:, :, 2]; a[:, :, 1] = rgb[:, :, 1]; a[:, :, 2] = rgb[:, :, 0]; a[:, :, 3] = 255
    s.mark_dirty()
    c = cairo.Context(s)
    # page shadow
    c.set_matrix(page_matrix())
    for i in range(14):
        c.set_source_rgba(0, 0, 0, 0.035)
        p_rect(c, -2 + i * 0.6 + 6, 8 + i * 0.9, PAGE_W + 6 - i * 1.2, PAGE_H + 4 - i * 1.2, 10); c.fill()
    # second page under (book feel)
    c.set_source_rgb(*hexc('#efe6d6')); p_rect(c, 6, 6, PAGE_W, PAGE_H, 4); c.fill()
    c.set_source_rgb(*hexc('#fbf6ec')); p_rect(c, 0, 0, PAGE_W, PAGE_H, 4); c.fill()
    s.flush()
    # paper texture: multiply page area with soft noise
    rng = np.random.default_rng(7)
    n = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), 0.8)
    n = cv2.resize(n, (W, H))
    lm = label_page_mask()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    f = (1 + 0.018 * n) * np.where(lm, 1, 0) + np.where(lm, 0, 1)
    for ch in range(3):
        a[:, :, ch] = np.clip(a[:, :, ch] * f, 0, 255).astype(np.uint8)
    s.mark_dirty()
    c = cairo.Context(s)
    draw_props(c)
    return s

def label_page_mask():
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H)
    c = cairo.Context(s); c.set_matrix(page_matrix()); c.rectangle(0, 0, PAGE_W, PAGE_H); c.fill(); s.flush()
    st = s.get_stride()
    return np.ndarray((H, st), np.uint8, s.get_data())[:, :W] > 0

CANDLE = (965, 165)
def draw_props(c):
    c.identity_matrix()
    # candle jar top-down (top right)
    x, y = CANDLE
    for i in range(10):
        c.set_source_rgba(0, 0, 0, 0.05); c.arc(x + 10, y + 14, 112 - i * 2, 0, 2 * math.pi); c.fill()
    g = cairo.RadialGradient(x - 20, y - 20, 10, x, y, 105)
    g.add_color_stop_rgb(0, *hexc('#e8c79a')); g.add_color_stop_rgb(1, *hexc('#b98a56'))
    c.set_source(g); c.arc(x, y, 100, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc('#f3e4c7')); c.arc(x, y, 82, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*hexc('#e6d2ae')); c.arc(x, y, 30, 0, 2 * math.pi); c.fill()
    # fir sprig top left
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for bx, by, ang, L in ((40, 120, 0.25, 300), (10, 260, -0.15, 230)):
        c.set_source_rgb(*hexc('#5a3e2a')); c.set_line_width(6)
        ex, ey = bx + L * math.cos(ang), by + L * math.sin(ang)
        c.move_to(bx, by); c.line_to(ex, ey); c.stroke()
        for t in np.linspace(0.05, 0.98, 26):
            px, py = bx + (ex - bx) * t, by + (ey - by) * t
            for s in (-1, 1):
                a = ang + s * 0.9
                l = 34 * (1 - 0.4 * t)
                c.set_source_rgb(*hexc('#3d6b4c' if s > 0 else '#4f7d58')); c.set_line_width(5)
                c.move_to(px, py); c.line_to(px + l * math.cos(a), py + l * math.sin(a)); c.stroke()
    for bx, by in ((250, 170), (200, 215), (300, 205)):
        c.set_source_rgb(*hexc('#b83a33')); c.arc(bx, by, 13, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5); c.arc(bx - 4, by - 4, 4, 0, 2 * math.pi); c.fill()
    # markers bottom
    for (mx, my, ang, col) in ((120, 1700, -0.35, '#b9493f'), (180, 1760, -0.28, '#5d8c60'), (250, 1815, -0.22, '#344f78')):
        draw_marker(c, mx, my, ang, hexc(col), lifted=0.0, length=420)

def draw_marker(c, tx, ty, ang, col, lifted=0.0, length=440):
    """Marker with tip at (tx,ty); body extends in direction ang."""
    c.save()
    ca, sa = math.cos(ang), math.sin(ang)
    # shadow
    off = 16 + 40 * lifted
    c.save(); c.translate(tx + off, ty + off * 1.2); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.22 - 0.08 * lifted)
    p_rect(c, 20, -22, length, 44, 20); c.fill(); c.restore()
    c.translate(tx, ty); c.rotate(ang)
    # tip
    c.set_source_rgb(*[v * 0.85 for v in col])
    c.move_to(0, -4); c.line_to(26, -13); c.line_to(26, 13); c.line_to(0, 4); c.close_path(); c.fill()
    # collar
    c.set_source_rgb(0.86, 0.85, 0.82); p_rect(c, 24, -16, 40, 32, 6); c.fill()
    # body
    g = cairo.LinearGradient(0, -21, 0, 21)
    g.add_color_stop_rgb(0, 0.30, 0.30, 0.33); g.add_color_stop_rgb(0.35, 0.22, 0.22, 0.25); g.add_color_stop_rgb(1, 0.12, 0.12, 0.14)
    c.set_source(g); p_rect(c, 60, -21, length - 120, 42, 10); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); p_rect(c, 70, -15, length - 140, 6, 3); c.fill()
    # colour band + end cap
    c.set_source_rgb(*col); c.rectangle(60, -21, 18, 42); c.fill()
    g2 = cairo.LinearGradient(0, -22, 0, 22)
    g2.add_color_stop_rgb(0, *[min(1, v * 1.15) for v in col]); g2.add_color_stop_rgb(1, *[v * 0.7 for v in col])
    c.set_source(g2); p_rect(c, length - 64, -22, 64, 44, 14); c.fill()
    c.restore()

def glow_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    x, y = CANDLE
    g = cairo.RadialGradient(x, y, 0, x, y, 1100)
    g.add_color_stop_rgba(0, 1.0, 0.70, 0.35, 0.30)
    g.add_color_stop_rgba(0.35, 1.0, 0.62, 0.30, 0.12)
    g.add_color_stop_rgba(1, 1.0, 0.55, 0.25, 0.0)
    c.set_source(g); c.paint()
    return s

def draw_candle_flame(c, t, flick):
    x, y = CANDLE
    c.save(); c.identity_matrix()
    g = cairo.RadialGradient(x, y, 0, x, y, 70)
    g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.55 * flick); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
    c.set_source(g); c.arc(x, y, 70, 0, 2 * math.pi); c.fill()
    sway = 3 * math.sin(t * 7.1) + 2 * math.sin(t * 11.3)
    c.translate(x, y)
    c.set_source_rgb(1, 0.78, 0.35); p_ellipse(c, sway * 0.4, 0, 13 + 2 * flick, 13 + 2 * flick); c.fill()
    c.set_source_rgb(1, 0.95, 0.75); p_ellipse(c, sway * 0.3, 0, 6, 6); c.fill()
    c.restore()
