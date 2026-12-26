"""Motif: cozy reading nook with armchair, bookshelf, lamp and a sleeping cat (page coords 840x1100)."""
import math
from helpers import p_rect, p_ellipse, p_circle, p_poly, eo

TITLE = 'Cozy reading nook'

def wall(c): c.rectangle(40, 40, 760, 640)
def floor(c): c.rectangle(40, 680, 760, 380)
def skirting(c): c.rectangle(40, 668, 760, 22)
# picture on the wall
def pic_frame(c): p_rect(c, 270, 95, 170, 130, 4); p_rect(c, 286, 111, 138, 98, 2)
pic_frame.eo = True
def pic_sky(c): c.rectangle(286, 111, 138, 98)
def pic_mtn(c): p_poly(c, [(286, 209), (286, 185), (330, 140), (360, 170), (385, 150), (424, 192), (424, 209)])
def pic_sun(c): p_circle(c, 395, 135, 12)
# bookshelf
SH_X0, SH_X1, SH_Y0, SH_Y1 = 560, 765, 110, 560
def shelf(c):
    c.rectangle(SH_X0, SH_Y0, SH_X1 - SH_X0, SH_Y1 - SH_Y0)
    for k in range(3):
        y0 = SH_Y0 + 18 + k * 142
        c.rectangle(SH_X0 + 16, y0, SH_X1 - SH_X0 - 32, 124)
shelf.eo = True
BOOKS = []
_cols = ['r', 'g', 'b', 'y', 'p']
_x = None
for k in range(3):
    base = SH_Y0 + 18 + k * 142 + 124
    x = SH_X0 + 22
    i = k * 2
    while x < SH_X1 - 46:
        w = [22, 26, 18, 30, 24][i % 5]; h = [96, 108, 84, 100, 112][(i * 3) % 5]
        if k == 1 and 640 < x < 700:     # a little stack lying flat
            BOOKS.append(('flat', x, base - 22, 70, 20, _cols[(i + 1) % 5])); BOOKS.append(('flat', x + 5, base - 42, 62, 20, _cols[(i + 3) % 5]))
            x += 76; i += 1; continue
        BOOKS.append(('up', x, base - h, w, h, _cols[i % 5])); x += w + 3; i += 1
def books(col):
    def f(c):
        for kind, x, y, w, h, cl in BOOKS:
            if cl == col: p_rect(c, x, y, w, h, 3)
    return f
def book_details(col):
    def f(c):
        for kind, x, y, w, h, cl in BOOKS:
            if cl == col and kind == 'up':
                c.move_to(x + 4, y + 14); c.line_to(x + w - 4, y + 14); c.move_to(x + 4, y + h - 16); c.line_to(x + w - 4, y + h - 16)
    return f
def pot(c): p_poly(c, [(610, 70), (668, 70), (660, 110), (618, 110)])
LEAVES = [(612, 75, -0.9), (600, 98, -1.4), (598, 128, -1.6), (668, 75, 0.9), (680, 100, 1.4), (684, 132, 1.6), (639, 55, 0)]
def leaves(c):
    for x, y, a in LEAVES:
        c.save(); c.translate(x, y); c.rotate(a); p_ellipse(c, 0, -16, 11, 20); c.restore()
# floor lamp
def lamp_shade(c): p_poly(c, [(75, 300), (165, 300), (185, 380), (55, 380)])
def lamp_base(c): p_ellipse(c, 120, 720, 46, 13)
def lamp_pole(c): p_rect(c, 115, 380, 10, 340, 3)
# armchair
def chair_back(c): p_rect(c, 210, 360, 290, 300, 60)
def chair_arm_l(c): p_rect(c, 168, 520, 90, 220, 40)
def chair_arm_r(c): p_rect(c, 452, 520, 90, 220, 40)
def chair_seat(c): p_rect(c, 240, 600, 230, 110, 24)
def chair_legs(c): p_rect(c, 190, 735, 22, 40, 5); p_rect(c, 498, 735, 22, 40, 5)
def cushion(c): p_rect(c, 285, 470, 140, 120, 34)
def blanket(c):
    c.move_to(452, 540); c.curve_to(490, 525, 530, 530, 548, 560); c.line_to(560, 760); c.curve_to(540, 780, 505, 775, 480, 760)
    c.curve_to(470, 700, 455, 620, 452, 540); c.close_path()
def d_blanket(c):
    for k in range(1, 5):
        t = k / 5
        c.move_to(452 + 8 * t, 540 + 200 * t); c.line_to(552 + 6 * t, 560 + 200 * t)
    for k in range(1, 4):
        x = 465 + k * 22; c.move_to(x, 535); c.line_to(x + 10, 770)
