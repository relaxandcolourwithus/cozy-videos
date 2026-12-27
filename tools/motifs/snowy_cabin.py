"""Motif: little log cabin in the snow at night - glowing windows, pines, a lantern, snowman and sled (page coords 840x1100)."""
import math
from helpers import p_rect, p_ellipse, p_circle, p_poly

TITLE = 'Snowy cabin'

def sky(c): c.rectangle(40, 40, 760, 640)
def moon(c): p_circle(c, 165, 140, 48)
def d_moon(c): p_circle(c, 150, 128, 9); p_circle(c, 180, 158, 6)
STARS = [(300, 95), (420, 70), (560, 120), (690, 80), (740, 190), (250, 230), (660, 300), (470, 180), (90, 280), (360, 160)]
def _star(c, cx, cy, ro, ri):
    pts = []
    for k in range(10):
        r = ro if k % 2 == 0 else ri; a = -math.pi / 2 + k * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    p_poly(c, pts)
def stars(c):
    for i, (x, y) in enumerate(STARS): _star(c, x, y, 13 if i % 3 else 17, 6)
def hills(c):
    c.move_to(40, 520); c.curve_to(200, 450, 330, 470, 440, 520); c.curve_to(560, 460, 700, 440, 800, 500)
    c.line_to(800, 700); c.line_to(40, 700); c.close_path()

def _pine(c, x, base, h, w):
    # three stacked tiers
    for k in range(3):
        top = base - h + k * h * 0.26
        bot = base - h * 0.62 + k * h * 0.27
        ww = w * (0.55 + 0.25 * k)
        p_poly(c, [(x, top), (x + ww, bot), (x - ww, bot)])
PINES_BACK = [(240, 575, 190, 52), (660, 560, 180, 50)]
PINES_FRONT = [(115, 790, 330, 82), (740, 780, 330, 82)]
def pines_back(c):
    for x, b, h, w in PINES_BACK: _pine(c, x, b, h, w)
def pines_front(c):
    for x, b, h, w in PINES_FRONT: _pine(c, x, b, h, w)
def trunks(c):
    for x, b, h, w in PINES_BACK + PINES_FRONT: p_rect(c, x - 9, b - h * 0.08, 18, h * 0.12, 3)
def pine_snow(c):
    for x, b, h, w in PINES_FRONT:
        for k in range(3):
            bot = b - h * 0.62 + k * h * 0.27; ww = w * (0.55 + 0.25 * k)
            c.move_to(x - ww, bot); c.curve_to(x - ww * 0.5, bot - 12, x + ww * 0.5, bot - 4, x + ww, bot)
            c.curve_to(x + ww * 0.5, bot + 8, x - ww * 0.5, bot + 6, x - ww, bot); c.close_path()

# cabin
CX0, CX1, CY0, CY1 = 290, 590, 470, 720
def chimney(c): p_rect(c, 510, 340, 46, 110, 3)
def chimney_cap(c): p_rect(c, 502, 330, 62, 18, 6)
def smoke(c):
    p_circle(c, 545, 300, 18); p_circle(c, 565, 262, 22); p_circle(c, 595, 222, 26)
def body(c): c.rectangle(CX0, CY0, CX1 - CX0, CY1 - CY0)
def d_logs(c):
    for y in range(CY0 + 28, CY1, 28):
        c.move_to(CX0, y); c.line_to(CX1, y)
def log_ends(c):
    for y in range(CY0 + 14, CY1, 28):
        p_circle(c, CX0 - 2, y, 12); p_circle(c, CX1 + 2, y, 12)
def roof(c): p_poly(c, [(260, 485), (440, 340), (620, 485)])
def roof_snow(c):
    c.move_to(250, 488); c.line_to(440, 330); c.line_to(630, 488)
    c.curve_to(610, 500, 595, 480, 580, 470); c.line_to(440, 360); c.line_to(300, 470)
    c.curve_to(285, 482, 268, 500, 250, 488); c.close_path()
def gable(c): p_poly(c, [(300, 470), (440, 360), (580, 470)])
def gable_window(c): p_circle(c, 440, 425, 26)
def d_gable(c):
    c.move_to(414, 425); c.line_to(466, 425); c.move_to(440, 399); c.line_to(440, 451)
def door(c): p_arch_door(c)
def p_arch_door(c):
    c.move_to(400, CY1); c.line_to(400, 600); c.arc(440, 600, 40, math.pi, 2 * math.pi); c.line_to(480, CY1); c.close_path()
