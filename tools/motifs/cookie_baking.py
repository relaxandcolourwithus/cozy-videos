"""Motif: baking cookies in a warm kitchen - tray of cookies, mixing bowl, rolling pin, jars and a pendant lamp (page coords 840x1100)."""
import math
from helpers import p_rect, p_ellipse, p_circle, p_poly

TITLE = 'Baking cookies'

def wall(c): c.rectangle(40, 40, 760, 600)
def tiles(c): c.rectangle(40, 450, 760, 200)
def d_tiles(c):
    for y in (500, 550, 600):
        c.move_to(40, y); c.line_to(800, y)
    for k, y in enumerate((450, 500, 550, 600)):
        off = 0 if k % 2 == 0 else 30
        for x in range(70 + off, 800, 60):
            c.move_to(x, y); c.line_to(x, y + 50)

# pendant lamp
def cord(c): p_rect(c, 416, 40, 8, 70, 2)
def lamp(c): c.move_to(360, 180); c.curve_to(360, 120, 480, 120, 480, 180); c.close_path()
def bulb(c): p_ellipse(c, 420, 186, 18, 10)

# little bunting garland across the top of the wall
FLAGS = [x for x in range(70, 380, 52)] + [x for x in range(470, 780, 52)]
def bunting_line(c):
    for x0, x1 in ((50, 400), (440, 790)):
        c.move_to(x0, 62); c.curve_to(x0 + 100, 102, x1 - 100, 102, x1, 62)
def _sag(x):
    x0, x1 = (50, 400) if x < 420 else (440, 790)
    t = (x - x0) / (x1 - x0)
    return 62 + 4 * 30 * t * (1 - t)
def flags(col):
    def f(c):
        for k, x in enumerate(FLAGS):
            if k % 3 == col:
                y = _sag(x + 17); p_poly(c, [(x, y - 2), (x + 34, y - 2), (x + 17, y + 40)])
    return f

# shelf with jars
def shelf(c): p_rect(c, 70, 300, 290, 18, 4)
def bracket(c): p_poly(c, [(95, 318), (125, 318), (95, 350)]); p_poly(c, [(305, 318), (335, 318), (335, 350)])
def jar_bodies(c):
    p_rect(c, 90, 220, 66, 80, 12); p_rect(c, 176, 200, 70, 100, 12); p_rect(c, 266, 236, 60, 64, 12)
def jar_lids(c):
    p_rect(c, 94, 208, 58, 16, 4); p_rect(c, 180, 188, 62, 16, 4); p_rect(c, 270, 224, 52, 16, 4)
def jar_labels(c): p_rect(c, 102, 250, 42, 24, 4); p_rect(c, 189, 236, 44, 28, 4); p_rect(c, 276, 256, 40, 22, 4)
def d_jars(c):
    c.move_to(108, 262); c.line_to(138, 262); c.move_to(196, 250); c.line_to(226, 250); c.move_to(282, 267); c.line_to(310, 267)

# hanging utensils on a rail at the right
def rail(c): p_rect(c, 520, 250, 240, 10, 4)
def spoon(c): p_rect(c, 558, 260, 10, 90, 4); p_ellipse(c, 563, 362, 18, 24)
def whisk(c):
    p_rect(c, 636, 260, 10, 60, 4)
    c.move_to(641, 318); c.curve_to(605, 360, 620, 420, 641, 420); c.curve_to(662, 420, 677, 360, 641, 318); c.close_path()
def d_whisk(c):
    c.move_to(641, 322); c.curve_to(625, 360, 632, 410, 641, 418); c.move_to(641, 322); c.curve_to(657, 360, 650, 410, 641, 418)
def ladle(c): p_rect(c, 716, 260, 10, 80, 4); c.move_to(696, 340); c.curve_to(696, 380, 746, 380, 746, 340); c.close_path()

# counter
def counter(c): c.rectangle(40, 650, 760, 46)
def cabinets(c): c.rectangle(40, 696, 760, 364)
def doors(c):
    for x in (60, 310, 560):
        p_rect(c, x, 724, 220, 160, 10)
def d_doors(c):
    for x in (60, 310, 560):
        p_rect(c, x + 18, 742, 184, 124, 6)
def knobs(c):
    for x in (255, 335, 585): p_circle(c, x, 804, 9)

