from fonts import font
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import random, math
from math import sin, cos, pi, exp
W, H = (1920, 1080)

def sat(x):
    return min(1, max(0, x))

def e(x):
    x = sat(x)
    return x * x * (3 - 2 * x)

def mix(a, b, x):
    return a + (b - a) * x

def col(a, b, x):
    return tuple((round(mix(u, v, sat(x))) for u, v in zip(a, b)))
ink = '#090b1a'
gold = '#ffc169'
white = '#fff7e5'

def dot(x, y, r, c, b=None):
    b = r if b == None else b
    d.ellipse((x - r, y - b, x + r, y + b), c)

def line(p, c, w):
    d.line(p, c, max(1, int(w)), joint='curve')

def poly(p, c):
    d.polygon(p, c)

def P(x, y, z):
    a = F / max(0.01, z - Z)
    return (center + (x - X) * a, C + (Y - y) * a)

def face(p, c):
    poly([P(*q) for q in p], c)

def wall(x, y, z, w, h, c):
    a, b = P(x, y, z)
    r = F * w / (z - Z) / 2
    s = F * h / (z - Z)
    d.rectangle((a - r, b - s, a + r, b), c)

def box(x, y, z, w, h, l, c):
    a = x + (-1 if X < x else 1) * w / 2
    if abs(X - x) > w / 2:
        face([(a, y, z), (a, y + h, z), (a, y + h, z + l), (a, y, z + l)], col(c, (6, 10, 33), 0.42))
    if Y > y + h:
        face([(x + j * w / 2, y + h, z + k * l) for j, k in [(-1, 0), (1, 0), (1, 1), (-1, 1)]], col(c, (163, 160, 204), 0.34))
    wall(x, y, z, w, h, c)

def building(x, z, w, h, seed):
    if z < Z + 0.3:
        return
    a, b = P(x, h, z)
    q = F / (z - Z)
    if a + w * q < 0 or a - w * q > W or b > 1100:
        return
    r = random.Random(seed)
    fog = sat((z - Z - 15) / 125)
    c = col(r.choice([(47, 49, 83), (69, 61, 91), (34, 45, 76), (72, 66, 100), (44, 51, 86)]), (162, 130, 170), fog)
    box(x, -9, z, w, h + 9, 5, c)
    box(x, h - 0.28, z - 0.08, w + 0.28, 0.34, 5.2, col(c, (185, 163, 198), 0.32))
    box(x + 0.6, h, z + 0.6, w * 0.42, 1.15, 2.7, c)
    if seed % 3 == 0:
        wall(x, h, z + 0.7, 0.09, 2.7, ink)
        dot(*P(x, h + 2.7, z + 0.7), max(1, 0.09 * q), '#ff6959')
    for i in range(int(w / 1.55)):
        for j in range(int(h / 2) + 2):
            u = x - w / 2 + 1 + i * 1.55
            v = h - 1.94 - 2 * j
            lit = r.random()
            color = r.choice([(255, 191, 116), (255, 222, 158), (214, 139, 110), (143, 185, 223)])
            if P(u, v + 1.3, z)[1] > 1080:
                break
            wall(u, v, z, 0.91, 1.23, col(c, (9, 20, 57), 0.59))
            wall(u, v + 0.13, z, 0.76, 0.98, col(color, c, 0.13 + fog * 0.61) if lit < 0.37 else col(c, (110, 143, 193), 0.22))
            if q > 26:
                wall(u, v, z, 0.065, 1.17, c)
            if j % 2 == 0 and i % 3 == 0 and (q > 22):
                box(u, v - 0.1, z - 0.53, 1.39, 0.11, 0.53, c)
                wall(u, v + 0.48, z - 0.53, 1.38, 0.055, ink)
                for k in range(-2, 3):
                    wall(u + k * 0.31, v, z - 0.53, 0.045, 0.5, ink)

