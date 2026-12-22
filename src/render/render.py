"""Usage: python render.py still NAME OUT.png [W H SAMPLES] | python render.py film NAME OUTDIR FRAMES [W H SAMPLES] [T0 T1] [START STEP]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib, scenes, bpy
mode, name, out = sys.argv[1:4]; a = [float(x) for x in sys.argv[4:]]
if mode == 'still':
    w, h, s = [int(x) for x in (a + [2400, 1350, 96][len(a):])[:3]]
    sc = lib.reset(w, h, s); getattr(scenes, name)(); sc.render.filepath = out; bpy.ops.render.render(write_still=True)
else:
    n = int(a[0]); w, h, s = int(a[1]), int(a[2]), int(a[3]); t0, t1 = a[4:6]; st, step = int(a[6]), int(a[7])
    sc = lib.reset(w, h, s); cam, path = getattr(scenes, name)(); os.makedirs(out, exist_ok=True)
    for i in range(st, n, step):
        f = f'{out}/{i:04d}.png'
        if os.path.exists(f): continue
        t = t0 + (t1 - t0) * i / (n - 1); lib.aim(cam, *path(t))
        for m in bpy.data.materials:
            for nd in m.node_tree.nodes:
                if nd.name.startswith('flow'): nd.inputs['Location'].default_value = (i * .02, i * .035, i * .012)
        sc.render.filepath = f; bpy.ops.render.render(write_still=True)
