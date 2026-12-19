"""blender_build.py - runs INSIDE Blender. Builds the blockout scene from plan.json.

    blender -b --factory-startup -P blender_build.py -- plan.json out_dir stills|video

Writes out_dir/scene.blend and out_dir/stills/*.png (and out_dir/blockout.mp4 in video mode).
Prints one line starting with RESULT: followed by JSON.
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

DOOR_H = 2.1
WALL_T = 0.15


def parse_args():
    a = sys.argv[sys.argv.index("--") + 1:]
    return a[0], a[1], (a[2] if len(a) > 2 else "stills")


def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make(shape, name, size, center, color, rot=0.0):
    ops = bpy.ops.mesh
    if shape == "cylinder":
        ops.primitive_cylinder_add(vertices=32, radius=0.5, depth=1)
    elif shape == "sphere":
        ops.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.5)
    elif shape == "cone":
        ops.primitive_cone_add(vertices=32, radius1=0.5, radius2=0, depth=1)
    else:
        ops.primitive_cube_add(size=1)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    o.location = center
    o.rotation_euler = (0, 0, rot)
    o.color = (color[0], color[1], color[2], 1)
    return o


def build_room(R):
    W, D, H = R["width"], R["depth"], R["height"]
    col = R["color"]
    make("box", "floor", (W + 2 * WALL_T, D + 2 * WALL_T, 0.05), (0, 0, -0.025), [c * 0.8 for c in col])
    if not R["walls"]:
        return
    for wall in ("north", "south", "east", "west"):
        along_x = wall in ("north", "south")
        L = W if along_x else D
        sign = 1 if wall in ("north", "east") else -1
        off = (D if along_x else W) / 2 + WALL_T / 2
        ops = sorted([(o["offset"] - o["width"] / 2, o["offset"] + o["width"] / 2)
                      for o in R["openings"] if o["wall"] == wall])
        lo, hi = -L / 2 - WALL_T, L / 2 + WALL_T
        pieces, cur = [], lo
        for a, b in ops:
            a, b = max(a, lo), min(b, hi)
            if a > cur:
                pieces.append((cur, a, 0, H))
            if H > DOOR_H:
                pieces.append((a, b, DOOR_H, H))
            cur = max(cur, b)
        if cur < hi:
            pieces.append((cur, hi, 0, H))
        for i, (a, b, z0, z1) in enumerate(pieces):
            if b - a < 1e-4:
                continue
            c = ((a + b) / 2, sign * off) if along_x else (sign * off, (a + b) / 2)
            s = (b - a, WALL_T) if along_x else (WALL_T, b - a)
            make("box", "wall_%s_%d" % (wall, i), (s[0], s[1], z1 - z0), (c[0], c[1], (z0 + z1) / 2), col)


def build_blocks(blocks):
    objs = {}
    for b in blocks:
        s = b["size"]
        p0 = b["pose"][0]
        o = make(b["shape"], b["name"], s, (p0[0], p0[1], p0[2] + s[2] / 2), b["color"])
        if b["role"] in ("character", "vehicle"):  # white nose on the front face
            n = make("box", b["name"] + "_front", (0.3 * s[0], 0.12, 0.2 * s[2]), (0, 0, 0), (1, 1, 1))
            n.parent = o
            n.scale = (0.3, 0.12 / max(s[1], 1e-3), 0.2)
            n.location = (0, 0.5, 0.3)
        objs[b["name"]] = o
    return objs


def animate(plan, objs, cam):
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, plan["frames"]
    for b in plan["blocks"]:
        o, s = objs[b["name"]], b["size"]
        for i, (x, y, z, h) in enumerate(b["pose"]):
            o.location = (x, y, z + s[2] / 2)
            o.rotation_euler = (0, 0, math.radians(h))
            o.keyframe_insert("location", frame=i + 1)
            o.keyframe_insert("rotation_euler", frame=i + 1, index=2)
    prev = None
    for i, c in enumerate(plan["camera"]):
        pos, look = Vector(c["pos"]), Vector(c["look"])
        f = (look - pos).normalized()
        r = f.cross(Vector((0, 0, 1)))
        r = r.normalized() if math.hypot(r.x, r.y) > 1e-6 else Vector((1, 0, 0))
        u = r.cross(f)
        m = Matrix(((r.x, u.x, -f.x), (r.y, u.y, -f.y), (r.z, u.z, -f.z)))
        e = m.to_euler("XYZ", prev) if prev else m.to_euler("XYZ")
        prev = e
        cam.location, cam.rotation_euler = pos, e
        cam.data.lens = c["lens"]
        cam.keyframe_insert("location", frame=i + 1)
        cam.keyframe_insert("rotation_euler", frame=i + 1)
        cam.data.keyframe_insert("lens", frame=i + 1)


def set_output(scene, path, video):
    if video:
        try:
            scene.render.image_settings.media_type = "VIDEO"  # Blender 5.x
        except Exception:
            pass
        scene.render.image_settings.file_format = "FFMPEG"
        scene.render.ffmpeg.format = "MPEG4"
        scene.render.ffmpeg.codec = "H264"
        scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
        scene.render.ffmpeg.ffmpeg_preset = "REALTIME"
    else:
        try:
            scene.render.image_settings.media_type = "IMAGE"
        except Exception:
            pass
        scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = path


def set_viewports():
    """Save the file so it opens with block colours and looking through the story camera."""
    try:
        for scr in bpy.data.screens:
            for area in scr.areas:
                if area.type == "VIEW_3D":
                    for sp in area.spaces:
                        if sp.type == "VIEW_3D":
                            sp.shading.type, sp.shading.color_type, sp.shading.light = "SOLID", "OBJECT", "STUDIO"
                            sp.clip_end = 2000
                            if sp.region_3d:
                                sp.region_3d.view_perspective = "CAMERA"
    except Exception as e:
        print("viewport setup skipped:", e)


def main():
    plan_path, out, mode = parse_args()
    plan = json.load(open(plan_path))
    os.makedirs(os.path.join(out, "stills"), exist_ok=True)
    clear()
    scene = bpy.context.scene
    scene.render.fps = plan["fps"]
    scene.render.resolution_x, scene.render.resolution_y = plan["width"], plan["height"]
    scene.render.resolution_percentage = 100
    scene.render.engine = "BLENDER_WORKBENCH"
    sh = scene.display.shading
    sh.light, sh.color_type = "STUDIO", "OBJECT"
    sh.show_shadows = True
    sh.show_object_outline = True
    scene.world = bpy.data.worlds.new("World")
    scene.world.color = (0.55, 0.6, 0.65)
    build_room(plan["room"])
    objs = build_blocks(plan["blocks"])
    cd = bpy.data.cameras.new("Camera")
    cd.sensor_fit, cd.sensor_width = "HORIZONTAL", 36
    cam = bpy.data.objects.new("Camera", cd)
    scene.collection.objects.link(cam)
    scene.camera = cam
    animate(plan, objs, cam)
    set_viewports()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "scene.blend"))

    # preview stills: the middle frame of each camera shot (at most 8)
    groups = {}
    for i, c in enumerate(plan["camera"]):
        groups.setdefault(c.get("shot", 0), []).append(i + 1)
    frames = sorted(g[len(g) // 2] for g in groups.values())
    if len(frames) > 8:
        frames = frames[::max(1, len(frames) // 8)][:8]
    if plan.get("still_frames"):
        frames = plan["still_frames"]
    n = plan["frames"]
    stills, proj = [], []
    asp = plan["width"] / plan["height"]
    for fr in frames:
        scene.frame_set(fr)
        path = os.path.join(out, "stills", "frame_%04d.png" % fr)
        set_output(scene, path, False)
        bpy.ops.render.render(write_still=True)
        stills.append({"frame": fr, "t": round((fr - 1) / plan["fps"], 2), "file": "stills/frame_%04d.png" % fr})
        for name, o in objs.items():
            v = world_to_camera_view(scene, cam, o.matrix_world.translation)
            proj.append({"frame": fr, "name": name, "x": round(v.x * 2 - 1, 4), "y": round(v.y * 2 - 1, 4), "depth": round(v.z, 3)})
    # top-down overview map (north is up) so the layout and paths can be judged at a glance
    overview = None
    try:
        R = plan["room"]
        od = bpy.data.cameras.new("Overview")
        od.type, od.ortho_scale, od.clip_end = "ORTHO", max(R["width"], R["depth"]) * 1.08, 500
        ov = bpy.data.objects.new("Overview", od)
        scene.collection.objects.link(ov)
        ov.location = (0, 0, 120)
        scene.camera = ov
        scene.frame_set(max(1, n // 2))
        set_output(scene, os.path.join(out, "stills", "overview.png"), False)
        bpy.ops.render.render(write_still=True)
        scene.camera = cam
        bpy.data.objects.remove(ov, do_unlink=True)
        overview = "stills/overview.png"
    except Exception as e:
        print("overview skipped:", e)
        scene.camera = cam
    result = {"blend": "scene.blend", "stills": stills, "proj": proj, "overview": overview}
    if mode == "video":
        scene.frame_start, scene.frame_end = 1, n
        set_output(scene, os.path.join(out, "blockout.mp4"), True)
        bpy.ops.render.render(animation=True)
        result["video"] = "blockout.mp4"
    print("RESULT:" + json.dumps(result))


main()