def tower(x, z):
    a = (82, 58, 80)
    b = (42, 36, 65)
    c = (192, 127, 100)
    box(x, -4, z, 5, 24, 5, a)
    for k in [-1, 1]:
        box(x + 2.24 * k, 0, z - 0.2, 0.42, 20, 5, b)
        wall(x + 2.23 * k, 2, z - 0.22, 0.07, 17, c)
    for i in [-1, 0, 1]:
        wall(x + i, 4, z - 0.03, 0.55, 8, b)
        wall(x + i, 5, z - 0.04, 0.23, 6, gold)
    for y in [12.4, 13, 18.9, 19.7]:
        box(x, y, z - 0.35, 5.72, 0.29, 5.7, b)
        wall(x, y + 0.22, z - 0.36, 5.73, 0.09, gold)
    for k in [-1, 1]:
        face([(x + 2.9 * k, 20, z - 0.4), (x + 2.9 * k, 20, z + 5), (x, 25, z + 2)], '#15213f')
    face([(x - 2.9, 20, z - 0.4), (x + 2.9, 20, z - 0.4), (x, 25, z + 2)], '#294667')
    for i in range(-3, 4):
        line([P(x + i * 0.92, 20, z - 0.4), P(x, 25, z + 2)], '#142343', 3)
    wall(x, 24, z + 2, 0.135, 3, b)
    u, v = P(x, 16, z - 0.1)
    s = F / (z - 0.1 - Z)
    for rad, color in [(2.03, b), (1.87, c), (1.74, b), (1.58, gold), (1.31, '#ffe9b3')]:
        dot(u, v, s * rad, color)

    def hand(a, l):
        return (u + sin(a) * s * l, v - cos(a) * s * l)
    for i in range(12):
        line([hand(i * pi / 6, 1.28), hand(i * pi / 6, 1.49)], b, 0.09 * s)
    line([hand(-1.04, 0.89), (u, v), hand(1.1, 1.16)], b, 0.13 * s)
    dot(u, v, 0.14 * s, b)
    dot(*P(x, 27, z + 2), 0.16 * s, gold)

def bolt(x, y, k):
    global d
    r = random.Random(55)
    p = [(x, y)]
    for i in range(40):
        p.append((p[-1][0] + r.uniform(-45, 32), p[-1][1] - r.uniform(9, 34)))
    for j in [4, 8, 13, 18]:
        a = [p[j]]
        for i in range(10):
            a.append((a[-1][0] + r.uniform(-7, 43) * (-1 if j % 2 else 1), a[-1][1] - r.uniform(-5, 33)))
        line(a, '#bcdfff', 3 * k)
    line(p, '#8dcaff', 14 * k)
    line(p, 'white', 7 * k)

