"""Clean up a generated 3D model in Blender and export it for the web and for printing.

Steps: import -> join -> apply transforms -> merge duplicate vertices ->
recalculate normals -> optional decimate -> scale to a real height ->
origin at the bottom center -> health report -> export GLB (web) + STL (print).

Run (Blender 4.2 or newer, headless; nothing here needs a GPU):
    blender -b --factory-startup --python code/cleanup.py -- \
        out/pip_raw.glb --height-mm 80 --max-faces 20000 --out out/pip_clean

Writes out/pip_clean.glb and out/pip_clean.stl and prints a report.
"""
import argparse
import sys
from pathlib import Path

import bmesh
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("src", help="GLB, glTF, FBX, OBJ or STL file from the generator")
ap.add_argument("--height-mm", type=float, default=80.0, help="final height in millimetres")
ap.add_argument("--max-faces", type=int, default=0, help="decimate above this face count (0 = off)")
ap.add_argument("--out", default="out/clean", help="output path without extension")
args = ap.parse_args(argv)
src, out = Path(args.src), Path(args.out)
out.parent.mkdir(parents=True, exist_ok=True)

# 1. Empty scene, then import by file type.
bpy.ops.wm.read_factory_settings(use_empty=True)
ext = src.suffix.lower()
if ext in (".glb", ".gltf"):
    bpy.ops.import_scene.gltf(filepath=str(src))
elif ext == ".fbx":
    bpy.ops.import_scene.fbx(filepath=str(src))
elif ext == ".obj":
    bpy.ops.wm.obj_import(filepath=str(src))
elif ext == ".stl":
    bpy.ops.wm.stl_import(filepath=str(src))
else:
    sys.exit(f"don't know how to import {ext}")

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    sys.exit("no mesh objects in the file")

# 2. Detach meshes from any parent empties while keeping their world transforms,
#    join every mesh into one object, drop non-mesh leftovers, and apply transforms
#    (so "scale 37" becomes real vertex positions, not a hidden multiplier).
bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
if len(meshes) > 1:
    bpy.ops.object.join()
obj = bpy.context.active_object
obj.name = out.name
for o in list(bpy.context.scene.objects):   # drop empties left over from the import
    if o.type != "MESH":
        bpy.data.objects.remove(o)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# 3. Merge duplicate vertices and make all normals point outward.
bm = bmesh.new()
bm.from_mesh(obj.data)
before = len(bm.verts)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5 * max(obj.dimensions))
merged = before - len(bm.verts)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(obj.data)
bm.free()

# 4. Decimate if the mesh is heavier than we need.
faces_in = len(obj.data.polygons)
if args.max_faces and faces_in > args.max_faces:
    mod = obj.modifiers.new("Decimate", "DECIMATE")
    mod.ratio = args.max_faces / faces_in
    bpy.ops.object.modifier_apply(modifier=mod.name)

# 5. Scale to the requested height (Blender units are metres) and put the
#    origin at the bottom center, so the model stands on the floor at (0, 0, 0).
height_m = args.height_mm / 1000.0
k = height_m / obj.dimensions.z
obj.scale = (k, k, k)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
xs = [v.co.x for v in obj.data.vertices]
ys = [v.co.y for v in obj.data.vertices]
zs = [v.co.z for v in obj.data.vertices]
shift = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, min(zs))
for v in obj.data.vertices:
    v.co.x -= shift[0]
    v.co.y -= shift[1]
    v.co.z -= shift[2]
obj.location = (0, 0, 0)

# 6. Health report: what a slicer or game engine will care about.
bm = bmesh.new()
bm.from_mesh(obj.data)
non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
boundary = sum(1 for e in bm.edges if e.is_boundary)
loose_verts = sum(1 for v in bm.verts if not v.link_edges)
shells = 0
seen = set()
for f in bm.faces:                      # count separate connected pieces
    if f.index in seen:
        continue
    shells += 1
    stack = [f]
    while stack:
        g = stack.pop()
        if g.index in seen:
            continue
        seen.add(g.index)
        for e in g.edges:
            stack.extend(e.link_faces)
volume_ml = bm.calc_volume(signed=False) * 1e6   # m^3 -> cm^3 (= ml)
bm.free()

d = obj.dimensions
print("--- cleanup report ---")
print(f"faces in / out      : {faces_in} / {len(obj.data.polygons)}")
print(f"duplicate verts     : {merged} merged")
print(f"size (mm)           : {d.x*1000:.1f} x {d.y*1000:.1f} x {d.z*1000:.1f}")
print(f"separate shells     : {shells}")
print(f"non-manifold edges  : {non_manifold}  (boundary/open edges: {boundary})")
print(f"loose vertices      : {loose_verts}")
print(f"approx volume       : {volume_ml:.1f} ml")
print("watertight?         :", "yes" if non_manifold == 0 and loose_verts == 0 else "NO - fix before printing")

# 7. Export: GLB for web and engines, STL in millimetres for the slicer.
obj.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(out.with_suffix(".glb")), export_format="GLB",
                          use_selection=True)
bpy.ops.wm.stl_export(filepath=str(out.with_suffix(".stl")), export_selected_objects=True,
                      global_scale=1000.0)
print(f"wrote {out.with_suffix('.glb')} and {out.with_suffix('.stl')}")
