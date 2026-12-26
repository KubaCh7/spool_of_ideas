"""python render.py scena.npz obraz.jpg  [szkic] (Blender jako modul bpy). Scena: siatki z kolorami, patrz sceny.py"""
import math
import sys
import bpy
import numpy as np
from mathutils import Matrix, Vector

KOL = {  # barwa, chropowatosc, metal, przezroczystosc
    "druk": ((.035, .035, .038), .45, 0, 0), "sciana": ((.80, .74, .64), .9, 0, 0), "bialy": ((.86, .85, .82), .45, 0, 0), "drewno": ((.58, .36, .18), .55, 0, 0),
    "jasne": ((.78, .60, .40), .55, 0, 0), "metal": ((.62, .63, .65), .28, 1, 0), "szklo": ((.93, .97, .97), .03, 0, .92), "niebieski": ((.09, .24, .48), .75, 0, 0),
    "czerwony": ((.60, .07, .05), .5, 0, 0), "zielony": ((.13, .34, .10), .6, 0, 0), "zolty": ((.88, .58, .06), .5, 0, 0), "karton": ((.55, .39, .24), .9, 0, 0),
    "papier": ((.93, .91, .86), .9, 0, 0), "szary": ((.36, .37, .39), .85, 0, 0), "turkus": ((.10, .42, .42), .6, 0, 0), "roz": ((.78, .38, .36), .75, 0, 0),
    "ziemia": ((.09, .05, .03), .95, 0, 0), "podloga": ((.62, .53, .42), .7, 0, 0), "ekran": ((.05, .16, .30), .12, 0, 0), "niebo": ((.45, .68, .88), .9, 0, 0), "glina": ((.62, .27, .13), .8, 0, 0)}


def material(k):
    (r, g, b), szor, met, prz = KOL[k]
    m = bpy.data.materials.new(k)
    m.use_nodes = True
    T = m.node_tree
    p = T.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (r, g, b, 1)
    p.inputs["Roughness"].default_value, p.inputs["Metallic"].default_value = szor, met
    p.inputs["Transmission Weight"].default_value = prz
    if k in ("drewno", "jasne", "podloga"):                               # delikatne sloje
        c, mp, n, w = (T.nodes.new("ShaderNode" + q) for q in ("TexCoord", "Mapping", "TexNoise", "MixRGB"))
        mp.inputs["Scale"].default_value = (.012, .16, .16)
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 1.0, 6
        w.inputs[1].default_value, w.inputs[2].default_value = (r * .72, g * .68, b * .62, 1), (min(1, r * 1.18), min(1, g * 1.18), min(1, b * 1.18), 1)
        for a, b_ in ((c.outputs["Object"], mp.inputs[0]), (mp.outputs[0], n.inputs["Vector"]), (n.outputs[0], w.inputs[0]), (w.outputs[0], p.inputs["Base Color"])):
            T.links.new(a, b_)
    return m


def main(plik, out, W=900, H=675, probki=14):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    d = np.load(plik)
    az, el, wyp = (float(q) for q in d["kamera"])
    n = int(d["n"])
    licz = np.concatenate([d[f"v{i}"] for i in range(n) if d[f"l{i}"]])
    lo, hi = licz.min(0), licz.max(0)
    s, c = 100 / np.linalg.norm(hi - lo), (lo + hi) / 2
    pkt, mats = [], {}
    for i in range(n):
        k = str(d[f"k{i}"])
        v = (d[f"v{i}"] - c) * s
        if d[f"l{i}"]:
            pkt += [Vector(q) for q in v[::max(1, len(v) // 4000)]]
        if k == "kadr":                                                    # tylko do ustawienia kamery
            continue
        me = bpy.data.meshes.new("m")
        me.from_pydata(v.tolist(), [], d[f"t{i}"].tolist())
        me.shade_smooth()
        me.set_sharp_from_angle(angle=math.radians(32))
        o = bpy.data.objects.new("o", me)
        sc.collection.objects.link(o)
        if k not in mats:
            mats[k] = material(k)
        me.materials.append(mats[k])
    a, e = math.radians(az), math.radians(el)
    u = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))
    b = Vector((-math.cos(a), -math.sin(a), 0))
    l = Vector((b.y, -b.x, 0))

    def swiatlo(f, r, z, roz, moc):
        q = bpy.data.lights.new("l", "AREA")
        q.size, q.energy = roz, moc
        x = bpy.data.objects.new("l", q)
        sc.collection.objects.link(x)
        x.location = -b * f + l * r + Vector((0, 0, z))
        x.rotation_euler = (-x.location).to_track_quat("-Z", "Y").to_euler()
    swiatlo(150, -120, 130, 90, 520000)
    swiatlo(190, 120, 50, 90, 170000)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (1, .98, .95, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .55
    cam = bpy.data.cameras.new("c")
    co = bpy.data.objects.new("c", cam)
    sc.collection.objects.link(co)
    sc.camera = co
    cam.lens, cam.sensor_fit, cam.clip_end = 62, "HORIZONTAL", 9000
    rot = (-u).to_track_quat("-Z", "Y")
    X, Y = rot @ Vector((1, 0, 0)), rot @ Vector((0, 1, 0))
    hx = 18 / 62
    hy = hx * H / W
    T, D = Vector((0, 0, 0)), 260
    for _ in range(25):
        P = [((p - T).dot(X) / (D - (p - T).dot(u)), (p - T).dot(Y) / (D - (p - T).dot(u))) for p in pkt]
        x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
        T += X * (x0 + x1) / 2 * D + Y * (y0 + y1) / 2 * D
        D *= max((x1 - x0) / 2 / hx, (y1 - y0) / 2 / hy) / wyp
    co.location = T + u * D
    co.rotation_mode, co.rotation_quaternion = "QUATERNION", rot
    sc.render.engine = "CYCLES"
    sc.cycles.samples, sc.cycles.use_denoising, sc.cycles.max_bounces = probki, True, 6
    sc.render.threads_mode, sc.render.threads = "FIXED", 1
    sc.render.resolution_x, sc.render.resolution_y, sc.render.filepath = W, H, out
    sc.render.image_settings.file_format, sc.render.image_settings.quality = "JPEG", 88
    sc.view_settings.view_transform = "AgX"
    bpy.ops.render.render(write_still=True)


main(*sys.argv[1:3], *((480, 360, 6) if "szkic" in sys.argv else ()))