def hero(x, y, s, t):
    shock = e((t - 5.48) / 0.13) * (1 - e((t - 5.75) / 0.7))
    listen = e((t - 3.06) / 0.63) * (1 - e((t - 5.45) / 0.3))
    jump = 42 * shock

    def pt(u, v):
        return (x + s * u, y + s * (v - jump))

    def l(p, c, w):
        a = [pt(*q) for q in p]
        line(a, c, w * s)
        for f in a:
            dot(*f, s * w / 2, c)

    def ball(u, v, r, c, h=None):
        dot(*pt(u, v), r * s, c, None if h == None else h * s)

    def shape(p, c):
        poly([pt(*q) for q in p], c)
    for sign in [-1, 1]:
        l([(sign * 23, -129), (sign * (31 + shock * 12), -65), (sign * 38, -13)], ink, 16)
        l([(sign * 35, -10), (sign * 51, -10)], '#eaeee9', 18)
        l([(sign * 34, -6), (sign * 57, -6)], '#575775', 6)
    dy = 3 * sin(4 * t)
    for j in [-1, 1]:
        f = listen if j < 0 else 0
        end = (j * (66 + f * 17 + shock * 65), -115 - 143 * f - 148 * shock)
        arm = [(j * 37, -213 + dy), (j * (62 + 39 * f + 28 * shock), -166 - 22 * f - 45 * shock), end]
        l(arm, ink, 36)
        l(arm, '#b73236', 29)
        l(arm, '#ef4f39', 21)
        ball(*end, 15, ink)
    shape([(-49, -211), (-31, -240), (33, -240), (49, -211), (56, -106), (-55, -106)], ink)
    shape([(-45, -211), (-30, -236), (31, -236), (45, -211), (52, -111), (-51, -111)], '#bb2e35')
    shape([(-30, -222), (40, -218), (49, -120), (-25, -120)], '#f34d39')
    shape([(-27, -121), (-16, -151), (30, -151), (42, -121)], '#d93b33')
    l([(-34, -223), (0, -211), (40, -222)], '#932634', 24)
    for j in [-1, 1]:
        l([(j * 12, -211), (j * 14, -177 + 5 * j)], white, 3)
    h = -295 + dy - 8 * shock
    u = -11 * listen
    ball(u, h, 88, ink)
    ball(u, h, 84, '#9a4551')
    ball(u + 2, h - 3, 81, '#ffb858')
    ball(u - 2, h + 1, 79, '#101120')
    ball(u - 6, h - 4, 72, '#090b16')
    gaze = 24 + 15 * sin(1.7 * t) + 14 * listen
    for j in [-1, 1]:
        a = u + gaze + j * 17
        v = h - 14 + 6 * listen * j
        ball(a, v, 5 + shock * 3, white, 1 if abs(t - 3) < 0.07 or abs(t - 6.8) < 0.07 else 9 + shock * 4)
        l([(a - 8, v - 19 - 6 * shock), (a + 7, v - 20 + j * 6 * listen - 6 * shock)], white, 3)
    if shock > 0.1 or (t < 4.55 and t > 2.9) or t > 17:
        ball(u + gaze, h + 11, 6, white, 5 + shock * 7)
    else:
        l([(u + gaze - 8, h + 11), (u + gaze + 6, h + 10)], white, 3)

def text(x, y, s, n, c=white):
    d.text((x + 3, y + 5), s, font=font(n), anchor='mm', fill=ink, stroke_width=3)
    d.text((x, y), s, font=font(n), anchor='mm', fill=c)