def d_door(c):
    p_circle(c, 468, 660, 4)
    for x in (420, 440, 460): c.move_to(x, 572 if x == 440 else 578); c.line_to(x, CY1)
def door_wreath(c): p_circle(c, 440, 605, 18); p_circle(c, 440, 605, 9)
door_wreath.eo = True
WINDOWS = [(310, 560, 70, 76), (500, 560, 70, 76)]
def win_frames(c):
    for x, y, w, h in WINDOWS: p_rect(c, x - 8, y - 8, w + 16, h + 16, 4)
def win_glass(c):
    for x, y, w, h in WINDOWS: c.rectangle(x, y, w, h)
def d_win(c):
    for x, y, w, h in WINDOWS:
        c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.move_to(x, y + h / 2); c.line_to(x + w, y + h / 2)
def sills(c):
    for x, y, w, h in WINDOWS: p_rect(c, x - 14, y + h + 6, w + 28, 14, 5)
def step(c): p_rect(c, 380, 716, 120, 18, 5)

# ground snow and path
def ground(c):
    c.move_to(40, 700); c.curve_to(250, 680, 600, 690, 800, 705); c.line_to(800, 1060); c.line_to(40, 1060); c.close_path()
def path(c):
    c.move_to(395, 732); c.line_to(485, 732); c.curve_to(520, 830, 600, 920, 640, 1060); c.line_to(380, 1060)
    c.curve_to(400, 940, 360, 830, 395, 732); c.close_path()
def d_ground(c):
    for x, y in ((120, 880), (250, 980), (690, 900), (760, 1000), (200, 820)):
        c.move_to(x - 30, y); c.curve_to(x - 10, y - 10, x + 10, y - 10, x + 30, y)
def d_path(c):
    for k, (x, y) in enumerate(((440, 770), (460, 830), (480, 900), (510, 970), (530, 1030))):
        p_ellipse(c, x - 14, y, 8, 5); p_ellipse(c, x + 14, y + 12, 8, 5)

# fence on the left
FENCE = [70, 120, 170, 220]
def fence_rails(c): c.rectangle(55, 770, 200, 12); c.rectangle(55, 810, 200, 12)
def posts(c):
    for x in FENCE: p_poly(c, [(x - 12, 860), (x - 12, 760), (x, 744), (x + 12, 760), (x + 12, 860)])
def post_caps(c):
    for x in FENCE: p_ellipse(c, x, 748, 16, 7)

# lantern post beside the path
def lamp_post(c): p_rect(c, 339, 770, 12, 200, 3); p_ellipse(c, 345, 972, 22, 7)
def lamp_cage(c): p_poly(c, [(321, 722), (369, 722), (363, 778), (327, 778)])
def lamp_light(c): p_rect(c, 331, 732, 28, 40, 4)
def lamp_roof(c): p_poly(c, [(313, 724), (345, 694), (377, 724)])

# snowman on the right
def sm_base(c): p_circle(c, 700, 960, 62)
def sm_mid(c): p_circle(c, 700, 872, 44)
def sm_head(c): p_circle(c, 700, 805, 32)
def d_snowman(c):
    p_circle(c, 690, 798, 3.5); p_circle(c, 712, 798, 3.5)
    c.move_to(690, 818); c.curve_to(696, 823, 706, 823, 712, 818)
    for y in (862, 885, 940, 970): p_circle(c, 700, y, 4)
def nose(c): p_poly(c, [(700, 806), (730, 812), (700, 814)])
def scarf(c): p_rect(c, 664, 828, 74, 16, 7); p_rect(c, 712, 836, 18, 46, 6)
def hat(c): p_rect(c, 676, 744, 48, 38, 4); p_rect(c, 664, 776, 72, 10, 4)
def hat_band(c): c.rectangle(676, 766, 48, 10)
def arms(c):
    c.move_to(658, 868); c.line_to(612, 838); c.line_to(616, 832); c.line_to(660, 860); c.close_path()
    c.move_to(742, 868); c.line_to(790, 840); c.line_to(786, 834); c.line_to(740, 860); c.close_path()

# sled leaning at the cabin's left
def sled(c):
    c.move_to(262, 640); c.line_to(300, 640); c.line_to(290, 740); c.line_to(252, 740); c.close_path()
def sled_runner(c):
    c.move_to(244, 750); c.line_to(250, 630); c.curve_to(252, 618, 262, 616, 266, 626); c.line_to(258, 626)
    c.line_to(252, 742); c.line_to(300, 744); c.line_to(300, 752); c.close_path()