def d_cushion(c):
    c.move_to(300, 485); c.curve_to(340, 520, 380, 520, 410, 485)
def d_chair(c):
    c.move_to(255, 400); c.curve_to(300, 380, 410, 380, 455, 400)
# side table + tea
def table_top(c): p_ellipse(c, 640, 640, 80, 20)
def table_leg(c): p_rect(c, 632, 650, 16, 120, 4); p_ellipse(c, 640, 772, 44, 11)
def cup(c):
    c.move_to(605, 600); c.line_to(605, 628); c.curve_to(605, 645, 620, 650, 632, 650); c.curve_to(644, 650, 659, 645, 659, 628); c.line_to(659, 600); c.close_path()
def cup_handle(c): p_ellipse(c, 666, 620, 14, 14); p_ellipse(c, 666, 620, 7, 7)
cup_handle.eo = True
def tea(c): p_ellipse(c, 632, 600, 27, 6)
def d_steam(c):
    for x0 in (622, 642):
        c.move_to(x0, 588); c.curve_to(x0 - 12, 570, x0 + 12, 552, x0, 535)
def table_books(c): p_rect(c, 676, 612, 34, 22, 3)
# rug
def rug_outer(c): p_ellipse(c, 410, 905, 345, 115); p_ellipse(c, 410, 905, 300, 92)
rug_outer.eo = True
def rug_inner(c): p_ellipse(c, 410, 905, 300, 92)
def rug_center(c): p_ellipse(c, 410, 905, 210, 58)
def d_rug(c):
    for k in range(18):
        a = math.pi * 2 * k / 18
        x, y = 410 + 345 * math.cos(a), 905 + 115 * math.sin(a)
        c.move_to(x, y); c.line_to(410 + 362 * math.cos(a), 905 + 124 * math.sin(a))
# sleeping cat on the rug
def cat_tail(c):
    c.move_to(560, 900); c.curve_to(620, 905, 630, 960, 560, 968); c.curve_to(500, 975, 440, 965, 400, 955)
    c.curve_to(445, 950, 500, 958, 550, 952); c.curve_to(598, 946, 595, 918, 556, 914); c.close_path()
def cat_body(c): p_ellipse(c, 470, 895, 110, 56)
def cat_ear_l(c): p_poly(c, [(325, 842), (334, 800), (360, 830)])
def cat_ear_r(c): p_poly(c, [(368, 826), (392, 800), (397, 842)])
def cat_head(c): p_ellipse(c, 362, 870, 50, 42)
def d_cat_head(c):
    c.move_to(338, 868); c.curve_to(344, 875, 352, 875, 357, 868)
    c.move_to(368, 868); c.curve_to(373, 875, 381, 875, 386, 868)
    c.move_to(358, 884); c.line_to(366, 884)
    for s in (-1, 1):
        for dy in (-3, 4):
            c.move_to(362 + s * 22, 886 + dy); c.line_to(362 + s * 48, 882 + dy * 2)
def d_cat_body(c):
    for k in range(4):
        x = 440 + k * 30
        c.move_to(x, 842 + abs(k - 1.5) * 4); c.curve_to(x + 8, 860, x + 6, 875, x - 2, 885)
def cat_paw(c): p_ellipse(c, 398, 910, 26, 13)
# yarn basket
def basket(c): p_poly(c, [(105, 935), (215, 935), (205, 1000), (115, 1000)])
def d_basket(c):
    for y in (955, 975): c.move_to(110, y); c.line_to(210, y)
def yarn(c): p_circle(c, 140, 925, 26); p_circle(c, 182, 928, 22)
def d_yarn(c):
    for cx, cy, r in ((140, 925, 26), (182, 928, 22)):
        c.move_to(cx - r * 0.7, cy - r * 0.5); c.curve_to(cx, cy - r * 0.1, cx + r * 0.2, cy + r * 0.4, cx + r * 0.6, cy + r * 0.7)
        c.move_to(cx - r * 0.8, cy + r * 0.1); c.curve_to(cx - r * 0.3, cy + r * 0.3, cx, cy + r * 0.7, cx + r * 0.2, cy + r * 0.95)
def d_floor(c):
    for y in (760, 850, 960, 1030):
        c.move_to(40, y); c.line_to(800, y)
    for x, y0, y1 in ((150, 680, 760), (420, 680, 760), (690, 680, 760), (280, 760, 850), (560, 760, 850), (120, 960, 1030), (640, 960, 1030), (380, 1030, 1060)):
        c.move_to(x, y0); c.line_to(x, y1)
def d_wall(c):
    for x in range(100, 800, 70):
        c.move_to(x, 52); c.line_to(x, 70)