def city(t, shot):
    global d, F, X, Y, Z, C, center
    center = 960
    if shot == 0:
        X = -7 + 2.5 * t
        Y = 17 + t * 0.6
        Z = 25 - t * 3
        F = 1280
        C = 693
    elif shot == 1:
        a = e((t - 2) / 3.6)
        X = -0.62 + 0.78 * a
        Y = 10.8 + 0.6 * a
        Z = -6 + 3.05 * a - 1.1 * e((t - 5.5) / 1.6)
        C = 535
        F = 1230
    elif shot == 2:
        a = e((t - 7.1) / 10.5)
        X = 11 + 10 * sin(a * pi)
        Y = 22 + 7 * sin(a * pi) - 9 * a
        Z = -13 - 27 * a
        F = 1550
        C = 498
        center = 960 + 600 * e((t - 8) / 4.5)
    else:
        a = e((t - 16) / 4)
        X = -0.3 + 1.0 * a
        Y = 11.5 + 0.4 * a
        Z = -3.5 - 4 * a
        C = 595
        F = 1330
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for j in range(0, 1080, 4):
        d.rectangle((0, j, 1920, j + 4), col((27, 35, 78), (237, 144, 130), j / 930))
    r = random.Random(73)
    for i in range(48):
        x = r.randrange(-300, 2250) - t * 4
        v = r.randrange(-50, 235)
        dot(x, v, r.randrange(85, 340), col((31, 38, 78), (99, 86, 132), v / 390), r.randrange(37, 86))
    if C < 1080:
        d.rectangle((0, C + 240, 1920, 1080), '#343555')
    for z in [112, 91, 75, 61, 48, 35, 22, 10, -3, -16]:
        for j in range(-10, 13):
            x = j * 8.5 + sin(z) * 3
            if z < 60 and -8 < x < 13:
                continue
            if z < 15 and abs(x) < 20:
                continue
            building(x, z, 7.9, 6 + r.randrange(4, 19) if z > 60 else r.randrange(5, 14), z * 100 + j)
        if z == 61:
            tower(6, 55)
    u, v = P(6, 27, 57)
    if shot in [0, 2]:
        dt = t - (0.5 if shot == 0 else 9)
        if 0 <= dt < 0.54:
            bolt(u, v, 1.1 if dt < 0.2 else 0.5)
            im = Image.blend(im, Image.new('RGB', im.size, '#dcfaff'), 0.52 * exp(-dt * 6))
            d = ImageDraw.Draw(im)
    if shot == 2:

        def signal(f, c):
            for j in range(3):
                a = f - j * 0.027
                if not 0 < a < 1:
                    continue
                x, y = P(6 - 7 * a, 27 - 15 * a, 57 - 57 * a)
                x += F * 3.6 * a / (57 - 57 * a - Z)
                s = F / (57 - 57 * a - Z)
                d.arc((x - s * 3.6, y - s * 3.6, x + s * 3.6, y + s * 3.6), 105, 249, c, width=9 - j * 2)
    if shot in [1, 3, 2] and Z < -0.9:
        box(0, 0, -0.65, 12, 10, 3, (44, 38, 65))
        wall(0, 9.85, -0.66, 12, 0.16, '#ffb56c')
        for j in range(-6, 7):
            wall(j * 0.9, 6, -0.67, 0.62, 2.84, '#755566')
            wall(j * 0.9, 6.12, -0.68, 0.53, 2.55, '#ffba70')
        for j in [-5.5, -2.8, 2.8, 5.5]:
            box(j, 10, 0.6, 0.13, 4, 1, (29, 30, 51))
        box(0, 13.94, 0.56, 12, 0.16, 1, (40, 39, 68))
        wall(0, 10, 0.59, 12, 0.2, ink)
        x, y = P(-1, 10, 0)
        s = F / -Z / 170
        dot(x, y, 98 * s, '#161529', 9 * s)
        hero(x, y, s, t)
    if shot == 2:
        signal((t - 9) / 0.42, '#fffcca')
        signal((t - 9) / 5, '#67faff')
    if shot == 1:
        im = im.filter(ImageFilter.GaussianBlur(0.36))
    small = im.resize((384, 216))
    bright = small.point(lambda v: max(0, (v - 157) * 2))
    glow = bright.filter(ImageFilter.GaussianBlur(6)).resize(im.size)
    im = ImageChops.screen(im, glow)
    d = ImageDraw.Draw(im, 'RGBA')
    for i in range(420):
        x = (r.randrange(2100) - t * 98) % 2100
        y = (r.randrange(1150) + t * (645 + i % 8 * 50)) % 1150
        line([(x, y), (x - 4, y + 22)], (212, 229, 255, 25 + i % 40), 1 + i % 2)
    if shot == 1:
        a = min(5, t - 0.5)
        x = 1445
        y = 501
        dot(x, y, 157, (11, 17, 44, 185))
        d.arc((x - 145, y - 145, x + 145, y + 145), -90, -90 + 72 * a, gold, width=9)
        text(x, y - 16, '%.1f' % a, 110)
        text(x, y + 66, 'SECONDS', 29, gold)
    if shot == 2:
        if 8.55 < t < 14.6:
            text(960, 123, 'LIGHT   +   SOUND' if t < 10.65 else 'LIGHT    /    ALMOST INSTANT' if t < 12.95 else 'SOUND    /    5 SECONDS', 53, '#8afafa' if t > 12.95 else white)
    if shot == 3:
        text(1440, 413, '5 SECONDS', 63, gold)
        text(1440, 522, '≈ 1 MILE', 110)
        text(1440, 618, '1.6 km', 51)
    return im

def render(t):
    for i, k in enumerate([2.35, 7.4, 16.38]):
        if t < k - 0.29:
            return city(t, i)
        if t < k + 0.29:
            a = e((t - k + 0.29) / 0.58)
            return Image.blend(city(t, i), city(t, i + 1), a)
    return city(t, 3)
