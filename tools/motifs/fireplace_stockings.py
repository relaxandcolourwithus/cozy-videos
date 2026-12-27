"""Motif: crackling fireplace with knitted stockings, garland, armchair and a mug of cocoa (page coords 840x1100)."""
import math
from helpers import p_rect, p_ellipse, p_circle, p_poly

TITLE = 'Fireplace with stockings'

def wall(c): c.rectangle(40, 40, 760, 700)
def floor(c): c.rectangle(40, 740, 760, 320)
def d_wall(c):
    # soft wallpaper stripes
    for x in range(110, 800, 120):
        for y in range(90, 300, 90):
            xx = x + (y // 90 % 2) * 60
            if abs(xx - 420) > 70: p_circle(c, xx, y, 3)
def d_floor(c):
    for y in (800, 880, 970):
        c.move_to(40, y); c.line_to(800, y)
    for x, y0, y1 in ((130, 740, 800), (480, 740, 800), (300, 800, 880), (690, 800, 880), (180, 880, 970), (600, 880, 970), (400, 970, 1060)):
        c.move_to(x, y0); c.line_to(x, y1)

# fireplace
FX0, FX1, FY0, FY1 = 170, 670, 330, 760
def bricks(c):
    c.rectangle(FX0, FY0, FX1 - FX0, FY1 - FY0)
    p_arch(c)
bricks.eo = True
def p_arch(c):
    c.move_to(270, FY1 - 10); c.line_to(270, 530); c.arc(420, 530, 150, math.pi, 2 * math.pi); c.line_to(570, FY1 - 10); c.close_path()
def d_bricks(c):
    for k, y in enumerate(range(FY0 + 36, FY1, 36)):
        c.move_to(FX0, y); c.line_to(FX1, y)
    for k, y in enumerate(range(FY0, FY1 - 10, 36)):
        off = 0 if k % 2 == 0 else 45
        for x in range(FX0 + 45 + off, FX1, 90):
            c.move_to(x, y); c.line_to(x, min(y + 36, FY1))
def firebox(c): p_arch(c)
def hearth(c): p_rect(c, 140, 750, 560, 34, 6)
def mantel(c): p_rect(c, 140, 300, 560, 40, 8)
def logs(c):
    c.save(); c.translate(420, 718); c.rotate(-0.12); p_rect(c, -110, -16, 220, 32, 15); c.restore()
    c.save(); c.translate(420, 722); c.rotate(0.14); p_rect(c, -105, -15, 210, 30, 14); c.restore()
def d_logs(c):
    for cx, cy in ((318, 731), (522, 736)):
        p_circle(c, cx, cy, 9)
def flame_out(c):
    c.move_to(330, 708); c.curve_to(310, 640, 350, 600, 365, 560); c.curve_to(380, 600, 390, 610, 400, 590)
    c.curve_to(405, 540, 430, 500, 440, 470); c.curve_to(460, 530, 480, 560, 475, 600)
    c.curve_to(490, 590, 500, 575, 505, 560); c.curve_to(530, 610, 535, 660, 510, 708); c.close_path()
def flame_in(c):
    c.move_to(370, 708); c.curve_to(360, 660, 385, 640, 395, 615); c.curve_to(405, 640, 415, 630, 425, 590)
    c.curve_to(445, 630, 470, 660, 470, 708); c.close_path()
def flame_core(c):
    c.move_to(400, 708); c.curve_to(395, 680, 410, 665, 420, 650); c.curve_to(432, 670, 445, 685, 440, 708); c.close_path()

# garland along the mantel
def garland(c):
    c.move_to(150, 296)
    pts = [(150, 296), (230, 330), (310, 296), (390, 330), (470, 296), (550, 330), (630, 296), (690, 320)]
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        c.line_to(x1, y1)
    for k in range(len(pts) - 1, -1, -1):
        x, y = pts[k]; c.line_to(x, y - 22)
    c.close_path()
def d_garland(c):
    for x in range(160, 690, 24):
        c.move_to(x, 300); c.line_to(x + 10, 290)
BERRIES = [(230, 318), (310, 284), (390, 318), (470, 284), (550, 318), (630, 284)]
def berries(c):
    for x, y in BERRIES:
        p_circle(c, x - 6, y, 7); p_circle(c, x + 7, y + 2, 7)

# stockings hanging below the mantel, in front of the bricks
STOCK = [(225, 'r'), (395, 'g'), (565, 'r')]
def _stocking(c, x):
    c.move_to(x, 345); c.line_to(x + 50, 345); c.line_to(x + 50, 440)
    c.curve_to(x + 50, 470, x + 30, 478, x + 5, 480); c.curve_to(x - 30, 482, x - 40, 470, x - 38, 455)
    c.curve_to(x - 36, 440, x - 20, 432, x, 430); c.close_path()
def stockings(col):
    def f(c):
        for x, cl in STOCK:
            if cl == col: _stocking(c, x)
    return f
def d_stockings(col):
    def f(c):
        for x, cl in STOCK:
            if cl == col:
                for y in (395, 415):
                    for k in range(5):
                        xx = x + 5 + k * 10
                        c.move_to(xx, y); c.line_to(xx + 5, y + 7); c.line_to(xx + 10, y)
    return f
def cuffs(c):
    for x, _ in STOCK: p_rect(c, x - 6, 340, 62, 30, 8)
def heels(c):
    for x, _ in STOCK:
        c.move_to(x - 38, 455); c.curve_to(x - 36, 440, x - 20, 432, x, 430); c.line_to(x + 2, 480)
        c.curve_to(x - 30, 482, x - 40, 470, x - 38, 455); c.close_path()

# things on the mantel
def candle_l(c): p_rect(c, 190, 225, 26, 75, 4)
def candle_r(c): p_rect(c, 625, 240, 26, 60, 4)
def flames_top(c):
    for x, y in ((203, 225), (638, 240)):
        c.move_to(x, y - 2); c.curve_to(x - 10, y - 14, x - 4, y - 26, x, y - 34); c.curve_to(x + 4, y - 26, x + 10, y - 14, x, y - 2); c.close_path()
def clock_body(c):
    c.move_to(370, 300); c.line_to(370, 220); c.curve_to(370, 170, 470, 170, 470, 220); c.line_to(470, 300); c.close_path()
def clock_face(c): p_circle(c, 420, 228, 32)
def d_clock(c):
    c.move_to(420, 228); c.line_to(420, 206); c.move_to(420, 228); c.line_to(436, 236)
    for k in range(12):
        a = k * math.pi / 6
        c.move_to(420 + 26 * math.cos(a), 228 + 26 * math.sin(a)); c.line_to(420 + 29 * math.cos(a), 228 + 29 * math.sin(a))
def pine_pot(c): p_poly(c, [(530, 270), (570, 270), (565, 300), (535, 300)])
def pine(c): p_poly(c, [(550, 160), (585, 268), (515, 268)])
def d_pine(c):
    c.move_to(530, 225); c.line_to(570, 225); c.move_to(540, 195); c.line_to(560, 195)

# wreath-like round picture above
def wreath(c): p_circle(c, 420, 100, 52); p_circle(c, 420, 100, 30)
wreath.eo = True
def bow(c):
    p_poly(c, [(420, 148), (395, 135), (395, 165)]); p_poly(c, [(420, 148), (445, 135), (445, 165)])
def d_wreath(c):
    for k in range(14):
        a = 2 * math.pi * k / 14
        c.move_to(420 + 34 * math.cos(a), 100 + 34 * math.sin(a)); c.line_to(420 + 48 * math.cos(a + 0.25), 100 + 48 * math.sin(a + 0.25))

# armchair at the right, partly in front of the fireplace edge
def chair_back(c): p_rect(c, 620, 560, 170, 260, 50)
def chair_arm(c): p_rect(c, 590, 700, 70, 180, 30)
def chair_seat(c): p_rect(c, 640, 760, 150, 90, 20)
def chair_legs(c): p_rect(c, 605, 870, 18, 34, 4); p_rect(c, 760, 870, 18, 34, 4)
def throw(c):
    c.move_to(680, 600); c.curve_to(720, 585, 770, 590, 790, 610); c.line_to(790, 760); c.curve_to(760, 780, 720, 775, 690, 760); c.close_path()
def d_throw(c):
    for k in (1, 3):
        y = 600 + k * 40; c.move_to(683, y); c.line_to(790, y + 5)
    c.move_to(735, 592); c.line_to(738, 772)

# rug + cocoa + cat bed
def rug(c): p_ellipse(c, 380, 930, 300, 90)
def rug_inner(c): p_ellipse(c, 380, 930, 230, 62)
def d_rug(c):
    for k in range(24):
        a = 2 * math.pi * k / 24
        c.move_to(380 + 300 * math.cos(a), 930 + 90 * math.sin(a)); c.line_to(380 + 318 * math.cos(a), 930 + 100 * math.sin(a))
def mug(c):
    c.move_to(150, 830); c.line_to(150, 880); c.curve_to(150, 900, 170, 905, 185, 905); c.curve_to(200, 905, 220, 900, 220, 880); c.line_to(220, 830); c.close_path()
def mug_handle(c): p_ellipse(c, 228, 862, 16, 18); p_ellipse(c, 228, 862, 8, 10)
mug_handle.eo = True
def cocoa(c): p_ellipse(c, 185, 830, 35, 8)
def marsh(c): p_rect(c, 168, 820, 16, 12, 3); p_rect(c, 190, 823, 15, 11, 3)
def d_steam(c):
    for x0 in (175, 198):
        c.move_to(x0, 812); c.curve_to(x0 - 12, 792, x0 + 12, 772, x0, 752)
def slippers(c):
    c.save(); c.translate(470, 980); c.rotate(-0.25); p_ellipse(c, 0, 0, 48, 20); c.restore()
    c.save(); c.translate(560, 990); c.rotate(-0.15); p_ellipse(c, 0, 0, 48, 20); c.restore()
def slipper_fluff(c):
    c.save(); c.translate(445, 986); c.rotate(-0.25); p_ellipse(c, 0, 0, 20, 15); c.restore()
    c.save(); c.translate(535, 994); c.rotate(-0.15); p_ellipse(c, 0, 0, 20, 15); c.restore()
def wood_basket(c): p_poly(c, [(55, 790), (145, 790), (135, 860), (65, 860)])
def wood_logs(c): p_circle(c, 80, 778, 17); p_circle(c, 118, 778, 17); p_circle(c, 99, 752, 17)
def d_wood(c):
    for x, y in ((80, 778), (118, 778), (99, 752)): p_circle(c, x, y, 7)
    c.move_to(62, 820); c.line_to(140, 820)

REGIONS = [
    ('wall', wall, '#ecd6bb', '#dcc19f', d_wall),
    ('floor', floor, '#b88a5f', '#a1754e', d_floor),
    ('wreath', wreath, '#6c9467', None, d_wreath),
    ('bow', bow, '#c4524a', None, None),
    ('bricks', bricks, '#c07a60', '#a8654e', d_bricks),
    ('firebox', firebox, '#4a3a33', None, None),
    ('flame_out', flame_out, '#ef8a3c', None, None),
    ('flame_in', flame_in, '#f6b24b', None, None),
    ('flame_core', flame_core, '#fbe08a', None, None),
    ('logs', logs, '#8a5a3a', None, d_logs),
    ('hearth', hearth, '#a89a8c', None, None),
    ('mantel', mantel, '#8f5f3e', '#7a4f33', None),
    ('candle_l', candle_l, '#f4ecd8', None, None),
    ('candle_r', candle_r, '#f4ecd8', None, None),
    ('flames_top', flames_top, '#f7c04f', None, None),
    ('clock_body', clock_body, '#a2704a', None, None),
    ('clock_face', clock_face, '#f6efdf', None, d_clock),
    ('pine_pot', pine_pot, '#d4a35f', None, None),
    ('pine', pine, '#5d8a5f', None, d_pine),
    ('garland', garland, '#5f8c5a', None, d_garland),
    ('berries', berries, '#c9463f', None, None),
    ('stock_r', stockings('r'), '#c4524a', '#a8423b', d_stockings('r')),
    ('stock_g', stockings('g'), '#6f9a74', '#5b8360', d_stockings('g')),
    ('heels', heels, '#f1e4cc', None, None),
    ('cuffs', cuffs, '#f6efe2', None, None),
    ('rug', rug, '#c9705e', None, d_rug),
    ('rug_inner', rug_inner, '#ecc9a2', None, None),
    ('chair_legs', chair_legs, '#5b3f2c', None, None),
    ('chair_back', chair_back, '#7d93ad', '#667c96', None),
    ('chair_seat', chair_seat, '#8aa0b8', None, None),
    ('chair_arm', chair_arm, '#7d93ad', '#667c96', None),
    ('throw', throw, '#e3b65a', '#cc9d44', d_throw),
    ('wood_basket', wood_basket, '#c8a06a', None, None),
    ('wood_logs', wood_logs, '#a46f47', None, d_wood),
    ('mug_handle', mug_handle, '#c95f55', None, None),
    ('mug', mug, '#c95f55', '#a94a42', None),
    ('cocoa', cocoa, '#8a5a3a', None, d_steam),
    ('marsh', marsh, '#fbf5ec', None, None),
    ('slippers', slippers, '#b58db5', None, None),
    ('slipper_fluff', slipper_fluff, '#f6e6f0', None, None),
]
ORDER = ['wall', 'wreath', 'bow', 'mantel', 'candle_l', 'candle_r', 'flames_top', 'clock_body', 'clock_face', 'pine_pot', 'pine',
         'garland', 'berries', 'bricks', 'firebox', 'logs', 'flame_out', 'flame_in', 'flame_core', 'hearth',
         'stock_r', 'stock_g', 'heels', 'cuffs', 'floor', 'rug', 'rug_inner', 'chair_back', 'chair_arm', 'chair_seat', 'chair_legs',
         'throw', 'wood_basket', 'wood_logs', 'mug', 'mug_handle', 'cocoa', 'marsh', 'slippers', 'slipper_fluff']
SHADE = {'wall': ((0, -1), 0.3), 'floor': ((0, 1), 0.35), 'bricks': ((1, 0), 0.3), 'mantel': ((0, 1), 0.4),
         'stock_r': ((1, 0), 0.35), 'stock_g': ((1, 0), 0.35), 'chair_back': ((1, 0), 0.35), 'chair_arm': ((0, 1), 0.4),
         'throw': ((1, 0), 0.4), 'mug': ((1, 0), 0.4)}
page_snow_clip = None
PAGE_GLOW = (420, 640)       # fire glow once the flames are coloured
PAGE_GLOW_AFTER = 'flame_core'