def d_sled(c):
    for y in (665, 690, 715): c.move_to(260, y); c.line_to(296, y)

REGIONS = [
    ('sky', sky, '#2f4566', '#24375a', None),
    ('stars', stars, '#f6dc8a', None, None),
    ('moon', moon, '#f7ebc2', None, d_moon),
    ('smoke', smoke, '#c9ced6', None, None),
    ('hills', hills, '#dfe7f0', '#c9d5e3', None),
    ('pines_back', pines_back, '#4f7a62', None, None),
    ('chimney', chimney, '#a9675a', None, None),
    ('chimney_cap', chimney_cap, '#8a8f99', None, None),
    ('ground', ground, '#eef3f8', '#d6e0eb', d_ground),
    ('log_ends', log_ends, '#c99a6b', None, None),
    ('body', body, '#9c6a45', '#83563a', d_logs),
    ('roof', roof, '#7a4a3a', None, None),
    ('gable', gable, '#b07a4f', None, None),
    ('gable_window', gable_window, '#f7c76a', None, d_gable),
    ('roof_snow', roof_snow, '#f6f8fb', None, None),
    ('win_frames', win_frames, '#6b4a33', None, None),
    ('win_glass', win_glass, '#f7c76a', None, d_win),
    ('sills', sills, '#f6f8fb', None, None),
    ('door', door, '#c4524a', '#a8423b', d_door),
    ('door_wreath', door_wreath, '#5f8c5a', None, None),
    ('step', step, '#a89a8c', None, None),
    ('path', path, '#cdd8e6', None, d_path),
    ('sled_runner', sled_runner, '#8a5a3a', None, None),
    ('sled', sled, '#c95f55', None, d_sled),
    ('trunks', trunks, '#6b4a33', None, None),
    ('pines_front', pines_front, '#3f6b52', '#335a45', None),
    ('pine_snow', pine_snow, '#f6f8fb', None, None),
    ('fence_rails', fence_rails, '#a7714a', None, None),
    ('posts', posts, '#b98858', None, None),
    ('post_caps', post_caps, '#f6f8fb', None, None),
    ('lamp_post', lamp_post, '#3e3a40', None, None),
    ('lamp_cage', lamp_cage, '#3e3a40', None, None),
    ('lamp_light', lamp_light, '#f8d27a', None, None),
    ('lamp_roof', lamp_roof, '#3e3a40', None, None),
    ('arms', arms, '#7a5236', None, None),
    ('sm_base', sm_base, '#f4f7fb', '#dbe3ee', None),
    ('sm_mid', sm_mid, '#f4f7fb', '#dbe3ee', None),
    ('scarf', scarf, '#e3b65a', None, None),
    ('sm_head', sm_head, '#f4f7fb', None, d_snowman),
    ('nose', nose, '#ef8a3c', None, None),
    ('hat', hat, '#3e3a40', None, None),
    ('hat_band', hat_band, '#c4524a', None, None),
]
ORDER = ['sky', 'moon', 'stars', 'hills', 'pines_back', 'chimney', 'chimney_cap', 'smoke', 'roof', 'gable', 'gable_window',
         'roof_snow', 'body', 'log_ends', 'win_frames', 'win_glass', 'sills', 'door', 'door_wreath', 'step', 'ground', 'path',
         'sled', 'sled_runner', 'fence_rails', 'posts', 'post_caps', 'trunks', 'pines_front', 'pine_snow',
         'lamp_post', 'lamp_cage', 'lamp_roof', 'lamp_light', 'sm_base', 'sm_mid', 'sm_head', 'arms', 'scarf', 'nose', 'hat', 'hat_band']
SHADE = {'sky': ((0, -1), 0.4), 'hills': ((0, 1), 0.35), 'ground': ((0, 1), 0.3), 'body': ((1, 0), 0.3), 'door': ((1, 0), 0.35),
         'pines_front': ((1, 0), 0.4), 'sm_base': ((1, 1), 0.35), 'sm_mid': ((1, 1), 0.35)}
def page_snow_clip(c):
    """Snow falls over the night scene once the sky is coloured."""
    c.rectangle(40, 40, 760, 700)
PAGE_SNOW_AFTER = 'sky'
PAGE_GLOW = (345, 750)       # lantern glow once its light is coloured
PAGE_GLOW_AFTER = 'lamp_light'
