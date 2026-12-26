"""Motif: winter window with cocoa, cookies and a candle (page coords 840x1100)."""
import math
import cairocffi as cairo
from helpers import p_rect, p_ellipse, p_arch, p_circle, p_poly, eo

TITLE = 'Cozy winter window'
ARCH_CY = 300
# ---------------- region paths (page coords) ----------------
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


def page_snow_clip(c):
    """Area inside the drawing where animated snow falls once 'sky' is coloured."""
    glass(c); mullions(c)
PAGE_SNOW_AFTER = 'sky'
PAGE_GLOW = (642, 765)     # glow on the drawn candle once 'flame' is coloured
PAGE_GLOW_AFTER = 'flame'
