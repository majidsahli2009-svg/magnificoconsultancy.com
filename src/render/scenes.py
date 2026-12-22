"""The scenes. Each function builds one and returns (camera, path) where path(t) gives camera position and target for t in 0..1."""
from lib import *
R = random.Random(7)
WARM, COOL = (1, .62, .28), (.62, .82, 1)

def tower_crane(b, x, y, h, jib, ang, m, dark, light):
    b.lattice((x, y, 0), (x, y, h), 2, m, .11, int(h / 2.6)); d = V((math.cos(ang), math.sin(ang), 0)); p = V((x, y, h))
    b.box(p + V((0, 0, .6)), (2.6, 2.6, 1.2), dark); b.box(p + d * 1.8 + V((0, 0, 2.2)) + V((-d.y, d.x, 0)) * 1.6, (1.7, 1.7, 2.1), dark, ang)
    b.lattice(p + V((0, 0, 1)), p + V((0, 0, 9)), 1.6, m, .1, 4, .4); b.lattice(p + V((0, 0, 1.8)), p + d * jib + V((0, 0, 1.8)), 1.3, m, .08, int(jib / 2))
    b.lattice(p + V((0, 0, 1.8)), p - d * jib * .3 + V((0, 0, 1.8)), 1.3, m, .09, 6); b.box(p - d * jib * .27 + V((0, 0, .2)), (3.4, 1.8, 2.6), dark, ang)
    for q in (.45, .85): b.beam(p + V((0, 0, 9)), p + d * jib * q + V((0, 0, 2.4)), .045, dark, 4)
    b.beam(p + V((0, 0, 9)), p - d * jib * .27 + V((0, 0, 2.4)), .045, dark, 4)
    t = p + d * jib * .62; b.box(t + V((0, 0, .9)), (1.4, 1.2, .5), dark, ang)
    for o in (-.3, .3): b.beam(t + d * o + V((0, 0, .8)), t + d * o - V((0, 0, h * .3)), .03, dark, 4)
    b.box(t - V((0, 0, h * .3 + .4)), (.7, .5, .9), dark)
    b.sphere(p + V((0, 0, 9.4)), .28, light, 8, 6); b.sphere(p + d * jib + V((0, 0, 2.6)), .22, light, 8, 6)

def platform(b, M, ox=0, oy=0, full=True, flame=None):
    st, yl, dk, wh, lt, eq = M; O = V((ox, oy, 0)); P = lambda x, y, z: O + V((x, y, z))
    top, bot = (13, 10), (19, 16); zs = [-14, -2, 8, 17]
    leg = lambda sx, sy, z: P(sx * (top[0] + (bot[0] - top[0]) * (17 - z) / 31), sy * (top[1] + (bot[1] - top[1]) * (17 - z) / 31), z)
    for sx in (-1, 1):
        for sy in (-1, 1): b.beam(leg(sx, sy, -14), leg(sx, sy, 18), .95, yl if False else st, 20); b.beam(leg(sx, sy, .2), leg(sx, sy, 3.4), 1.02, yl, 20)
    C = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i in range(4):
        p, q = C[i], C[(i + 1) % 4]
        for a, c in zip(zs, zs[1:]):
            b.beam(leg(*p, a), leg(*q, c), .42, st, 12); b.beam(leg(*q, a), leg(*p, c), .42, st, 12)
        for z in zs[1:3]: b.beam(leg(*p, z), leg(*q, z), .45, st, 12)
    W, D = (21, 15) if full else (15, 12); lv = [18, 25, 32] if full else [18, 24]
    for z in lv:
        b.box(P(0, 0, z), (2 * W, 2 * D, .35), dk)
        for x in range(-W, W + 1, 6 if full else 5): b.ibeam(P(x, -D, z - .75), P(x, D, z - .75), .5, 1.1, st)
        for y in (-D, -D / 2, 0, D / 2, D): b.ibeam(P(-W, y, z - .85), P(W, y, z - .85), .6, 1.3, st)
        b.rail([P(-W, -D, z + .2), P(W, -D, z + .2), P(W, D, z + .2), P(-W, D, z + .2), P(-W, -D, z + .2)], yl, 1.15, .06, 2)
        for x in range(-W + 1, W, 5):
            for y in (-D + .3, D - .3): b.box(P(x, y, z - 1.7), (1.5, .22, .16), lt)
    for z0, z1 in zip(lv, lv[1:]):
        xs = [-W + 1, -W / 3, W / 3, W - 1]
        for y in (-D + .6, D - .6):
            for x in xs: b.beam(P(x, y, z0), P(x, y, z1), .38, st, 12)
            for x0, x1 in zip(xs, xs[1:]): b.beam(P(x0, y, z0 + .3), P((x0 + x1) / 2, y, z1 - 1), .26, st, 10); b.beam(P(x1, y, z0 + .3), P((x0 + x1) / 2, y, z1 - 1), .26, st, 10)
        for x in (-W + .8, W - .8):
            for y0, y1 in ((-D, 0), (0, D)): b.beam(P(x, y0 * .95, z0 + .3), P(x, (y0 + y1) / 2, z1 - 1), .26, st, 10); b.beam(P(x, y1 * .95, z0 + .3), P(x, (y0 + y1) / 2, z1 - 1), .26, st, 10)
        for i in range(9 if full else 5):
            y = -D + 3 + (2 * D - 6) * (i % 3) / 2; x = -W + 5 + (2 * W - 10) * R.random()
            if i % 3 == 0: b.vessel(P(x - 3.5, y, z0 + 2.6), P(x + 3.5, y, z0 + 2.6), 1.45, wh); [b.box(P(x + k, y, z0 + .8), (.5, 2.2, 1.4), st) for k in (-2.5, 2.5)]
            elif i % 3 == 1: b.box(P(x, y, z0 + 1.7), (4.6, 3, 3), eq)
            else: b.vessel(P(x, y, z0 + 1.5), P(x, y, z0 + 4.6), 1.1, wh)
        for i in range(7):
            y = -D + 1.6 + i * .62; b.beam(P(-W + 1, y, z1 - 1.9), P(W - 1, y, z1 - 1.9), .16 + .05 * (i % 3), wh if i % 2 else eq, 10)
    z = lv[-1]
    if full:
        for i in range(5): b.box(P(-W + 6.5, -1, z + 2 + i * 3.3), (12, 17, 3.1), wh); b.box(P(-W + 6.5, -1, z + 2 + i * 3.3 + 1.62), (12.5, 17.5, .16), st)
        for i in range(5):
            for y in range(-8, 8, 2): b.box(P(-W + .42, y + .2, z + 2.2 + i * 3.3), (.12, 1.05, 1.05), lt if R.random() < .62 else eq); b.box(P(-W + 12.55, y + .2, z + 2.2 + i * 3.3), (.12, 1.05, 1.05), lt if R.random() < .62 else eq)
            for x in range(-5, 6, 2): b.box(P(-W + 6.5 + x, -9.56, z + 2.2 + i * 3.3), (1.05, .12, 1.05), lt if R.random() < .62 else eq)
        hz = z + 19.6; hc = P(-W - 1, -3, hz); pts = [hc + V((math.cos(t) * 11.5, math.sin(t) * 11.5, 0)) for t in [math.pi / 4 * i + math.pi / 8 for i in range(8)]]
        b.beam(hc - V((0, 0, .25)), hc + V((0, 0, .25)), 11.5, eq, 8)
        for i, p in enumerate(pts): b.beam(p - V((0, 0, .5)), P(-W + 5, -3, z + 14.5), .16, st, 6); b.beam(p, pts[(i + 1) % 8], .2, yl, 6); b.sphere(p + V((0, 0, .4)), .2, lt, 8, 6)
        # process modules
        for i in range(4):
            x = 0 + i * 5.2; b.vessel(P(x, 5, z + 2), P(x, 5, z + 9 + 3 * (i % 2)), 1.25, wh)
            for q in range(3): b.beam(P(x, 5, z + 3 + q * 3), P(x, 5, z + 3.12 + q * 3), 1.95, yl, 16)
        for x in range(-2, 20, 5): b.lattice(P(x, -8, z), P(x, -8, z + 10), 1, st, .09, 5)
        for q in (5, 10): b.ibeam(P(-2, -8, z + q), P(18, -8, z + q), .5, .7, st); b.box(P(8, -10, z + q + .4), (21, 5, .2), dk); b.rail([P(-2, -12.4, z + q + .5), P(18.5, -12.4, z + q + .5)], yl, 1.1, .05)
        for q in range(6): b.pipe([P(-2, -10.6 + q * .5, z + 6.2), P(12 + q, -10.6 + q * .5, z + 6.2), P(12 + q, -10.6 + q * .5, z + 1), P(12 + q, 4, z + 1)], .17, wh if q % 2 else eq)
        b.box(P(8, -9.8, z + 2.6), (13, 4, 4.4), eq); b.box(P(6, -9.8, z + 12), (8, 4, 3), wh)
        for x in range(-1, 19, 4): b.box(P(x, -12.3, z + 9.6), (1.4, .2, .16), lt); b.box(P(x, -12.3, z + 4.6), (1.4, .2, .16), lt)
        # crane
        c = P(W - 4, D - 2, z); b.beam(c, c + V((0, 0, 11)), 1.3, yl, 20); b.box(c + V((0, 0, 12.6)), (5, 4, 3.4), yl, .5); tip = c + V((20, 18, 27)); b.lattice(c + V((1.6, 1, 12.4)), tip, 1.8, yl, .13, 15, .7)
        b.lattice(c + V((-1, 0, 14)), c + V((-2.4, -1, 20)), 1.4, yl, .1, 3); b.beam(c + V((-2.4, -1, 20)), tip, .07, eq, 5); b.beam(tip, tip - V((0, 0, 19)), .06, eq, 5); b.box(tip - V((0, 0, 19.5)), (.9, .7, 1.2), yl)
        # flare boom
        f0, f1 = P(W, -D + 3, z + 1), P(W + 36, -D - 4, z + 34); b.lattice(f0, f1, 3.6, st, .17, 16, 1.4); b.beam(f0, f1 + V((1, 0, 2)), .32, wh, 10)
        if flame: [b.sphere(f1 + V((.5 + .1 * k * k, -.03 * k, 1.2 + 1.25 * k)), r, flame, 14, 10, 1.7) for k, r in enumerate((.45, .85, .95, .8, .55, .3))]
    # boat landing and risers
    for x in (-8, 0, 8): b.beam(P(x, -17.6, -4), P(x, -17.2, 5), .35, yl, 10); b.beam(P(x, -17.2, 4.4), P(x, -13.5, 6), .28, st, 8)
    for zz in (1, 3, 5): b.beam(P(-9, -17.3, zz), P(9, -17.3, zz), .26, yl, 8)
    for i in range(6): b.beam(P(-4 + i * 1.6, 6, -12), P(-4 + i * 1.6, 6, 18), .33, eq, 10)

