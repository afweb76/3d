#!/usr/bin/env python3
"""Parking area generation for LTAZ Kapadokya Airport Landside"""

import bpy

def create_parking_area():
    """Open-air parking in front of terminal"""
    spot_w = 2.5  # spot width
    spot_l = 5.0  # spot length
    spacing = 0.3
    
    # Calculate layout based on terminal dimensions
    spots_per_row = int(34.0 / (spot_w + spacing))  # terminal width approx
    rows = int((105.0 * 0.6) / (spot_l + spacing))  # 60% of terminal length
    
    # Main parking surface
    bpy.ops.mesh.primitive_plane_add(
        size=spot_w * (spots_per_row + 2), 
        location=(0, -8, 0)
    )
    parking = bpy.context.active_object
    parking.name = "Parking_Main"
    parking.scale = (1.0, 1.0, 0.02)
    
    mat = bpy.data.materials.new(name="Parking_Mat")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.22, 0.22, 0.22, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.8
    parking.data.materials.append(mat)
    
    # Parking spots grid
    for row in range(rows):
        for spot in range(spots_per_row):
            x = (spot * (spot_w + spacing)) - (spot_w * spots_per_row / 2) + (spot_w / 2)
            y = -(row * (spot_l + spacing)) + 2
            
            bpy.ops.mesh.primitive_cube_add(
                size=1,
                location=(x, y, 0.01)
            )
            spot_obj = bpy.context.active_object
            spot_obj.name = f"Parking_Spot_{row}_{spot}"
            spot_obj.scale = (spot_w, spot_l, 0.05)
            
            spot_mat = bpy.data.materials.new(name="Spot_Mat")
            spot_mat.use_nodes = True
            bsdf = spot_mat.node_tree.nodes.get("Principled BSDF")
            if bsdf:
                bsdf.inputs['Base Color'].default_value = (0.25, 0.25, 0.25, 1.0)
                bsdf.inputs['Roughness'].default_value = 0.7
            spot_obj.data.materials.append(spot_mat)
            
            # Tire marks every 3rd spot
            if spot % 3 == 0:
                bpy.ops.mesh.primitive_cube_add(
                    size=0.3,
                    location=(x, y - 0.1, 0.06)
                )
                tire = bpy.context.active_object
                tire.scale = (0.6, 0.15, 0.03)
                tmat = bpy.data.materials.new(name="Tire_Mark_Mat")
                tmat.use_nodes = True
                bsdf = tmat.node_tree.nodes.get("Principled BSDF")
                if bsdf:
                    bsdf.inputs['Base Color'].default_value = (0.0, 0.0, 0.0, 1.0)
                    bsdf.inputs['Roughness'].default_value = 0.9
                tire.data.materials.append(tmat)
    
    # Parking barriers / entrance barriers
    for pos in [-12, 55]:
        bpy.ops.mesh.primitive_cube_add(
            size=(2.0, 0.3, 1.0),
            location=(pos, -6, 0.5)
        )
        barrier = bpy.context.active_object
        barrier.name = "Parking_Barrier"
        
        bmat = bpy.data.materials.new(name="Barrier_Mat")
        bmat.use_nodes = True
        bsdf = bmat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs['Base Color'].default_value = (0.5, 0.5, 0.5, 1.0)
            bsdf.inputs['Roughness'].default_value = 0.4
            bsdf.inputs['Metallic'].default_value = 0.8
        barrier.data.materials.append(bmat)
    
    # Direction arrows in parking rows
    for row in range(rows):
        y = -(row * (spot_l + spacing)) + 2
        bpy.ops.mesh.primitive_cube_add(
            size=(2.5, 1.5, 0.1),
            location=(8, y, 0.05)
        )
        arrow = bpy.context.active_object
        arrow.name = f"Parking_Arrow_{row}"
        
        amat = bpy.data.materials.new(name="Arrow_Mat")
        amat.use_nodes = True
        lbsdf = amat.node_tree.nodes.get("Principled BSDF")
        if lbsdf:
            lbsdf.inputs['Base Color'].default_value = (1.0, 1.0, 1.0, 1.0)
            lbsdf.inputs['Roughness'].default_value = 0.2
        arrow.data.materials.append(amat)
    
    return parking

def create_disabled_parking():
    """Create disabled parking spaces near terminal"""
    # 2 disabled spots near terminal entrance
    for i, x_pos in enumerate([-4, 4]):
        bpy.ops.mesh.primitive_cube_add(
            size=1,
            location=(x_pos, 1.5, 0.01)
        )
        spot = bpy.context.active_object
        spot.name = f"Disabled_Parking_{i+1}"
        spot.scale = (2.5, 5.0, 0.05)
        
        # Blue disabled sign placeholder
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.5,
            depth=0.3,
            location=(x_pos, 1.5, 0.4)
        )
        sign = bpy.context.active_object
        sign.name = f"Disabled_Sign_{i+1}"
        sign.scale = (1.0, 0.6, 0.3)
        
        dmat = bpy.data.materials.new(name="Disabled_Mat")
        dmat.use_nodes = True
        bsdf = dmat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs['Base Color'].default_value = (0.0, 0.0, 0.8, 1.0)  # blue
            bsdf.inputs['Roughness'].default_value = 0.3
        sign.data.materials.append(dmat)
    
    return True