"""Run inside Blender (blender scene.blend --python blender_view.py): look through the story camera in solid block colours.
This is what the site's "Open in Blender" button does, so the file always opens the way it looks in the previews."""
import bpy


def apply():
    try:
        scene = bpy.context.scene
        for win in bpy.context.window_manager.windows:
            for area in win.screen.areas:
                if area.type != "VIEW_3D":
                    continue
                for sp in area.spaces:
                    if sp.type == "VIEW_3D":
                        sp.shading.type, sp.shading.color_type, sp.shading.light = "SOLID", "OBJECT", "STUDIO"
                        sp.clip_end = 2000
                        if sp.region_3d:
                            sp.region_3d.view_perspective = "CAMERA"       # same as pressing Numpad 0
        scene.frame_set(scene.frame_start)
    except Exception as e:
        print("view setup skipped:", e)
    return None                                                            # run once


apply()
bpy.app.timers.register(apply, first_interval=0.7)                         # again once the window has finished opening