def offshore(fog=1500):
    world(elev=1.4, rot=40, strength=.085, tint=(.42, .66, 1), sun=.25)
    st = mat('steel', (.21, .235, .265), .5, .55, fog=fog, wear=.7); yl = mat('yellow', (.72, .40, .045), .45, .1, fog=fog, wear=.6); dk = mat('deck', (.12, .15, .18), .7, .2, fog=fog)
    wh = mat('white', (.56, .59, .62), .42, .15, fog=fog, wear=.5); lt = mat('light', (1, .72, .4), emit=26, fog=fog); eq = mat('equip', (.075, .15, .235), .45, .3, fog=fog, wear=.6); fl = mat('flame', (1, .30, .05), emit=14)
    b = Build(); M = (st, yl, dk, wh, lt, eq); platform(b, M, flame=fl); platform(b, M, 88, 22, full=False)
    b.lattice((21, 6, 20), (73, 19, 20), 4.2, st, .24, 16); b.box((47, 12.5, 18.3), (52, 2.4, .2), dk, math.atan2(13, 52))
    for i in range(9): b.box((24 + i * 5.7, 7.2 + i * 1.42, 22), (1.2, .2, .15), lt)
    far = mat('far', (.05, .07, .1), .6, fog=fog); b.beam((-430, 900, -5), (-430, 900, 26), 9, far, 4); b.box((-430, 900, 38), (50, 34, 22), far); b.lattice((-415, 900, 45), (-380, 900, 95), 4, far, .5, 8); [b.sphere((-450 + 9 * i, 882, 33 + 6 * (i % 3)), .8, lt, 6, 4) for i in range(6)]
    b.done()
    sea = mat('sea', (.006, .022, .04), .11, 0, fog=fog, bump=[(.035, .5), (.16, .55), (.7, .5), (2.6, .3)])
    bpy.ops.mesh.primitive_plane_add(size=16000); bpy.context.object.data.materials.append(sea)
    lamp('POINT', (60, -20, 70), 60000, (1, .42, .14), 2.5); lamp('AREA', (-10, -48, 30), 16000, WARM, 20, (0, 0, 28)); lamp('AREA', (-120, -90, 90), 160000, (.4, .66, 1), 60, (0, 0, 25))
    for x in (-14, 0, 14): lamp('POINT', (x, 0, 23.2), 900, WARM, .5); lamp('POINT', (x, -3, 30.2), 900, WARM, .5)
    lamp('POINT', (88, 22, 22), 900, WARM, .5); lamp('POINT', (8, -14, 46), 1500, WARM, .5)
    cam = camera((-88, -118, 30), (14, 4, 27), 31); cam.data.shift_x = -.17; cam.data.shift_y = .02
    def path(t): a = math.radians(-131 + 13 * t); r = 150 - 12 * t; return (math.cos(a) * r + 10, math.sin(a) * r, 34 - 8 * t), (16, 4, 28)
    return cam, path

