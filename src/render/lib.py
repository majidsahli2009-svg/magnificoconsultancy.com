"""Small modelling kit for the Magnifico scenes. Everything is built from code: no bought or copied models."""
import bpy, math, random
from mathutils import Vector as V, Matrix

FOG = (0.030, 0.075, 0.150)

def reset(w=2400, h=1350, samples=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; c = s.cycles
    c.samples = samples; c.use_denoising = True; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4
    c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y = w, h
    s.view_settings.view_transform = 'AgX'
    s.render.use_persistent_data = True
    return s

def world(elev=3, rot=0, strength=.12, tint=(.45, .68, 1.0), sun=.5, flat=None):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links; n.clear()
    o = n.new('ShaderNodeOutputWorld'); b = n.new('ShaderNodeBackground'); l.new(b.outputs[0], o.inputs[0])
    if flat: b.inputs[0].default_value = (*flat, 1); b.inputs[1].default_value = strength; return
    k = n.new('ShaderNodeTexSky'); k.sky_type = 'MULTIPLE_SCATTERING'; k.sun_elevation = math.radians(elev); k.sun_rotation = math.radians(rot)
    k.sun_intensity = sun; k.air_density = 1.2; k.aerosol_density = 1.6; k.ozone_density = 5
    m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'MULTIPLY'; m.inputs[0].default_value = 1
    m.inputs[7].default_value = (*tint, 1); l.new(k.outputs[0], m.inputs[6]); l.new(m.outputs[2], b.inputs[0]); b.inputs[1].default_value = strength

_m = {}
def mat(name, col=(.5, .5, .5), rough=.5, metal=0, emit=0, fog=0, fogcol=None, alpha=None, bump=None, windows=None, wear=0):
    """fog = distance (m) where haze reaches ~63 %. windows = (scale, lit share)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial')
    if emit:
        sh = n.new('ShaderNodeEmission'); sh.inputs[0].default_value = (*col, 1); sh.inputs[1].default_value = emit
    else:
        sh = n.new('ShaderNodeBsdfPrincipled'); sh.inputs['Base Color'].default_value = (*col, 1)
        sh.inputs['Roughness'].default_value = rough; sh.inputs['Metallic'].default_value = metal
        if alpha: sh.inputs['Transmission Weight'].default_value = 1; sh.inputs['IOR'].default_value = alpha
        if wear:
            g = n.new('ShaderNodeNewGeometry'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = wear; t.inputs['Detail'].default_value = 8
            l.new(g.outputs['Position'], t.inputs['Vector'])
            r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .68
            r.color_ramp.elements[0].color = (*[c * .55 for c in col], 1); r.color_ramp.elements[1].color = (*[min(1, c * 1.25) for c in col], 1)
            l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], sh.inputs['Base Color'])
            mr = n.new('ShaderNodeMapRange'); mr.inputs[3].default_value = max(.08, rough - .18); mr.inputs[4].default_value = min(1, rough + .2); l.new(t.outputs[0], mr.inputs[0]); l.new(mr.outputs[0], sh.inputs['Roughness'])
        if bump:
            g = n.new('ShaderNodeNewGeometry'); prev = None
            for sc, st in bump:
                t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = 6
                mp = n.new('ShaderNodeMapping'); mp.name = 'flow'; mp.inputs['Scale'].default_value = (1, 1.9, 1); l.new(g.outputs['Position'], mp.inputs[0]); l.new(mp.outputs[0], t.inputs['Vector'])
                bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = min(1, st); bp.inputs['Distance'].default_value = .35 / sc * .3; l.new(t.outputs[0], bp.inputs['Height'])
                if prev: l.new(prev.outputs[0], bp.inputs['Normal'])
                prev = bp
            l.new(prev.outputs[0], sh.inputs['Normal'])
        if windows:
            (sx, sz), lit, power = windows
            g = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], sp.inputs[0])
            ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; l.new(sp.outputs[0], ad.inputs[0]); l.new(sp.outputs[1], ad.inputs[1])
            def math_(op, a, b):
                q = n.new('ShaderNodeMath'); q.operation = op; l.new(a, q.inputs[0]); q.inputs[1].default_value = b; return q.outputs[0]
            u, v = math_('DIVIDE', ad.outputs[0], sx), math_('DIVIDE', sp.outputs[2], sz)
            fu, fv = math_('GREATER_THAN', math_('FRACT', u, 0), .22), math_('GREATER_THAN', math_('FRACT', v, 0), .38)
            cb = n.new('ShaderNodeCombineXYZ'); l.new(math_('FLOOR', u, 0), cb.inputs[0]); l.new(math_('FLOOR', v, 0), cb.inputs[1])
            wn = n.new('ShaderNodeTexWhiteNoise'); l.new(cb.outputs[0], wn.inputs[0]); on = math_('GREATER_THAN', wn.outputs[0], 1 - lit)
            a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; l.new(fu, a.inputs[0]); l.new(fv, a.inputs[1])
            b = n.new('ShaderNodeMath'); b.operation = 'MULTIPLY'; l.new(a.outputs[0], b.inputs[0]); l.new(on, b.inputs[1])
            nz = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'], nz.inputs[0]); side = math_('LESS_THAN', nz.outputs[2], .5)
            c = n.new('ShaderNodeMath'); c.operation = 'MULTIPLY'; l.new(b.outputs[0], c.inputs[0]); l.new(side, c.inputs[1])
            l.new(math_('MULTIPLY', c.outputs[0], power), sh.inputs['Emission Strength'])
            r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (1, .62, .30, 1); r.color_ramp.elements[1].color = (.55, .78, 1, 1); r.color_ramp.elements[0].position = .7; l.new(wn.outputs[0], r.inputs[0])
            l.new(r.outputs[0], sh.inputs['Emission Color'])
    if fog:
        cd = n.new('ShaderNodeCameraData'); d = n.new('ShaderNodeMath'); d.operation = 'DIVIDE'; l.new(cd.outputs['View Distance'], d.inputs[0]); d.inputs[1].default_value = -fog
        e = n.new('ShaderNodeMath'); e.operation = 'EXPONENT'; l.new(d.outputs[0], e.inputs[0])
        lp = n.new('ShaderNodeLightPath'); iv = n.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; l.new(e.outputs[0], iv.inputs[1])
        mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; l.new(iv.outputs[0], mu.inputs[0]); l.new(lp.outputs['Is Camera Ray'], mu.inputs[1])
        em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = (*(fogcol or FOG), 1); em.inputs[1].default_value = 1
        mx = n.new('ShaderNodeMixShader'); l.new(mu.outputs[0], mx.inputs[0]); l.new(sh.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); sh = mx
    l.new(sh.outputs[0], out.inputs[0]); return m

class Build:
    """Collects simple solids per material and turns each into one mesh."""
    def __init__(s): s.d = {}; s.smooth = set()
    def _g(s, m): return s.d.setdefault(m.name, (m, [], []))
    def beam(s, a, b, r, m, n=10, r2=None):
        a, b = V(a), V(b); r2 = r if r2 is None else r2; ax = b - a
        if ax.length < 1e-6: return
        q = ax.to_track_quat('Z', 'Y'); _, v, f = s._g(m); o = len(v)
        for p, rr in ((a, r), (b, r2)):
            for i in range(n):
                t = 2 * math.pi * i / n + math.pi / n; v.append(p + q @ V((math.cos(t) * rr, math.sin(t) * rr, 0)))
        for i in range(n): j = (i + 1) % n; f.append((o + i, o + j, o + n + j, o + n + i))
        f.append(tuple(range(o + n - 1, o - 1, -1))); f.append(tuple(range(o + n, o + 2 * n)))
    def bar(s, a, b, w, h, m):
        """rectangular member"""
        a, b = V(a), V(b); ax = b - a; q = ax.to_track_quat('Z', 'Y'); _, v, f = s._g(m); o = len(v)
        for p in (a, b):
            for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): v.append(p + q @ V((x * w / 2, y * h / 2, 0)))
        f += [(o, o + 1, o + 5, o + 4), (o + 1, o + 2, o + 6, o + 5), (o + 2, o + 3, o + 7, o + 6), (o + 3, o, o + 4, o + 7), (o + 3, o + 2, o + 1, o), (o + 4, o + 5, o + 6, o + 7)]
    def box(s, c, d, m, rz=0):
        c = V(c); _, v, f = s._g(m); o = len(v); R = Matrix.Rotation(rz, 3, 'Z')
        for z in (-1, 1):
            for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): v.append(c + R @ V((x * d[0] / 2, y * d[1] / 2, z * d[2] / 2)))
        f += [(o, o + 1, o + 5, o + 4), (o + 1, o + 2, o + 6, o + 5), (o + 2, o + 3, o + 7, o + 6), (o + 3, o, o + 4, o + 7), (o + 3, o + 2, o + 1, o), (o + 4, o + 5, o + 6, o + 7)]
    def ibeam(s, a, b, w, h, m, t=.12):
        a, b = V(a), V(b); ax = (b - a).normalized(); up = V((0, 0, 1)) if abs(ax.z) < .9 else V((0, 1, 0)); side = ax.cross(up).normalized(); up = side.cross(ax)
        _, v, f = s._g(m)
        for cu, du, dv in ((h / 2 - t * h / 2, w, t * h), (-h / 2 + t * h / 2, w, t * h), (0, t * w, h * (1 - 2 * t))):
            o = len(v)
            for p in (a, b):
                for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): v.append(p + side * x * du / 2 + up * (cu + y * dv / 2))
            f += [(o, o + 1, o + 5, o + 4), (o + 1, o + 2, o + 6, o + 5), (o + 2, o + 3, o + 7, o + 6), (o + 3, o, o + 4, o + 7), (o + 3, o + 2, o + 1, o), (o + 4, o + 5, o + 6, o + 7)]
    def sphere(s, c, r, m, n=24, k=12, sz=1):
        c = V(c); _, v, f = s._g(m); o = len(v)
        for i in range(k + 1):
            ph = math.pi * i / k
            for j in range(n): t = 2 * math.pi * j / n; v.append(c + V((r * math.sin(ph) * math.cos(t), r * math.sin(ph) * math.sin(t), r * sz * math.cos(ph))))
        for i in range(k):
            for j in range(n): q = (j + 1) % n; f.append((o + i * n + j, o + (i + 1) * n + j, o + (i + 1) * n + q, o + i * n + q))
    def vessel(s, a, b, r, m):
        s.beam(a, b, r, m, 28); s.sphere(a, r * .999, m); s.sphere(b, r * .999, m)
    def pipe(s, pts, r, m, n=12):
        for a, b in zip(pts, pts[1:]): s.beam(a, b, r, m, n)
        for p in pts[1:-1]: s.sphere(p, r * 1.04, m, 14, 8)
    def lattice(s, a, b, w, m, r=.12, bays=10, w2=None, up=(0, 0, 1)):
        """square lattice boom or truss from a to b"""
        a, b = V(a), V(b); w2 = w if w2 is None else w2; ax = (b - a).normalized(); up = V(up)
        if abs(ax.dot(up)) > .95: up = V((0, 1, 0))
        sd = ax.cross(up).normalized(); up = sd.cross(ax); P = []
        for i in range(bays + 1):
            t = i / bays; c = a.lerp(b, t); k = (w * (1 - t) + w2 * t) / 2
            P.append([c + sd * x * k + up * y * k for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        for i in range(bays):
            for j in range(4):
                q = (j + 1) % 4; s.beam(P[i][j], P[i + 1][j], r, m, 6); s.beam(P[i][j], P[i][q], r * .6, m, 5)
                s.beam(P[i][j if i % 2 else q], P[i + 1][q if i % 2 else j], r * .6, m, 5)
        for j in range(4): s.beam(P[-1][j], P[-1][(j + 1) % 4], r, m, 5)
    def rail(s, pts, m, h=1.1, r=.035, step=2):
        for a, b in zip(pts, pts[1:]):
            a, b = V(a), V(b); k = max(1, int((b - a).length / step))
            for z in (h, h * .5): s.beam(a + V((0, 0, z)), b + V((0, 0, z)), r, m, 4)
            for i in range(k + 1): p = a.lerp(b, i / k); s.beam(p, p + V((0, 0, h)), r, m, 4)
    def done(s, smooth=()):
        out = {}
        for name, (m, v, f) in s.d.items():
            me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.materials.append(m); me.update()
            ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); out[name] = ob
            if True:
                me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
                me.set_sharp_from_angle(angle=math.radians(38))
        return out

def lamp(kind, loc, energy, col=(1, 1, 1), size=1, target=None, spot=60, gloss=True):
    d = bpy.data.lights.new('l', kind); d.energy = energy; d.color = col
    if kind == 'AREA': d.size = size
    elif kind == 'SUN': d.angle = math.radians(size)
    else: d.shadow_soft_size = size
    if kind == 'SPOT': d.spot_size = math.radians(spot); d.spot_blend = .6
    o = bpy.data.objects.new('l', d); o.location = loc; bpy.context.collection.objects.link(o)
    if kind == 'AREA': o.visible_camera = False; o.visible_transmission = False; o.visible_glossy = gloss
    if target is not None: o.rotation_euler = (V(target) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def camera(loc, target, lens=35, fstop=None, focus=None, clip=20000):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.clip_end = clip; c.clip_start = .1
    o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
    aim(o, loc, target)
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus or (V(target) - V(loc)).length
    return o

def aim(o, loc, target):
    o.location = loc; o.rotation_euler = (V(target) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
