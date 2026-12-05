#!/usr/bin/env python3
"""Road and pavement generation for LTAZ Kapadokya Airport Landside"""

import bpy
import math

def create_main_road():
    """Main vehicle road in front of terminal"""
    width = 8.0  # meters
    length = 110.0  # terminal + approach
    
    bpy.ops.mesh.primitive_plane_add(size=length, location=(0, 0, 0))
    road = bpy.context.active_object
    road.name = "Main_Road"
    road.scale = (width/length, 1.0, 1.0)
    
    # Subdivision for surface detail
    mod = road.modifiers.new(name="Subdivision", type='SUBSURF')
    mod.levels = 2
    mod.render_levels = 2
    
    # Asphalt material
    mat = bpy.data.materials.new(name="Asphalt_Mat")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.18, 0.18, 0.18, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.78
        bsdf.inputs['Metallic'].default_value = 0.0
    road.data.materials.append(mat)
    
    # Center line marking
    bpy.ops.mesh.primitive_plane_add(size=0.8, location=(0, 2.5, 0.02))
    line = bpy.context.active_object
    line.name = "Road_Line_Center"
    line.scale = (30.0, 0.15, 0.05)
    
    lmat = bpy.data.materials.new(name="Line_Mat")
    lmat.use_nodes = True
    lbsdf = lmat.node_tree.nodes.get("Principled BSDF")
    if lbsdf:
        lbsdf.inputs['Base Color'].default_value = (1.0, 1.0, 1.0, 1.0)
        lbsdf.inputs['Roughness'].default_value = 0.2
    line.data.materials.append(lmat)
    
    # Side markings
    for y_pos in [1.25, 3.75]:
        bpy.ops.mesh.primitive_plane_add(size=0.8, location=(0, y_pos, 0.02))
        line = bpy.context.active_object
        line.name = f"Road_Line_Side_{y_pos}"
        line.scale = (30.0, 0.15, 0.05)
        line.data.materials.append(lmat)
    
    return road

def create_taxi_lanes():
    """Create taxiway/hangar access lanes"""
    # Simple representation of taxi lanes near the terminal
    for i, pos in enumerate([(-20, 5), (20, 5), (-20, -5), (20, -5)]):
        bpy.ops.mesh.primitive_plane_add(
            size=25, 
            location=(pos[0], pos[1], 0)
        )
        lane = bpy.context.active_object
        lane.name = f"Taxi_Lane_{i+1}"
        lane.scale = (1.0, 1.0, 0.02)
        
        mat = bpy.data.materials.new(name="TaxiLane_Mat")
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs['Base Color'].default_value = (0.15, 0.15, 0.15, 1.0)
            bsdf.inputs['Roughness'].default_value = 0.7
        lane.data.materials.append(mat)
    
    return True