def fabrication(fog=170):
    world(flat=(.10, .2, .36), strength=.25)
    st = mat('primer', (.27, .305, .335), .42, .5, fog=fog, wear=1.4); red = mat('primer2', (.30, .085, .05), .5, .3, fog=fog, wear=1.1); fr = mat('frame', (.085, .13, .19), .5, .4, fog=fog); yl = mat('crane', (.74, .42, .04), .4, .1, fog=fog, wear=.7)
    fl = mat('floor', (.10, .115, .13), .24, 0, fog=fog, wear=.35, ); wl = mat('wall', (.075, .115, .17), .6, .2, fog=fog); lt = mat('tube', (.86, .94, 1), emit=16, fog=fog); sp = mat('arc', (.7, .86, 1), emit=900); dk = mat('dark', (.03, .04, .055), .5, .3, fog=fog); sk = mat('sky', (.42, .66, 1), emit=1.5, fog=fog)
    b = Build(); L, W, H = 150, 40, 23
    b.box((L / 2 - 20, 0, -.2), (L + 40, W + 8, .4), fl)
    for i in range(16):
        x = i * 9 - 9
        for sd in (-1, 1):
            b.ibeam((x, sd * W / 2, 0), (x, sd * W / 2, H), .7, 1.1, fr); b.ibeam((x, sd * W / 2, H), (x, 0, H + 4.5), .6, 1.1, fr); b.ibeam((x, sd * (W / 2 - 1.1), 0), (x, sd * (W / 2 - 1.1), 15.4), .5, .8, fr)
        for k in range(1, 8): y = -W / 2 + k * W / 8; b.beam((x, y, H - 1.2), (x, y, H + 4.5 * (1 - abs(y) / (W / 2)) - .4), .09, fr, 6)
        b.ibeam((x, -W / 2, H - 1.2), (x, W / 2, H - 1.2), .4, .5, fr)
    for sd in (-1, 1):
        b.ibeam((-20, sd * (W / 2 - 1.2), 16), (L, sd * (W / 2 - 1.2), 16), .7, 1.2, yl); b.box((L / 2 - 20, sd * (W / 2 + .5), 4), (L + 40, .3, 8), wl); b.box((L / 2 - 20, sd * (W / 2 + .5), 20.5), (L + 40, .3, 6), wl)
        for i in range(16): b.box((i * 9 - 4.5, sd * (W / 2 + .55), 12.6), (7.6, .1, 8), sk)
        for z in (2, 8, 17.5, 22): b.ibeam((-20, sd * W / 2 * .995, z), (L, sd * W / 2 * .995, z), .3, .35, fr)
        b.box((L / 2 - 20, sd * 10, H + 3), (L + 40, 19.8, .15), wl)
        for i in range(24): b.box((i * 6 - 6, sd * 9, H - 1.7), (2.6, .34, .16), lt)
    b.box((L + .5, 0, 13), (.5, W, 27), sk)
    # overhead crane with load
    for x in (46, 49): b.ibeam((x, -W / 2 + 1, 17.6), (x, W / 2 - 1, 17.6), .8, 1.9, yl)
    b.box((47.5, 4, 19), (3.6, 3, 1.6), dk); [b.beam((47.2 + q, 4, 18), (47.2 + q, 4, 12.4), .04, dk, 4) for q in (0, .5)]; b.box((47.5, 4, 12), (.9, .6, 1.2), yl); b.beam((47.5, 4, 11.5), (43.5, 4, 9.4), .035, dk, 4); b.beam((47.5, 4, 11.5), (51.5, 4, 9.4), .035, dk, 4); b.beam((41, 4, 9), (54, 4, 9), .5, red, 24)
    # jacket frame lying on supports
    z0, zt = 1.9, 11.6
    ys = lambda x: 4.4 + 2.6 * (1 - x / 72)
    legs = {(sy, z): [(x, sy * ys(x) - 4.5, z) for x in range(4, 77, 12)] for sy in (-1, 1) for z in (z0, zt)}
    for k, p in legs.items(): b.beam(p[0], p[-1], .72, st, 28); [b.beam(V(q) - V((.9, 0, 0)), V(q) + V((.9, 0, 0)), .82, st, 28) for q in p[1:-1]]
    faces = [((-1, z0), (1, z0)), ((-1, zt), (1, zt)), ((-1, z0), (-1, zt)), ((1, z0), (1, zt))]
    for a, c in faces:
        A, C = legs[a], legs[c]
        for i in range(len(A)):
            b.beam(A[i], C[i], .4, st, 20)
            if i < len(A) - 1: b.beam(A[i], C[i + 1], .36, st, 20); b.beam(C[i], A[i + 1], .36, st, 20)
    for i in range(7):
        for sy in (-1, 1): x = 4 + i * 12; b.box((x, sy * ys(x) - 4.5, .6), (2.2, 3, 1.2), dk); b.box((x, sy * ys(x) - 4.5, 1.25), (1.2, 1.9, .24), yl)
    # tubulars and plate on the right
    for i in range(5):
        for j in range(4 - i // 2): b.beam((14 + (i % 2), 9.4 + j * 1.5 + (i % 2) * .7, .8 + i * 1.22), (31 + (i % 2), 9.4 + j * 1.5 + (i % 2) * .7, .8 + i * 1.22), .62, red if (i + j) % 3 else st, 24)
    for i in range(6): b.ibeam((38, 10.5 + i * 1.1, .6), (58, 10.5 + i * 1.1, .6), .8, 1.0, st)
    b.lattice((66, 12, 0), (66, 12, 12), 5, red, .25, 4); b.lattice((78, 12, 0), (78, 12, 12), 5, red, .25, 4)
    # scaffold and weld points
    for x in (27, 30): [b.beam((x, y, 0), (x, y, 14), .05, yl, 6) for y in (-13.2, -11.8)]
    for z in (4, 8, 12): b.box((28.5, -12.5, z), (3.4, 1.6, .1), yl); b.rail([(27, -13.2, z), (30, -13.2, z)], yl, 1, .03)
    welds = [(28, -1.6, 11.2), (16.4, -10.6, 3.0), (52, -9.6, 11.6)]
    for w in welds: b.sphere(w, .1, sp, 8, 6)
    # painted walkway lines
    for y in (6.6, 8): b.box((60, y, .012), (160, .14, .01), yl)
    b.done()
    for i, w in enumerate(welds): lamp('POINT', V(w) + V((0, .2, .3)), 1500 if i else 2600, (.6, .8, 1), .15)
    lamp('AREA', (110, 0, 14), 42000, (.52, .76, 1), 26, (30, 0, 5)); lamp('AREA', (4, 14, 20), 3800, WARM, 7, (20, -3, 4)); lamp('AREA', (40, -14, 21), 4200, (.75, .88, 1), 12, (35, -4, 2))
    cam = camera((-13, 6.2, 4.6), (34, -3.4, 7.4), 25)
    def path(t): return (-15 + 9 * t, 6.4 - 1.6 * t, 3.2 + 2.6 * t), (34, -3.4, 7.6)
    return cam, path

def bridge(fog=900):
    world(elev=1.8, rot=52, strength=.10, tint=(.5, .72, 1), sun=.3)
    cn = mat('concrete', (.40, .425, .45), .72, 0, fog=fog, wear=.16); ste = mat('deckst', (.13, .18, .24), .5, .4, fog=fog); cb = mat('cable', (.70, .76, .82), .35, .2, fog=fog); lt = mat('light', (1, .74, .42), emit=26, fog=fog); rd = mat('red', (1, .1, .05), emit=26, fog=fog); yl = mat('yellow', (.75, .42, .04), .45, .1, fog=fog); dk = mat('dark', (.04, .05, .07), .6, fog=fog); wt = mat('white', (.6, .63, .66), .5, fog=fog)
    b = Build(); zd = 34
    def pylon(x, H=138):
        for s in (-1, 1): b.bar((x, s * 19, -8), (x, s * 15.5, zd), 5.4, 6.2, cn); b.bar((x, s * 15.5, zd), (x, s * 3.2, H * .66), 4.6, 5.4, cn); b.bar((x, s * 2.4, H * .64), (x, s * 1.6, H), 3.6, 4.6, cn)
        b.box((x, 0, zd - 5), (5.4, 33, 4), cn); b.box((x, 0, 1.4), (22, 52, 5), cn)
        for z in (H + .5,): b.sphere((x, 0, z + 1), .5, rd, 8, 6)
        for z in range(int(zd) + 12, int(H), 16):
            for s in (-1, 1): b.sphere((x - 2.9, s * (15.5 - 12.3 * min(1, (z - zd) / (H * .66 - zd))), z), .28, lt, 6, 5)
    def side(x0, sg, n, step=11.5):
        for i in range(n):
            x = x0 + sg * (4 + i * step); x1 = x + sg * step
            b.box(((x + x1) / 2, 0, zd), (step - .12, 27, .7), wt); b.box(((x + x1) / 2, 0, zd - 1.6), (step - .12, 12, 2.6), ste)
            for s in (-1, 1):
                b.box(((x + x1) / 2, s * 12.9, zd - 1), (step - .12, 1.4, 2.4), ste)
                za = 138 * .985 - (n - i) * 0 - 2.5 * (15 - i); b.beam((x1 - sg * 1.5, s * 12.9, zd + .4), (x0, s * 1.7, za), .17, cb, 6)
                b.beam((x1, s * 13.3, zd + .3), (x1, s * 13.3, zd + 7), .09, dk, 5); b.box((x1, s * 12.4, zd + 7), (.5, 1.6, .16), lt)
            b.rail([(x, -13.4, zd + .35), (x1, -13.4, zd + .35)], dk, 1.2, .05, 3); b.rail([(x, 13.4, zd + .35), (x1, 13.4, zd + .35)], dk, 1.2, .05, 3)
        xe = x0 + sg * (4 + n * step)
        for s in (-1, 1): b.lattice((xe - sg * 14, s * 8, zd + 3), (xe + sg * 8, s * 8, zd + 3), 2.6, yl, .17, 7); b.beam((xe + sg * 6.5, s * 8, zd + 2), (xe + sg * 6.5, s * 8, zd - 12), .06, dk, 4); b.beam((xe - sg * 9, s * 8, zd + 4), (xe - sg * 2, s * 8, zd + 11), .22, yl, 6); b.beam((xe - sg * 2, s * 8, zd + 11), (xe + sg * 7, s * 8, zd + 4), .16, yl, 6)
        b.box((xe + sg * 6.5, 0, zd - 13.6), (11, 26, 2.6), ste); [b.sphere((xe + sg * 7.6, s * 8, zd + 5), .35, rd, 8, 6) for s in (-1, 1)]
    pylon(0); pylon(420); side(0, 1, 14); side(0, -1, 15); side(420, -1, 13); side(420, 1, 15)
    for x in range(-260, -170, 40): b.box((x, 0, 14), (5, 14, 36), cn); b.box((x, 0, zd - .8), (41, 26, 2.8), cn)
    for x in range(600, 760, 40): b.box((x, 0, 14), (5, 14, 36), cn); b.box((x, 0, zd - .8), (41, 26, 2.8), cn)
    # crane barge
    b.box((196, -24, 1.4), (52, 20, 4), dk); b.box((178, -24, 6), (8, 9, 6), wt); b.lattice((206, -24, 5), (224, -8, 62), 2.6, yl, .2, 18, 1); b.beam((224, -8, 62), (224, -8, 26), .08, dk, 4); b.box((206, -24, 6), (9, 7, 5), yl); [b.sphere((172 + 8 * i, -33.5, 4.4), .35, lt, 6, 5) for i in range(7)]
    rr = random.Random(3); w = mat('city', (.03, .045, .07), .3, .2, fog=fog, windows=((2.4, 3.6), .2, 2.2))
    for i in range(130): h = 25 + rr.random() ** 2.4 * 230; b.box((rr.uniform(-900, 1500), rr.uniform(760, 1200), h / 2), (rr.uniform(22, 44), rr.uniform(22, 44), h), w)
    b.done(); sea = mat('sea', (.007, .024, .042), .13, 0, fog=fog, bump=[(.04, .4), (.2, .45), (.9, .4), (3, .2)])
    bpy.ops.mesh.primitive_plane_add(size=16000); bpy.context.object.data.materials.append(sea)
    lamp('AREA', (-60, -120, 60), 220000, (.6, .8, 1), 60, (0, 0, 80)); lamp('AREA', (420, -110, 40), 180000, (.6, .8, 1), 50, (420, 0, 80)); lamp('AREA', (30, -40, 10), 50000, WARM, 20, (0, 0, 60)); lamp('AREA', (196, -60, 20), 20000, WARM, 14, (200, 0, 26))
    cam = camera((-120, -168, 24), (104, 0, 60), 25)
    def path(t): return (-132 + 26 * t, -176 + 14 * t, 18 + 15 * t), (104, 0, 60)
    return cam, path

def highrise(fog=620):
    world(elev=1.6, rot=-20, strength=.11, tint=(.46, .68, 1), sun=.25)
    cn = mat('concrete', (.33, .355, .385), .75, 0, fog=fog, wear=.3); co = mat('core', (.25, .28, .31), .8, 0, fog=fog, wear=.25); yl = mat('crane', (.76, .43, .05), .42, .1, fog=fog); dk = mat('dark', (.035, .045, .06), .5, .3, fog=fog); lt = mat('site', (1, .78, .5), emit=16, fog=fog); rd = mat('red', (1, .1, .05), emit=26, fog=fog)
    gl = mat('glass', (.03, .055, .09), .08, .6, fog=fog, windows=((1.5, 3.8), .2, 1.2)); net = mat('formwork', (.025, .075, .14), .5, fog=fog); mu = mat('mullion', (.3, .35, .4), .35, .7, fog=fog)
    b = Build()
    def frame(x, y, sx, sy, floors, clad, fh=3.8, seed=1):
        rr = random.Random(seed)
        for f in range(floors + 1):
            z = f * fh; b.box((x, y, z), (sx, sy, .34), cn)
            if f == floors: break
            for i in range(int(sx // 7.2) + 1):
                for j in range(int(sy // 7.2) + 1):
                    px, py = x - sx / 2 + .8 + i * (sx - 1.6) / (sx // 7.2), y - sy / 2 + .8 + j * (sy - 1.6) / (sy // 7.2); b.box((px, py, z + fh / 2), (.75, .75, fh), cn)
            if f < clad:
                b.box((x, y, z + fh / 2), (sx + .5, sy + .5, fh - .02), gl)
                for i in range(int(sx / 1.5) + 1): b.box((x - sx / 2 + i * 1.5, y - sy / 2 - .32, z + fh / 2), (.09, .16, fh), mu)
                for i in range(int(sy / 1.5) + 1): b.box((x - sx / 2 - .32, y - sy / 2 + i * 1.5, z + fh / 2), (.16, .09, fh), mu)
            else:
                b.rail([(x - sx / 2, y - sy / 2, z + .17), (x + sx / 2, y - sy / 2, z + .17)], yl, 1.1, .03, 3); b.rail([(x - sx / 2, y + sy / 2, z + .17), (x - sx / 2, y - sy / 2, z + .17)], yl, 1.1, .03, 3)
                for k in range(3):
                    if rr.random() < .8: b.box((x + rr.uniform(-sx * .42, sx * .42), y + rr.uniform(-sy * .42, sy * .42), z + fh - .45), (1.5, .16, .1), lt)
                if rr.random() < .5: b.box((x + rr.uniform(-sx * .3, sx * .3), y - sy * .3, z + .9), (2.2, 1.6, 1.4), dk)
        H = floors * fh; b.box((x, y, H / 2 + 5), (sx * .36, sy * .42, H + 10), co)
        for a, c in (((-1, -1), (1, -1)), ((-1, -1), (-1, 1))): b.box((x + (a[0] + c[0]) / 2 * (sx / 2 + .5), y + (a[1] + c[1]) / 2 * (sy / 2 + .5), H - 1), ((sx + 2) if a[1] == c[1] else .25, .25 if a[1] == c[1] else (sy + 2), 7.4), net)
        for k in range(14): b.beam((x - sx * .3 + rr.random() * sx * .6, y - sy * .4 + rr.random() * sy * .8, H), (x - sx * .3 + rr.random() * sx * .6, y - sy * .4 + rr.random() * sy * .8, H + 2.4), .05, dk, 4)
    frame(0, 0, 38, 32, 46, 23); frame(66, 34, 32, 32, 34, 6, seed=4); frame(-62, 52, 34, 28, 27, 19, seed=8)
    tower_crane(b, 23, -4, 206, 52, 2.55, yl, dk, rd); tower_crane(b, 46, 28, 158, 48, -.5, yl, dk, rd); tower_crane(b, -82, 46, 128, 44, .4, yl, dk, rd)
    rr = random.Random(11); ct = mat('city', (.025, .04, .065), .3, .25, fog=fog, windows=((1.9, 3.7), .13, 1.5))
    for i in range(300):
        x, y = rr.uniform(-900, 900), rr.uniform(150, 1500); h = 20 + rr.random() ** 3 * 270
        b.box((x, y, h / 2), (rr.uniform(20, 42), rr.uniform(20, 42), h), ct)
    gd = mat('ground', (.03, .035, .045), .45, 0, fog=fog, wear=.05); b.box((0, 600, -.6), (24000, 24000, .4), gd)
    rl = mat('road', (1, .6, .26), emit=5, fog=fog); [b.box((-300 + 150 * i, 700, .2), (2.2, 1600, .1), rl) for i in range(6)]
    b.done()
    lamp('AREA', (-90, -110, 150), 240000, (.5, .74, 1), 60, (0, 0, 120)); lamp('AREA', (10, -26, 186), 9000, WARM, 9, (0, 0, 170)); lamp('AREA', (120, -60, 60), 90000, WARM, 40, (40, 20, 90))
    cam = camera((-86, -128, 132), (14, 22, 142), 24)
    def path(t): return (-98 + 30 * t, -130 + 4 * t, 112 + 30 * t), (14, 22, 136 + 8 * t)
    return cam, path

def plant(fog=420):
    world(elev=.6, rot=70, strength=.07, tint=(.46, .68, 1), sun=.2)
    al = mat('clad', (.56, .60, .64), .3, .75, fog=fog, wear=.7); st = mat('steel', (.20, .24, .28), .5, .5, fog=fog); yl = mat('rail', (.74, .42, .05), .45, .1, fog=fog); wh = mat('white', (.66, .69, .72), .4, .05, fog=fog, wear=.2); bl = mat('blue', (.05, .16, .32), .42, .3, fog=fog, wear=.4); lt = mat('lamp', (1, .76, .44), emit=60, fog=fog); lc = mat('lampc', (.8, .92, 1), emit=60, fog=fog); gd = mat('ground', (.055, .062, .07), .36, 0, fog=fog, wear=.12); rd = mat('red', (1, .1, .05), emit=26, fog=fog)
    b = Build(); b.box((60, 40, -.3), (900, 900, .6), gd); rr = random.Random(5)
    def column(x, y, r, h):
        b.beam((x, y, 0), (x, y, 3), r * 1.12, st, 28); b.beam((x, y, 3), (x, y, h), r, al, 32); b.sphere((x, y, h), r * .998, al)
        n = int(h / 7)
        for i in range(1, n + 1):
            z = 3 + i * (h - 5) / n; b.beam((x, y, z), (x, y, z + .2), r + 1.5, st, 20)
            pts = [(x + (r + 1.4) * math.cos(t), y + (r + 1.4) * math.sin(t), z + .2) for t in [math.pi * 2 * k / 12 for k in range(13)]]; b.rail(pts, yl, 1.1, .035, 1.6)
            a = rr.random() * 6; b.sphere((x + (r + 1.3) * math.cos(a), y + (r + 1.3) * math.sin(a), z + 2.4), .15, lt, 8, 6); b.sphere((x + (r + 1.3) * math.cos(a + 3), y + (r + 1.3) * math.sin(a + 3), z + 2.4), .15, lt, 8, 6)
        b.bar((x + r + .5, y - .6, 3), (x + r + .5, y - .6, h), .5, .08, yl); b.pipe([(x - r - .6, y - .4, h + r * .4), (x - r - .6, y - .4, 7), (x - r - .6, y - 9, 7)], .42, al); b.pipe([(x, y, h + r), (x, y, h + r + 1.6), (x - r - .6, y, h + r + 1.6), (x - r - .6, y - .4, h + r * .4)], .36, al)
    for x, y, r, h in ((0, 22, 2.6, 58), (13, 24, 1.9, 44), (24, 21, 3.2, 38), (36, 25, 1.7, 52), (47, 22, 2.3, 34), (-15, 30, 2.1, 36), (62, 34, 2.8, 47)): column(x, y, r, h)
    # pipe rack
    for i in range(18):
        x = -44 + i * 8
        for y in (4, 12): b.ibeam((x, y, 0), (x, y, 14.5), .5, .55, st)
        for z in (7, 10.5, 14): b.ibeam((x, 3, z), (x, 13, z), .4, .55, st)
        if i < 17: b.beam((x, 4, 7), (x + 8, 4, 10.5), .11, st, 6); b.beam((x, 4, 10.5), (x + 8, 4, 14), .11, st, 6)
        b.sphere((x, 3, 6.3), .2, lt if i % 3 else lc, 8, 6)
    for z in (7.5, 11, 14.6):
        y = 3.7
        while y < 12.4: r = rr.choice((.16, .24, .34, .5)); y += r; b.beam((-60, y, z + r), (120, y, z + r), r, rr.choice((al, al, wh, bl, st)), 16); y += r + .16
    for i in range(7): x = -34 + i * 15; b.pipe([(x, 5 + i % 3, 11.6), (x, 5 + i % 3, 17), (x, 20, 17), (x, 20, 5)], .3, al)
    # spheres and tanks
    for x in (-58, -84): b.sphere((x, 38, 15), 11, wh, 48, 24); [b.beam((x + 10.4 * math.cos(t), 38 + 10.4 * math.sin(t), 0), (x + 10.4 * math.cos(t), 38 + 10.4 * math.sin(t), 14.5), .42, wh, 12) for t in [math.pi / 5 * k for k in range(10)]]; b.beam((x, 38, 26), (x, 38, 26.3), 2.6, st, 16)
    for x, y in ((92, 60), (124, 60), (92, 92)): b.beam((x, y, 0), (x, y, 17), 13, wh, 56); b.beam((x, y, 17), (x, y, 19.6), 13, wh, 56, .5); b.rail([(x + 13 * math.cos(t), y + 13 * math.sin(t), 17) for t in [math.pi * 2 * k / 24 for k in range(25)]], yl, 1.1, .05)
    # horizontal vessels in front, pumps
    for i in range(3): x = -20 + i * 26; b.vessel((x - 7, -6, 4.2), (x + 7, -6, 4.2), 2.2, wh if i != 1 else al); [b.box((x + k, -6, 1.2), (.9, 3.6, 2.6), st) for k in (-5, 5)]; b.pipe([(x, -6, 6.2), (x, -6, 8.5), (x, 4, 8.5)], .3, al); b.rail([(x - 8, -9, 0), (x + 8, -9, 0)], yl, 1.1, .04)
    for i in range(8): x = -34 + i * 9; b.box((x, -1, .5), (3.4, 1.4, 1), st); b.beam((x - 1.2, -1, 1.5), (x + .6, -1, 1.5), .55, bl, 18); b.beam((x + .8, -1, 1.4), (x + 1.4, -1, 1.4), .75, st, 18)
    b.lattice((78, 80, 0), (78, 80, 96), 5, st, .2, 24, 2); b.beam((78, 80, 0), (78, 80, 100), .8, al, 14); [b.sphere((78, 77, z), .4, rd, 8, 6) for z in (50, 98)]
    for x, h in ((-32, 62), (-24, 62)): b.beam((x, 62, 0), (x, 62, h), 2.4, wh, 28, 1.7); b.sphere((x, 60, h), .4, rd, 8, 6)
    b.done()
    for x in range(-40, 90, 26): lamp('POINT', (x, 1.6, 6), 1500, WARM, .3); lamp('POINT', (x + 12, 14, 24), 2600, WARM if x % 4 else COOL, .4)
    lamp('AREA', (-90, -70, 70), 90000, (.45, .7, 1), 50, (10, 15, 20)); lamp('AREA', (120, 10, 40), 30000, WARM, 24, (40, 22, 22)); lamp('AREA', (-70, 8, 26), 12000, COOL, 12, (-62, 38, 14))
    cam = camera((-56, -40, 7), (18, 16, 18), 27)
    def path(t): return (-60 + 12 * t, -42 + 4 * t, 5 + 6 * t), (18, 16, 18.5)
    return cam, path

def mep(fog=60):
    world(flat=(.05, .1, .18), strength=.2)
    ga = mat('duct', (.62, .66, .70), .28, .9, fog=fog, wear=1.6); wh = mat('insul', (.72, .75, .78), .5, .1, fog=fog, wear=1); bl = mat('chw', (.03, .17, .42), .36, .15, fog=fog); rd = mat('fire', (.52, .035, .025), .36, .1, fog=fog); gn = mat('cw', (.05, .28, .2), .4, .1, fog=fog); st = mat('hang', (.3, .33, .36), .4, .8, fog=fog); cn = mat('conc', (.27, .29, .31), .8, 0, fog=fog, wear=.9); fl = mat('floor', (.13, .16, .19), .12, 0, fog=fog, wear=.5); lt = mat('lin', (.88, .95, 1), emit=22, fog=fog); dk = mat('panel', (.09, .12, .16), .4, .3, fog=fog); led = mat('led', (.2, .9, .8), emit=30, fog=fog); br = mat('brass', (.6, .42, .16), .3, .9, fog=fog)
    b = Build(); L = 60; b.box((L / 2 - 4, 0, -.1), (L + 8, 9, .2), fl); b.box((L / 2 - 4, 0, 5.3), (L + 8, 9, .4), cn)
    for s in (-1, 1): b.box((L / 2 - 4, s * 4.4, 2.6), (L + 8, .3, 5.4), cn)
    b.box((L, 0, 2.6), (.3, 9, 5.6), cn); b.box((L - .3, 0, 1.3), (.1, 2.2, 2.6), lt)
    for i in range(21):
        x = -2 + i * 3; b.box((x, 0, 4.95), (.4, 8.6, .5), cn)
        for z, y0, y1 in ((3.55, -3.9, 3.9),): b.box((x + .9, 0, z), (.06, y1 - y0, .06), st); [b.beam((x + .9, y, z), (x + .9, y, 5.1), .018, st, 5) for y in (-3.8, -1.4, 1.4, 3.8)]
        if i % 2 == 0: b.box((x + 1.5, 0, 3.36), (1.9, .16, .06), lt)
    b.box((L / 2 - 4, -2.7, 4.12), (L, 1.7, .95), ga); [b.box((x, -2.7, 4.12), (.05, 1.84, 1.09), st) for x in [i * 1.5 - 3 for i in range(42)]]
    for i, (y, r, m) in enumerate(((-1.35, .27, wh), (-.6, .27, wh), (.1, .19, bl), (.6, .19, bl), (1.05, .12, rd), (1.4, .09, gn), (1.7, .09, gn))): b.beam((-4, y, 3.6 + r), (L, y, 3.6 + r), r, m, 24); [b.beam((x - .05, y, 3.6 + r), (x + .05, y, 3.6 + r), r * 1.25, st, 24) for x in range(2 + i, L, 9)]
    for k in range(3): z = 3.6 + k * .32; b.box((L / 2 - 4, 2.9, z), (L, 1.1, .03), ga); [b.box((L / 2 - 4, 2.9 + q, z + .05), (L, .03, .12), ga) for q in (-.55, .55)]; [b.beam((-4, 2.45 + q * .085, z + .06), (L, 2.45 + q * .085, z + .06), .034, dk if q % 3 else bl, 6) for q in range(11)]
    # pumps and headers on the left, panels on the right
    for i in range(7):
        x = 4 + i * 5.4; b.box((x, -3, .18), (2.5, 1.2, .36), cn); b.beam((x - .8, -3, .85), (x + .25, -3, .85), .33, bl, 28); [b.beam((x - .8 + q * .12, -3, .85), (x - .76 + q * .12, -3, .85), .36, bl, 28) for q in range(8)]; b.beam((x + .32, -3, .8), (x + .72, -3, .8), .46, bl, 28)
        b.pipe([(x + .5, -3, 1.2), (x + .5, -3, 3.75), (x + .5, -1.35, 3.75)], .16, wh); b.pipe([(x + .74, -3, .8), (x + 1.3, -3, .8), (x + 1.3, -3, 3.75), (x + 1.3, -.6, 3.75)], .16, wh); [b.beam((x + .5, -3, z), (x + .5, -3, z + .08), .27, st, 20) for z in (1.45, 1.6, 2.2)]; b.beam((x + .5, -2.7, 1.9), (x + .5, -2.45, 1.9), .03, st, 6); b.beam((x + .5, -2.45, 1.9), (x + .5, -2.42, 1.9), .2, rd, 20); b.beam((x + 1.3, -2.84, 1.7), (x + 1.3, -2.7, 1.7), .09, br, 16)
        b.box((x + 1, 3.8, 1.25), (2.1, .75, 2.3), dk); [b.box((x + 1 + q, 3.41, 1.25), (.02, .02, 2.2), st) for q in (-.35, .35)]; [b.box((x + .3 + q * .35, 3.41, 2.05), (.07, .02, .07), led) for q in range(5)]; b.box((x + 1, 3.41, 1.75), (.6, .02, .3), bl)
    b.box((L / 2, 2.6, .012), (L, .08, .01), br); b.box((L / 2, -1.9, .012), (L, .08, .01), br); b.done()
    for x in range(1, 56, 6): lamp('AREA', (x, 0, 3.3), 95, (.85, .93, 1), 1.4, (x, 0, 0))
    lamp('AREA', (-2.5, 2.5, 3), 160, WARM, 2, (6, -3, 1.5)); lamp('AREA', (L - 3, 0, 2.4), 700, (.5, .78, 1), 3, (0, 0, 2))
    cam = camera((-2.4, .7, 1.75), (20, -.5, 2.35), 21)
    def path(t): return (-3.4 + 3 * t, .7, 1.6 + .2 * t), (20, -.5, 2.35)
    return cam, path

def fitout(fog=0):
    world(elev=3, rot=65, strength=.14, tint=(.55, .76, 1), sun=.5)
    wd = mat('oak', (.33, .19, .095), .42, wear=2.2); wt = mat('plaster', (.70, .71, .72), .7); dk = mat('black', (.02, .024, .03), .4, .4); st = mat('grid', (.62, .65, .68), .35, .8); fl = mat('stone', (.34, .35, .36), .16, wear=.7); gl = mat('glass', (.95, .98, 1), 0, alpha=1.03); wl = mat('warm', (1, .72, .42), emit=11); cn = mat('slab', (.30, .315, .33), .8, wear=.8); bl = mat('blue', (.03, .11, .25), .8); ga = mat('duct', (.62, .66, .70), .3, .9, wear=1.5); br = mat('bronze', (.42, .27, .14), .3, .9); cb = mat('card', (.42, .30, .19), .8)
    b = Build(); L, W, H = 26, 15, 4.3
    b.box((L / 2, 0, -.1), (L + 6, W, .2), fl); b.box((L / 2, 0, H + .9), (L + 6, W, .3), cn); b.box((L + .1, 0, H / 2), (.2, W, H + 2), wt)
    for i in range(27): b.box((i - .5, 0, .003), (.012, W, .004), dk)
    # glazing on the left
    for i in range(14): b.box((i * 2.1, W / 2, H / 2 + .3), (.09, .22, H + 1), dk)
    b.box((L / 2, W / 2, .1), (L + 4, .3, .2), dk); b.box((L / 2, W / 2, H + .3), (L + 4, .3, .16), dk)
    # joinery wall on the right
    b.box((L / 2, -W / 2 + .1, H / 2 + .5), (L + 6, .2, H + 1.2), bl)
    for i in range(130): b.box((4 + i * .17, -W / 2 + .32, H / 2), (.07, .2, H), wd)
    b.box((15, -W / 2 + .45, 2.55), (9, .5, 1.8), wd); b.box((15, -W / 2 + .72, 2.55), (8.7, .03, 1.5), dk); b.box((15, -W / 2 + .52, 1.58), (9, .4, .04), wl); b.box((15, -W / 2 + .95, .5), (9.4, 1.0, .95), dk); b.box((15, -W / 2 + .95, 1.0), (9.6, 1.15, .06), wt)
    # ceiling: finished rafts at the back, open grid and services in front
    for i in range(3): x = 13 + i * 4.6; b.box((x, 0, H - .28), (4.1, 11, .14), wt); b.box((x, 0, H - .38), (3.7, 10.5, .03), wl if i < 0 else wt); [b.box((x + q, 0, H - .37), (.07, 10.2, .03), wl) for q in (-1.5, 1.5)]
    for i in range(15): b.box((-1.5 + i * .8, 0, H - .3), (.03, 12, .05), st)
    for j in range(16): b.box((4, -6 + j * .8, H - .3), (12, .03, .05), st)
    for i in range(5): [b.beam((-1 + i * 2.4, y, H - .3), (-1 + i * 2.4, y, H + .75), .01, st, 4) for y in (-5, -2.5, 0, 2.5, 5)]
    b.box((6, 2.2, H + .3), (17, .9, .5), ga); [b.box((x, 2.2, H + .3), (.04, 1.0, .6), st) for x in range(-2, 15, 2)]; b.beam((-3, -1, H + .4), (14, -1, H + .4), .13, ga, 18); b.beam((-3, -1.6, H + .45), (14, -1.6, H + .45), .05, mat('spr', (.5, .03, .02), .4), 12)
    for k in range(5): b.box((-.6 + k * 2.4 + .4, (-1) ** k * 2.8, H - .27), (.76, .76, .03), wt)
    # reception desk, pendants, pallet of tiles, mobile scaffold
    b.box((16, 1.2, .55), (5, 1.1, 1.1), wd); b.box((16, 1.2, 1.13), (5.3, 1.35, .07), wt); [b.box((13.6 + q * .2, .62, .55), (.05, .06, 1.02), br) for q in range(25)]; b.box((16, .66, .05), (4.9, .03, .05), wl)
    for q in range(4): b.beam((14 + q * 1.3, 1.2, H - .3), (14 + q * 1.3, 1.2, 2.75), .008, dk, 4); b.beam((14 + q * 1.3, 1.2, 2.35), (14 + q * 1.3, 1.2, 2.75), .1, br, 20); b.beam((14 + q * 1.3, 1.2, 2.33), (14 + q * 1.3, 1.2, 2.35), .085, wl, 20)
    b.box((4.6, -3.6, .08), (1.3, 1.1, .14), cb); [b.box((4.6, -3.6, .2 + k * .06), (1.2, .95, .05), wt if k % 2 else cb) for k in range(9)]
    for x in (7.4, 9.2): [b.beam((x, y, .15), (x, y, 2.9), .025, st, 8) for y in (3.4, 4.5)]
    for z in (.5, 1.4, 2.3): b.beam((7.4, 3.4, z), (9.2, 3.4, z), .02, st, 6); b.beam((7.4, 4.5, z), (9.2, 4.5, z), .02, st, 6); [b.beam((x, 3.4, z), (x, 4.5, z), .02, st, 6) for x in (7.4, 9.2)]
    b.beam((7.4, 3.4, .5), (9.2, 3.4, 1.4), .018, st, 6); b.box((8.3, 3.95, 1.9), (1.85, .95, .05), wd); [b.sphere((x, y, .08), .08, dk, 12, 8) for x in (7.4, 9.2) for y in (3.4, 4.5)]
    b.done()
    rr = random.Random(2); c = Build(); ct = mat('city', (.12, .17, .24), .35, .2, fog=420, fogcol=(.16, .27, .42), windows=((3, 3.7), .3, 1.6))
    for i in range(170): h = 40 + rr.random() ** 2.2 * 220; c.box((rr.uniform(-500, 700), rr.uniform(110, 800), h / 2 - 120), (rr.uniform(20, 40), rr.uniform(20, 40), h), ct)
    c.box((100, 500, -121), (3000, 1600, 1), ct); c.done()
    lamp('AREA', (11, W / 2 + 2, 3), 1500, (.55, .78, 1), 14, (11, -3, 1)); lamp('AREA', (17, 0, H - .6), 200, WARM, 6, (17, 0, 0)); lamp('AREA', (3, -3, H - .5), 90, (.9, .95, 1), 2, (5, 0, 0)); lamp('AREA', (15, -W / 2 + 2.4, 3.6), 80, WARM, 5, (15, -W / 2, 1.8))
    cam = camera((-1.8, -2.6, 1.65), (15, 1.1, 1.95), 23)
    def path(t): return (-2.6 + 1.8 * t, -2.8 + .5 * t, 1.6), (15, 1.1, 1.95)
    return cam, path

def digital(fog=0):
    """Half built, half data: a frame that turns from concrete into its model, standing on its own programme."""
    world(flat=(.012, .03, .06), strength=.35)
    cn = mat('concrete', (.34, .37, .40), .7, wear=.6); gl = mat('gl', (.03, .06, .1), .08, .6, windows=((1.2, 3), .35, 1.6)); ln = mat('line', (.05, .38, 1), emit=1.5); lc = mat('cyan', (.12, .72, .95), emit=2.4); fl = mat('floor', (.012, .024, .042), .13, .1, wear=.3); gr = mat('gridl', (.04, .2, .42), emit=.55); bb = mat('barb', (.02, .23, .78), .3, .1); bc = mat('barc', (.10, .62, .74), .3, .1); bw = mat('barw', (.55, .62, .70), .4); dk = mat('dk', (.05, .07, .1), .5); rd = mat('crit', (1, .36, .1), emit=2.2)
    b = Build(); b.box((0, 0, -.3), (400, 400, .4), fl); fh = 3
    for i in range(-24, 25): b.box((i * 4, 0, -.09), (.035, 200, .01), gr); b.box((0, i * 4, -.09), (200, .035, .01), gr)
    F, nx, ny = 15, 6, 4; X = lambda i: -15 + i * 5; Y = lambda j: -8 + j * 5
    for f in range(F + 1):
        z = f * fh; split = 0 + (f - 6) * .5
        b.box(((-15.6 + split) / 2, 0, z), (split + 15.6, 17.2, .3), cn)
        for y in (-8.6, 8.6): b.beam((split, y, z), (15.6, y, z), .05, ln, 5)
        b.beam((15.6, -8.6, z), (15.6, 8.6, z), .05, ln, 5)
        for j in range(ny): b.beam((split, Y(j), z), (15.6, Y(j), z), .022, ln, 4)
        for i in range(nx + 1):
            if X(i) > split: b.beam((X(i), -8.6, z), (X(i), 8.6, z), .022, ln, 4)
        b.beam((split, -8.6, z), (split, 8.6, z), .09, lc, 6)
        if f == F: break
        for i in range(nx + 1):
            for j in range(ny):
                if X(i) <= split: b.box((X(i), Y(j) * 1.0, z + fh / 2), (.6, .6, fh), cn)
                else: b.beam((X(i), Y(j), z), (X(i), Y(j), z + fh), .045, ln, 5); b.sphere((X(i), Y(j), z), .12, lc, 8, 6)
        if f < 8: w = split + 15.6 - 2.5; b.box((-15.6 + w / 2, 0, z + fh / 2), (w, 17.5, fh - .32), gl)
    # programme on the ground
    rr = random.Random(9); t0 = -34
    for k in range(11):
        y = -15 - k * 3.1; s = t0 + k * 5.2 + rr.random() * 3; ln_ = 9 + rr.random() * 13; crit = k in (1, 3, 5, 8, 10); done = max(.12, min(1, 1.25 - k * .13))
        b.box((s + ln_ * done / 2, y, .45), (ln_ * done, 1.35, 1.0), bb if not crit else bc); b.box((s + ln_ * (done + 1) / 2, y, .2), (ln_ * (1 - done) + .01, 1.35, .5), bw); b.box((s + ln_ / 2, y - 1.05, -.05), (ln_, .07, .05), rd if crit else gr)
        if k < 10: b.pipe([(s + ln_, y, .3), (s + ln_ + 1.4, y, .3), (s + ln_ + 1.4, y - 3.1, .3)], .05, lc, 6)
    b.box((0, -32, 2.2), (.07, 36, .07), lc); [b.beam((0, y, -.1), (0, y, 2.2), .04, lc, 6) for y in (-14.2, -50)]
    b.done()
    lamp('AREA', (-46, -40, 50), 26000, (.72, .86, 1), 24, (-6, 0, 18), gloss=False); lamp('AREA', (50, 30, 40), 15000, (.16, .5, 1), 24, (4, 0, 18), gloss=False); lamp('AREA', (-4, -58, 26), 7000, WARM, 14, (0, -26, 0), gloss=False); lamp('AREA', (0, 60, 46), 16000, (.3, .66, 1), 30, (0, 0, 24), gloss=False)
    cam = camera((-52, -80, 36), (4, -14, 17), 27)
    def path(t): a = math.radians(-128 + 26 * t); return (math.cos(a) * 92, math.sin(a) * 92 - 6, 40 - 8 * t), (3, -14, 17)
    return cam, path

def control(fog=0):
    """Project controls: a steel tower rising with its cost, time and progress surfaces - used for reporting pages."""
    world(flat=(.012, .03, .06), strength=.3)
    fl = mat('floor', (.012, .022, .04), .1, .1, wear=.4); ln = mat('line', (.06, .4, 1), emit=1.1); lc = mat('cyan', (.10, .70, .9), emit=1.7); am = mat('amber', (1, .38, .05), emit=1.5); gr = mat('g', (.05, .22, .45), emit=.5); a = mat('a', (.02, .2, .7), .25, .1); c = mat('b', (.42, .5, .6), .35, .1); d = mat('c', (.06, .1, .16), .35, .2)
    b = Build(); b.box((0, 0, -.3), (300, 300, .4), fl); n = 26
    for i in range(n + 1): b.box((-26 + i * 2, 0, -.08), (.03, 26, .01), gr)
    for j in range(14): b.box((0, -13 + j * 2, -.08), (52, .03, .01), gr)
    S = lambda x: 1 / (1 + math.exp(-(x - .5) * 8.5)); P = lambda i: (-26 + 2 * i + 1)
    plan = [(P(i), -2, 14 * S((i + .5) / n) + .4) for i in range(n)]; act = [(P(i), -6, 14 * S((i + .5) / n - .06) * .97 + .4) for i in range(16)]; fc = [(P(i), -6, 14 * S((i + .5) / n - .075) * .985 + .4) for i in range(15, n)]
    b.pipe(plan, .10, c, 10); b.pipe(act, .17, lc, 12); [b.beam(fc[i], V(fc[i]).lerp(V(fc[i + 1]), .55), .09, am, 8) for i in range(len(fc) - 1)]
    for i in range(n):
        g = math.exp(-((i + .5) / n - .5) ** 2 * 14); h1 = 5.5 * g + .3; h2 = 5.5 * math.exp(-((i + .5) / n - .55) ** 2 * 14) + .3
        b.box((P(i), 5, h1 / 2), (1.3, 1.3, h1), d if i > 15 else c); b.box((P(i), 8.4, h2 / 2), (1.3, 1.3, h2), a if i < 16 else d)
        if i < 16: b.box((P(i), 8.4, h2 + .06), (1.3, 1.3, .06), lc)
        b.beam((P(i), -2, 0), plan[i], .02, gr, 4)
    for i in range(16): b.sphere(act[i], .28, lc, 12, 8)
    [b.beam((P(15), y, 0), (P(15), y, 15), .05, ln, 6) for y in (-13, 13)]; b.beam((P(15), -13, 15), (P(15), 13, 15), .05, ln, 6)
    b.done(); lamp('AREA', (-30, -30, 34), 9000, (.7, .85, 1), 16, (0, 0, 3), gloss=False); lamp('AREA', (34, 20, 22), 6000, (.15, .5, 1), 16, (0, 2, 3), gloss=False); lamp('AREA', (0, -26, 10), 1500, WARM, 10, (6, -4, 3), gloss=False)
    cam = camera((-27, -30, 13), (1.5, -.5, 5), 32, 4, 34)
    def path(t): return (-31 + 14 * t, -30 - 1 * t, 15 - 3 * t), (1.5, -.5, 5)
    return cam, path

def holo(name, col, power, fog=None):
    """see-through material that glows at its edges"""
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    o, lw, r, e, t, x = [n.new(k) for k in ('ShaderNodeOutputMaterial', 'ShaderNodeLayerWeight', 'ShaderNodeMapRange', 'ShaderNodeEmission', 'ShaderNodeBsdfTransparent', 'ShaderNodeMixShader')]
    lw.inputs[0].default_value = .35; r.inputs[1].default_value = .15; r.inputs[2].default_value = .95; r.inputs[3].default_value = .10; r.inputs[4].default_value = .95
    e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = power; t.inputs[0].default_value = (.93, .96, 1, 1)
    l.new(lw.outputs['Facing'], r.inputs[0]); l.new(r.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); return m

def twin(fog=0):
    """Digital twin: the platform as its own model, standing on a survey grid."""
    world(flat=(.012, .03, .06), strength=.3); bpy.context.scene.cycles.transparent_max_bounces = 24
    st = holo('st', (.05, .38, 1), .9); yl = holo('yl', (.10, .75, .95), 1.1); dk = holo('dk', (.03, .16, .5), .35); wh = holo('wh', (.25, .62, 1), .8); lt = mat('lt', (1, .55, .18), emit=5); eq = holo('eq', (.04, .28, .8), .6)
    b = Build(); platform(b, (st, yl, dk, wh, lt, eq)); platform(b, (st, yl, dk, wh, lt, eq), 88, 22, full=False); b.lattice((21, 6, 20), (73, 19, 20), 4.2, st, .24, 16)
    fl = mat('floor', (.010, .02, .036), .14, .1, wear=.03); gr = mat('g', (.05, .24, .5), emit=.5); cy = mat('cy', (.12, .72, .95), emit=2)
    b.box((0, 0, -14.4), (900, 900, .4), fl)
    for i in range(-30, 31): b.box((i * 10, 0, -14.17), (.09, 600, .02), gr); b.box((0, i * 10, -14.17), (600, .09, .02), gr)
    for x0, x1, y in ((-21, 21, -30), (21, 88, -30)): b.beam((x0, y, -13), (x1, y, -13), .1, cy, 6); [b.beam((x, y - 2, -13), (x, y + 2, -13), .1, cy, 6) for x in (x0, x1)]
    for z0, z1 in ((-14, 18), (18, 32)): b.beam((-32, -20, z0), (-32, -20, z1), .1, cy, 6); [b.beam((-34, -20, z), (-30, -20, z), .1, cy, 6) for z in (z0, z1)]
    b.done(); lamp('AREA', (0, -60, 60), 9000, (.4, .7, 1), 40, (0, 0, 0), gloss=False)
    cam = camera((-88, -118, 34), (22, 4, 24), 31); cam.data.shift_x = -.06
    def path(t):  # the same camera as offshore(), so the two can dissolve into each other
        cam.data.shift_x, cam.data.shift_y = -.17, .02; a = math.radians(-131 + 13 * t); r = 150 - 12 * t; return (math.cos(a) * r + 10, math.sin(a) * r, 34 - 8 * t), (16, 4, 28)
    return cam, path

def room(fog=0):
    """Project control room: a wall of programme data and two rows of desks."""
    world(flat=(.03, .05, .09), strength=.2)
    wl = mat('wall', (.035, .055, .085), .6); fl = mat('floor', (.045, .055, .07), .2, wear=.5); ce = mat('ceil', (.03, .04, .055), .7); dk = mat('desk', (.10, .12, .15), .35); tp = mat('top', (.34, .24, .15), .4, wear=2); bz = mat('bezel', (.012, .015, .02), .3, .4); ch = mat('chair', (.03, .035, .045), .6); mt = mat('metal', (.5, .54, .58), .3, .9); ln = mat('strip', (.7, .87, 1), emit=6); wm = mat('warm', (1, .62, .3), emit=5)
    c = {k: mat(k, v, emit=e) for k, v, e in (('b', (.03, .30, 1), 1.25), ('c', (.10, .72, .92), 1.25), ('o', (1, .36, .05), 1.3), ('w', (.42, .52, .62), .7), ('g', (.05, .11, .19), .6), ('bg', (.006, .016, .032), 1))}
    b = Build(); b.box((0, 0, -.1), (22, 18, .2), fl); b.box((0, 0, 4.3), (22, 18, .2), ce); b.box((0, 8.1, 2.1), (22, .2, 4.4), wl); [b.box((s * 10.2, 0, 2.1), (.2, 18, 4.4), wl) for s in (-1, 1)]
    for s in (-1, 1): [b.box((s * 10.05, -7 + i * .42, 2.1), (.1, .2, 4.2), tp) for i in range(36)]
    # wall screen
    x0, x1, z0, z1, y = -7.4, 7.4, .95, 3.75, 7.86; b.box((0, y + .06, 2.35), (x1 - x0 + .2, .1, z1 - z0 + .2), bz); b.box((0, y, 2.35), (x1 - x0, .02, z1 - z0), c['bg']); R = random.Random(4); q = lambda X, Z, w, h, m: b.box((X + w / 2, y - .02, Z + h / 2), (w, .02, h), m)
    for i in range(13): q(-7.2 + i * .74, 1.05, .012, 2.6, c['g'])
    for i in range(17):
        s = -7.1 + i * .46 + R.random() * .4; w = .9 + R.random() * 1.7; z = 3.5 - i * .147; cr = i in (1, 2, 5, 8, 9, 12, 15); d = max(.15, min(1, 1.35 - i * .08)); q(s, z, w * d, .085, c['o'] if cr else c['b']); q(s + w * d, z, w * (1 - d) + .01, .085, c['w'])
    q(-3.35, 1.05, .025, 2.6, c['c']); q(2.75, 1.05, .015, 2.6, c['g'])
    S = lambda t: 1 / (1 + math.exp(-(t - .5) * 8))
    for k in range(5): q(3, 2.35 + k * .3, 4.2, .01, c['g'])
    P = [V((3 + 4.2 * i / 28, y - .03, 2.35 + 1.25 * S(i / 28))) for i in range(29)]; A = [V((3 + 4.2 * i / 28, y - .04, 2.35 + 1.25 * S(i / 28 - .07) * .97)) for i in range(29)]
    b.pipe(P, .014, c['w'], 6); b.pipe(A[:17], .024, c['c'], 6); [b.beam(A[i], A[i].lerp(A[i + 1], .55), .018, c['o'], 6) for i in range(17, 28)]
    for i in range(22): g = math.exp(-((i / 21) - .5) ** 2 * 12); q(3.02 + i * .19, 1.12, .13, .12 + .85 * g, c['b'] if i < 13 else c['g'])
    # desks with monitors
    for r, yy in enumerate((3.2, -.6)):
        for s in (-1, 1):
            cx = s * 3.3; b.box((cx, yy, .74), (5.6, .95, .05), tp); b.box((cx, yy + .42, .38), (5.6, .04, .7), dk); [b.box((cx + e * 2.7, yy, .36), (.06, .85, .72), dk) for e in (-1, 1)]; b.box((cx, yy + .45, .05), (5.4, .02, .03), ln)
            for i in range(3):
                mx = cx - 1.85 + i * 1.85
                for e in (-1, 1):
                    m = V((mx + e * .36, yy + .2, 1.17)); b.box(m, (.68, .035, .40), bz, -e * .16); b.beam((m.x, yy + .24, .77), (m.x, yy + .24, 1.0), .02, mt, 8); b.box((m.x, m.y - .024, m.z), (.645, .006, .365), c['bg'], -e * .16)
                    for k in range(6): w = .12 + R.random() * .3; b.box((m.x - .2 + k * .03 + w / 4, m.y - .031, m.z + .13 - k * .05), (w, .004, .022), c['b'] if (k + i) % 3 else c['o'], -e * .16)
                b.box((mx, yy - .22, .775), (.42, .14, .015), bz); b.box((mx + .34, yy - .22, .775), (.07, .11, .02), bz)
                cy_ = yy - .95 - .1 * (i % 2); a = .25 * (i - 1); b.box((mx, cy_, .5), (.52, .5, .08), ch, a); b.box((mx + math.sin(a) * .26, cy_ - .28, .88), (.48, .06, .62), ch, a); b.beam((mx, cy_, .12), (mx, cy_, .47), .03, mt, 10); [b.beam((mx, cy_, .12), (mx + .3 * math.cos(t), cy_ + .3 * math.sin(t), .06), .02, mt, 6) for t in [math.pi * .4 * k for k in range(5)]]
    for s in (-1, 1): b.box((s * 3.4, 1.2, 4.17), (.05, 12, .03), ln); b.box((s * 6.9, 1.2, 4.17), (.05, 12, .03), ln)
    b.box((0, 7.7, 4.14), (15, .05, .03), wm); b.done()
    for s in (-1, 1): lamp('AREA', (s * 3.4, 1, 4.05), 230, (.75, .88, 1), 4, (s * 3.4, 1, 0), gloss=False)
    lamp('AREA', (0, 7, 3), 60, (.3, .6, 1), 6, (0, 0, .6), gloss=False); lamp('AREA', (-8.5, -5, 3.6), 150, WARM, 2, (-4, 1, .7))
    cam = camera((-3.4, -7.2, 1.95), (.35, 5, 1.72), 25)
    def path(t): return (-3.6 + 1.6 * t, -7.4 + .8 * t, 1.95), (.35, 5, 1.72)
    return cam, path
