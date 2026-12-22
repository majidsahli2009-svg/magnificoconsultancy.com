"""Upright pictures (1080x1920) for social videos. Usage: python tall.py OUTDIR W H SAMPLES [shot ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib, scenes, bpy
# shot: scene, camera, target, lens (upright: lens applies to the height)
SHOTS = {
 'offshore1': ('offshore', (-70, -112, 16), (4, 0, 30), 30), 'offshore2': ('offshore', (-36, -62, 7), (-2, 0, 30), 24), 'offshore3': ('offshore', (120, -150, 60), (30, 4, 34), 34),
 'fabrication1': ('fabrication', (-12, 5.6, 2.2), (34, -2.6, 9.5), 24), 'fabrication2': ('fabrication', (20, 5.5, 1.4), (40, -5, 9), 20), 'fabrication3': ('fabrication', (70, 8.5, 15), (20, -3, 3), 26),
 'bridge1': ('bridge', (-60, -120, 8), (30, 0, 66), 26), 'bridge2': ('bridge', (118, -96, 58), (206, 6, 42), 24), 'bridge3': ('bridge', (-26, 0, 37.5), (120, 0, 62), 22),
 'highrise1': ('highrise', (-66, -100, 60), (8, 10, 118), 24), 'highrise2': ('highrise', (-30, -46, 150), (4, 0, 168), 22), 'highrise3': ('highrise', (90, -130, 200), (10, 20, 110), 28),
 'plant1': ('plant', (-26, -34, 3), (8, 20, 26), 23), 'plant2': ('plant', (66, -34, 26), (14, 22, 24), 22), 'plant3': ('plant', (30, -26, 2.2), (22, 20, 24), 20),
 'mep1': ('mep', (-1.6, .5, 1.5), (14, -.6, 2.6), 20), 'mep2': ('mep', (2.4, -.4, 1.2), (6.4, -3.1, 1.75), 24), 'mep3': ('mep', (24, 1.6, 1.3), (10, -.8, 3.1), 18),
 'fitout1': ('fitout', (-1.8, -2.2, 1.4), (15, .6, 2.5), 22), 'fitout2': ('fitout', (9.5, -3.6, 1.5), (16, 1.6, 1.9), 28), 'fitout3': ('fitout', (3, 4.8, 1.5), (15, -7.2, 2.3), 24),
 'room1': ('room', (-2.4, -7.6, 1.8), (.3, 6, 2.0), 24), 'room2': ('room', (1.2, 1.5, 1.6), (4.6, 7.8, 2.4), 26),
 'digital1': ('digital', (-46, -84, 34), (2, -16, 20), 30), 'twin1': ('twin', (-74, -116, 14), (4, 0, 20), 28), 'xray': ('twin', (-70, -112, 16), (4, 0, 30), 30), 'control1': ('control', (-25, -26, 10), (4, -2, 6.5), 30)}
out, w, h, s = sys.argv[1], *[int(x) for x in sys.argv[2:5]]; os.makedirs(out, exist_ok=True)
for n in sys.argv[5:] or SHOTS:
    f = f'{out}/{n}.png'
    if os.path.exists(f): continue
    sc, loc, tgt, lens = SHOTS[n]; r = lib.reset(w, h, s); cam, _ = getattr(scenes, sc)(); cam.data.shift_x = cam.data.shift_y = 0; cam.data.lens = lens; cam.data.dof.use_dof = False; lib.aim(cam, loc, tgt)
    r.render.filepath = f; bpy.ops.render.render(write_still=True)