# mixing bowl with dough and spoon
def bowl(c): c.move_to(80, 560); c.curve_to(80, 660, 280, 660, 280, 560); c.close_path()
def dough(c): p_ellipse(c, 180, 560, 100, 18)
def bowl_spoon(c):
    c.save(); c.translate(225, 520); c.rotate(0.55); p_rect(c, -6, -70, 12, 110, 5); c.restore()
def d_bowl(c):
    c.move_to(95, 600); c.curve_to(140, 615, 220, 615, 265, 600)

# rolling pin and rolled dough sheet with cutter
def sheet(c):
    c.move_to(470, 610); c.curve_to(520, 590, 640, 595, 700, 615); c.curve_to(730, 640, 690, 662, 620, 660)
    c.curve_to(560, 664, 470, 660, 455, 640); c.curve_to(450, 625, 458, 615, 470, 610); c.close_path()
def cutouts(c):
    _star(c, 560, 628, 18, 8); p_circle(c, 640, 632, 15)
def pin_body(c):
    c.save(); c.translate(600, 585); c.rotate(-0.08); p_rect(c, -95, -20, 190, 40, 18); c.restore()
def pin_handles(c):
    c.save(); c.translate(600, 585); c.rotate(-0.08); p_rect(c, -140, -9, 46, 18, 8); p_rect(c, 94, -9, 46, 18, 8); c.restore()
def cutter(c): _star(c, 735, 660, 26, 12)
def cutter_in(c): _star(c, 735, 660, 15, 7)

def _star(c, cx, cy, ro, ri, rot=-math.pi / 2):
    pts = []
    for k in range(10):
        r = ro if k % 2 == 0 else ri
        a = rot + k * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    p_poly(c, pts)

# baking tray with cookies, front and centre on the counter
def tray(c): p_rect(c, 190, 700, 480, 26, 10)
def tray_top(c): c.move_to(180, 702); c.line_to(680, 702); c.line_to(650, 638); c.line_to(210, 638); c.close_path()
COOKIES_STAR = [(265, 672), (430, 672), (595, 672)]
COOKIES_HEART = [(348, 674), (513, 674)]
def cookies_star(c):
    for x, y in COOKIES_STAR: _star(c, x, y, 30, 14, -math.pi / 2)
def _heart(c, x, y, s):
    c.move_to(x, y + s); c.curve_to(x - 2 * s, y - 0.2 * s, x - 0.9 * s, y - 1.5 * s, x, y - 0.6 * s)
    c.curve_to(x + 0.9 * s, y - 1.5 * s, x + 2 * s, y - 0.2 * s, x, y + s); c.close_path()
def cookies_heart(c):
    for x, y in COOKIES_HEART: _heart(c, x, y, 20)
def icing(c):
    for x, y in COOKIES_STAR: p_circle(c, x, y, 7)
    for x, y in COOKIES_HEART: p_circle(c, x, y - 3, 6)

# glass of milk and a plate of finished cookies in front (bottom of page, as if on the table in front of the counter)
def table(c): c.move_to(40, 905); c.line_to(800, 905); c.line_to(800, 1060); c.line_to(40, 1060); c.close_path()
def d_table(c):
    for y in (960, 1015): c.move_to(40, y); c.line_to(800, y)
def plate(c): p_ellipse(c, 300, 960, 150, 40)
def plate_in(c): p_ellipse(c, 300, 958, 110, 26)
def plate_cookies(c):
    for x, y in ((250, 950), (320, 945), (285, 965), (355, 962)):
        p_circle(c, x, y, 26)
def chips(c):
    for x, y in ((250, 950), (320, 945), (285, 965), (355, 962)):
        for dx, dy in ((-9, -6), (8, -3), (-2, 9)):
            p_circle(c, x + dx, y + dy, 3.5)
def glass(c): c.move_to(560, 860); c.line_to(640, 860); c.line_to(632, 1000); c.line_to(568, 1000); c.close_path()
def milk(c): c.move_to(564, 900); c.line_to(636, 900); c.line_to(632, 1000); c.line_to(568, 1000); c.close_path()
def mitt(c):
    c.move_to(680, 1030); c.line_to(680, 950); c.curve_to(680, 905, 760, 905, 760, 950); c.line_to(760, 1030); c.close_path()
