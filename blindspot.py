from fonts import font
from PIL import Image, ImageDraw, ImageFont
import math
from math import sin, cos, pi
K = '#142039'
W = '#fff9ec'
Y = '#ffcc32'
R = '#f43143'
T = '#40dfc0'
B = '#27385b'

def txt(x, y, s, n, c=K):
    d.text((x, y), s, fill=c, font=font(int(n)), anchor='mm')

def el(x, y, a, b, c, o=None, w=6):
    d.ellipse((x - a, y - b, x + a, y + b), c, o, w)

def dot(x, y, r, c, o=None, w=6):
    el(x, y, r, r, c, o, w)

def line(p, c=K, w=10):
    d.line(p, c, w, joint='curve')
    for x, y in p:
        dot(x, y, w / 2, c)

def box(x, y, w, h, c):
    d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), h / 2, c)

def ease(a):
    a = max(0, min(1, a))
    return a * a * (3 - 2 * a)

def rays(x, y, r, c):
    for i in range(10):
        a = i * pi / 5 + t * 0.6
        line([(x + cos(a) * u, y + sin(a) * u) for u in (r, r + 14 + 7 * sin(t * 14))], c, 5)

def guy(x, y, s, g=False, point=False, talk=False):
    d0 = T if g else Y
    h = y + s * (6 * sin(6 * t) - 188)

    def p(a, b):
        return (x + s * a, h + s * b)
    el(x, y + 6 * s, 85 * s, 9 * s, '#dcdacf' if t < 12 else B)

    def l(*a, c=K, w=10):
        line([p(*z) for z in a], c, max(2, int(w * s)))
    for side in [-1, 1]:
        l((0, 116), (side * 32, 144), (side * 43, (y - h) / s), (side * 56, (y - h) / s))
    l((0, 40), (0, 118))
    l((0, 68), (-52, 97), (-24, 116))
    if point:
        l((0, 70), (56, 70), (105, 44 + 8 * sin(8 * t)))
    else:
        l((0, 69), (55, 98), (75, 59 + 16 * sin(9 * t)))
    dot(x, h, 59 * s, 'white', K, int(7 * s))
    for j in [-1, 1]:
        a, b = p(16 * j + 10, -3)
        if g:
            dot(a, b, 16 * s, T, K, max(2, int(4 * s)))
        el(a + 3 * s, b, 4 * s, (1 if t % 2.7 < 0.1 else 8) * s, K)
    if talk:
        el(*p(12, 23), 10 * s, (3 + 9 * abs(sin(t * 19))) * s, K)
    else:
        l((1, 22), (13, 26), (25, 19), w=4)
    if not g:
        d.pieslice((*p(-60, -67), *p(60, 18)), 180, 360, Y, K, int(6 * s))
        l((-6, -25), (78, -25), w=7)
        dot(*p(-4, -67), 7 * s, K)
    l((-21, 56), (12, 60), (24, 54), c=d0, w=10)

def cross():
    line([(600, 539), (666, 539)], K, 11)
    line([(633, 506), (633, 572)], K, 11)

def frame(i):
    global t, d
    t = i / 30
    im = Image.new('RGB', (1920, 1080), W if t < 12 else K)
    d = ImageDraw.Draw(im)
    if t < 12:
        if t < 2.65:
            x = 400 - 800 * ease((t - 2.35) / 0.3)
            guy(x, 829, 2.16, False, True, True)
            txt(1210, 183, 'CAN YOU MAKE', 83)
            txt(1210, 285, 'THIS DOT', 105, R)
            box(1210, 837, 820, 148, Y)
            txt(1210, 834, 'DISAPPEAR?', 111)
            r = 105 + 12 * sin(7 * t)
            rays(1287, 539, r + 42, K)
            dot(1287, 539, r, R)
        else:
            if t < 4.3 or t >= 9.75:
                guy(256, 788, 1.58, True, True, True)
            if t < 4.3:
                txt(960, 161, 'Close your left eye.', 88)
                txt(960, 923, 'Keep your right eye open.', 52)
            elif t < 9.75:
                txt(960, 162, 'Keep looking at the cross.', 69)
                txt(960, 923, 'Slowly move closer.' if t < 8.3 else 'Did the dot vanish?', 64)
            else:
                box(960, 161, 924, 144, Y)
                txt(960, 158, 'IT NEVER MOVED.', 92)
                rays(1287, 539, 69, R)
                txt(960, 923, 'Open both eyes.', 60)
            cross()
            dot(1287, 539, 26, R)
    elif t < 16.7:
        txt(960, 144, 'YOUR BLIND SPOT', 101, T)
        line([(739, 602), (984, 695), (1152, 695)], W, 93)
        line([(739, 602), (984, 695), (1152, 695)], Y, 61)
        dot(555, 565, 296, W)
        dot(555, 565, 269, '#c4f3ec')
        el(319, 565, 64, 148, T, K, 9)
        el(301, 565, 26, 83, K)
        el(406, 565, 45, 133, W, K, 7)
        for j in range(-14, 15):
            if j in [2, 3, 4]:
                continue
            a = j * 0.089
            line([(555 + u * cos(a), 565 + u * sin(a)) for u in [220, 256]], K, 13)
            dot(555 + 217 * cos(a), 565 + 217 * sin(a), 9, '#0b917e')
        dot(790, 630, 44 + 6 * sin(9 * t), None, R, 11)
        line([(838, 603), (1025, 417), (1128, 417)], R, 8)
        txt(1429, 417, 'Optic nerve', 74, W)
        if t >= 14.4:
            box(1440, 590, 670, 117, Y)
            txt(1440, 589, 'No light sensors', 69)
        txt(960, 972, 'The nerve exits here.' if t < 14.4 else 'This tiny patch can’t detect light.', 56, W)
    else:
        txt(960, 149, 'YOUR BRAIN FILLS THE GAP', 91, Y)
        for j, x in enumerate([540, 1380]):
            d.rounded_rectangle((x - 365, 289, x + 365, 774), 55, W)
            for u in range(5):
                y = 393 + u * 69
                line([(x - 310, y), (x + 310, y)], '#169c91', 24)
            if j == 0:
                dot(x, 531, 115, K)
                txt(x, 529, '?', 118, Y)
            else:
                r = 115 * (1 - ease((t - 17.4) / 1.3))
                if r > 0:
                    dot(x, 531, r, K)
            txt(x, 870, ['Missing input', 'What you see'][j], 58, W)
        line([(936, 529), (980, 529)], Y, 10)
        line([(961, 507), (984, 529), (961, 551)], Y, 10)
        txt(960, 994, 'Try it again with one eye closed.', 46, T)
    return im
