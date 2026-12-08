"""Build a stand-in "Pip" mascot out of primitives and export it as a GLB.

This plays the part of a file downloaded from a 3D generator, flaws included,
so you can practice the cleanup script without spending a single credit.

Run (Blender 4.2 or newer, headless):
    blender -b --factory-startup --python code/make_stand_in.py -- out/pip_raw.glb
"""
import sys
from pathlib import Path

import bpy

out = Path(sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "pip_raw.glb")
out.parent.mkdir(parents=True, exist_ok=True)

# Start from an empty scene.
bpy.ops.wm.read_factory_settings(use_empty=True)

def add(op, **kw):
    op(**kw)
    return bpy.context.active_object

# A round body, two eyes, a little lantern on a stalk, two stubby feet.
body = add(bpy.ops.mesh.primitive_uv_sphere_add, radius=1.0, segments=48, ring_count=24)
eye_l = add(bpy.ops.mesh.primitive_uv_sphere_add, radius=0.18, location=(-0.35, -0.88, 0.25))
eye_r = add(bpy.ops.mesh.primitive_uv_sphere_add, radius=0.18, location=(0.35, -0.88, 0.25))
stalk = add(bpy.ops.mesh.primitive_cylinder_add, radius=0.05, depth=0.6, location=(0, 0, 1.25))
lantern = add(bpy.ops.mesh.primitive_cylinder_add, radius=0.22, depth=0.35, vertices=12,
              location=(0, 0, 1.65))
foot_l = add(bpy.ops.mesh.primitive_cube_add, size=0.4, location=(-0.45, 0, -1.0))
foot_r = add(bpy.ops.mesh.primitive_cube_add, size=0.4, location=(0.45, 0, -1.0))

# Typical generator quirks, on purpose:
# 1. one part has its normals flipped inside out
bpy.context.view_layer.objects.active = foot_r
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.flip_normals()
bpy.ops.object.mode_set(mode="OBJECT")

# 2. everything is joined into one object with a big unapplied scale
for ob in (body, eye_l, eye_r, stalk, lantern, foot_l, foot_r):
    ob.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
body.name = "pip_raw"
body.scale = (37.0, 37.0, 37.0)        # "why is my model the size of a house?"
body.location = (12.0, -4.0, 30.0)     # and nowhere near the origin

bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=False)
print(f"wrote {out}  faces={len(body.data.polygons)}")