def thumb(c): p_ellipse(c, 676, 970, 16, 26)
def mitt_cuff(c): p_rect(c, 676, 1015, 88, 30, 6)
def d_mitt(c):
    for y in (950, 980):
        c.move_to(690, y); c.line_to(750, y)

REGIONS = [
    ('wall', wall, '#f1dfc2', '#e2cba8', None),
    ('tiles', tiles, '#d9e4e0', None, d_tiles),
    ('flag_a', flags(0), '#c9705e', None, bunting_line),
    ('flag_b', flags(1), '#e3b65a', None, None),
    ('flag_c', flags(2), '#7d9a86', None, None),
    ('cord', cord, '#5a4c40', None, None),
    ('lamp', lamp, '#d98a5f', '#c2744b', None),
    ('bulb', bulb, '#fbe7a1', None, None),
    ('shelf', shelf, '#9c6a45', None, None),
    ('bracket', bracket, '#9c6a45', None, None),
    ('jar_bodies', jar_bodies, '#e9ddc3', None, None),
    ('jar_lids', jar_lids, '#c9705e', None, None),
    ('jar_labels', jar_labels, '#fbf6ea', None, d_jars),
    ('rail', rail, '#8a7a6c', None, None),
    ('spoon', spoon, '#b58052', None, None),
    ('whisk', whisk, '#c8c4bc', None, d_whisk),
    ('ladle', ladle, '#7d9a86', None, None),
    ('counter', counter, '#c49a6c', None, None),
    ('cabinets', cabinets, '#8fae96', '#7a9a82', None),
    ('doors', doors, '#9fbca5', None, d_doors),
    ('knobs', knobs, '#e3b65a', None, None),
    ('bowl', bowl, '#e8a96a', '#d08f52', d_bowl),
    ('dough', dough, '#f3dfb6', None, None),
    ('bowl_spoon', bowl_spoon, '#b58052', None, None),
    ('sheet', sheet, '#f3dfb6', None, None),
    ('cutouts', cutouts, '#e7c99a', None, None),
    ('pin_handles', pin_handles, '#9c6a45', None, None),
    ('pin_body', pin_body, '#d7a974', None, None),
    ('cutter', cutter, '#c8c4bc', None, None),
    ('cutter_in', cutter_in, '#f1dfc2', None, None),
    ('tray', tray, '#a7a39c', None, None),
    ('tray_top', tray_top, '#c8c4bc', None, None),
    ('cookies_star', cookies_star, '#d99a52', None, None),
    ('cookies_heart', cookies_heart, '#d99a52', None, None),
    ('icing', icing, '#f6c0c8', None, None),
    ('table', table, '#b98858', '#a1744a', d_table),
    ('plate', plate, '#f4f1ea', None, None),
    ('plate_in', plate_in, '#a8c3d6', None, None),
    ('plate_cookies', plate_cookies, '#d99a52', None, None),
    ('chips', chips, '#6b4630', None, None),
    ('glass', glass, '#dfeaf0', None, None),
    ('milk', milk, '#fbfaf6', None, None),
    ('thumb', thumb, '#c4524a', None, None),
    ('mitt', mitt, '#c4524a', '#a8423b', d_mitt),
    ('mitt_cuff', mitt_cuff, '#f1e4cc', None, None),
]
ORDER = ['wall', 'flag_a', 'flag_b', 'flag_c', 'cord', 'lamp', 'bulb', 'shelf', 'bracket', 'jar_bodies', 'jar_lids', 'jar_labels', 'rail', 'spoon', 'whisk', 'ladle',
         'tiles', 'counter', 'bowl', 'dough', 'bowl_spoon', 'sheet', 'cutouts', 'pin_body', 'pin_handles', 'cutter', 'cutter_in',
         'tray_top', 'tray', 'cookies_star', 'cookies_heart', 'icing', 'cabinets', 'doors', 'knobs', 'table', 'plate', 'plate_in',
         'plate_cookies', 'chips', 'glass', 'milk', 'mitt', 'thumb', 'mitt_cuff']
SHADE = {'wall': ((0, -1), 0.3), 'lamp': ((1, 0), 0.4), 'cabinets': ((0, 1), 0.3), 'bowl': ((1, 0), 0.4),
         'table': ((0, 1), 0.35), 'mitt': ((1, 0), 0.35)}
page_snow_clip = None
PAGE_GLOW = (420, 200)       # pendant lamp switches on
PAGE_GLOW_AFTER = 'bulb'
