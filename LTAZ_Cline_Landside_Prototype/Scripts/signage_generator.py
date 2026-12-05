#!/usr/bin/env python3
"""Signage generation for LTAZ Kapadokya Airport Landside (compact)"""

import bpy

signs = [
    {"key": "DEP", "x": 22, "y": 55, "tr": "GİDENLER"},
    {"key": "ARR", "x": -22, "y": 55, "tr": "GELİŞENLER"},
]

for s in signs:
    bpy.ops.mesh.primitive_plane_add(size=4.0, location=(s["x"], s["y"], 1.25))
    board = bpy.context.active_object
    board.name = f"Sign_{s['key']}"
    board.scale = (4.0, 1.0, 0.2)

    mat = bpy.data.materials.new(name=f"SignMat_{s['key']}")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (1.0, 1.0, 1.0, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.1
    board.data.materials.append(mat)

# Direction arrows
for i in range(3):
    x = (i - 1) * 6
    y = 30
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.4, location=(x, y, 0.2))
    arrow = bpy.context.active_object
    arrow.name = f"RoadArrow_{i+1}"

    mat = bpy.data.materials.new(name="ArrowMat")
    mat.use_nodes = True
    lbsdf = mat.node_tree.nodes.get("Principled BSDF")
    if lbsdf:
        lbsdf.inputs['Base Color'].default_value = (1.0, 1.0, 1.0, 1.0)
        lbsdf.inputs['Roughness'].default_value = 0.2
    arrow.data.materials.append(mat)