# name, path, colour, shade colour, details  (painter order)
REGIONS = [
    ('wall', wall, '#ead3b4', '#dcbf9a', d_wall),
    ('floor', floor, '#c99a6b', '#b3845a', d_floor),
    ('skirting', skirting, '#f3e7d3', None, None),
    ('pic_frame', pic_frame, '#b07a4f', None, None),
    ('pic_sky', pic_sky, '#bcd3e3', None, None),
    ('pic_sun', pic_sun, '#f4c552', None, None),
    ('pic_mtn', pic_mtn, '#7d9a86', None, None),
    ('shelf', shelf, '#9c6a45', '#83563a', None),
    ('books_r', books('r'), '#c0574b', None, book_details('r')),
    ('books_g', books('g'), '#6f9a74', None, book_details('g')),
    ('books_b', books('b'), '#5b7aa6', None, book_details('b')),
    ('books_y', books('y'), '#e3b65a', None, book_details('y')),
    ('books_p', books('p'), '#b58db5', None, book_details('p')),
    ('leaves', leaves, '#5f8f5c', None, None),
    ('pot', pot, '#c9704b', None, None),
    ('lamp_pole', lamp_pole, '#6b5b4d', None, None),
    ('lamp_base', lamp_base, '#6b5b4d', None, None),
    ('lamp_shade', lamp_shade, '#f2d38a', '#e2b866', None),
    ('rug_outer', rug_outer, '#c9705e', None, d_rug),
    ('rug_inner', rug_inner, '#f0d2b0', None, None),
    ('rug_center', rug_center, '#d98f7a', None, None),
    ('chair_legs', chair_legs, '#5b3f2c', None, None),
    ('chair_back', chair_back, '#7f9e86', '#67856f', d_chair),
    ('chair_seat', chair_seat, '#8fae96', None, None),
    ('chair_arm_l', chair_arm_l, '#7f9e86', '#67856f', None),
    ('chair_arm_r', chair_arm_r, '#7f9e86', '#67856f', None),
    ('cushion', cushion, '#f1d9a6', None, d_cushion),
    ('blanket', blanket, '#c95f55', '#a94a42', d_blanket),
    ('table_leg', table_leg, '#8b5e3c', None, None),
    ('table_top', table_top, '#a7714a', None, None),
    ('cup_handle', cup_handle, '#f3f1ec', None, None),
    ('cup', cup, '#f3f1ec', '#dcd8cf', None),
    ('tea', tea, '#b5743f', None, d_steam),
    ('table_books', table_books, '#5b7aa6', None, None),
    ('basket', basket, '#c8a06a', None, d_basket),
    ('yarn', yarn, '#e98b8b', None, d_yarn),
    ('cat_tail', cat_tail, '#e8a25c', None, None),
    ('cat_body', cat_body, '#e8a25c', '#d18a46', d_cat_body),
    ('cat_paw', cat_paw, '#f6dcc0', None, None),
    ('cat_ear_l', cat_ear_l, '#e8a25c', None, None),
    ('cat_ear_r', cat_ear_r, '#e8a25c', None, None),
    ('cat_head', cat_head, '#e8a25c', None, d_cat_head),
]
ORDER = ['wall', 'pic_frame', 'pic_sky', 'pic_mtn', 'pic_sun', 'shelf', 'books_r', 'books_g', 'books_b', 'books_y', 'books_p',
         'pot', 'leaves', 'skirting', 'floor', 'lamp_shade', 'lamp_pole', 'lamp_base', 'chair_back', 'chair_arm_l', 'chair_arm_r',
         'chair_seat', 'chair_legs', 'cushion', 'blanket', 'table_top', 'table_leg', 'cup', 'cup_handle', 'tea', 'table_books',
         'rug_outer', 'rug_inner', 'rug_center', 'basket', 'yarn', 'cat_body', 'cat_tail', 'cat_head', 'cat_ear_l', 'cat_ear_r', 'cat_paw']
SHADE = {'wall': ((0, -1), 0.3), 'floor': ((0, 1), 0.35), 'shelf': ((1, 0), 0.3), 'lamp_shade': ((1, 0), 0.4),
         'chair_back': ((1, 0), 0.35), 'chair_arm_l': ((0, 1), 0.4), 'chair_arm_r': ((1, 0), 0.4), 'blanket': ((1, 0), 0.4),
         'cup': ((1, 0), 0.4), 'cat_body': ((0, 1), 0.35)}
page_snow_clip = None
PAGE_GLOW = (120, 360)      # lamp glow once the shade is coloured
PAGE_GLOW_AFTER = 'lamp_shade'
