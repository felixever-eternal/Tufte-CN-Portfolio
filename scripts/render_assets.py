"""Original parametric study images. Run with Blender, not ordinary Python.

blender --background --python scripts/render_assets.py -- --output images
SPDX-License-Identifier: Apache-2.0
"""
import argparse
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
parser = argparse.ArgumentParser()
parser.add_argument('--output', default='images')
parser.add_argument('--only', default='')
opts = parser.parse_args(args)
out = Path(opts.output).resolve()
out.mkdir(parents=True, exist_ok=True)

def material(name, color, roughness=.7, metallic=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Metallic'].default_value = metallic
    return mat

def cylinder(name, radius, depth, location, mat, vertices=96):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    bevel = obj.modifiers.new('Soft manufactured edges', 'BEVEL')
    bevel.width = .018
    bevel.segments = 3
    obj.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL')
    return obj

def setup():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.threads_mode = 'FIXED'
    scene.render.threads = 8
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1050
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.world.color = (.35, .35, .35)
    scene.view_settings.view_transform = 'AgX'
    paper = material('Uncoated ivory paper', (.83, .80, .72), .92)
    paper.node_tree.nodes.get('Principled BSDF').inputs['Subsurface Weight'].default_value = .10
    wood = material('Pale ash wood', (.38, .28, .16), .55)
    metal = material('Brushed aluminium', (.45, .45, .43), .38, .6)
    floor = material('Studio warm grey', (.63, .62, .59), .85)
    bpy.ops.mesh.primitive_plane_add(size=200)
    bpy.context.object.data.materials.append(floor)
    bpy.ops.object.camera_add()
    scene.camera = bpy.context.object
    scene.camera.data.type = 'ORTHO'
    scene.camera.data.lens = 50
    for location, power, size in [((2, -4, 7), 700, 5), ((-4, -1, 4), 420, 4), ((1, 4, 5), 650, 3)]:
        bpy.ops.object.light_add(type='AREA', location=location)
        light = bpy.context.object
        light.data.energy = power
        light.data.shape = 'DISK'
        light.data.size = size
        light.rotation_euler = (Vector((0,0,1.3))-light.location).to_track_quat('-Z','Y').to_euler()
    return paper, wood, metal

def shade(mat, exploded=0):
    n, folds = 128, 32
    vertices, faces = [], []
    for row, z in enumerate([1.03, 1.12, 2.34, 2.43]):
        for i in range(n):
            a = 2 * math.pi * i / n
            t = row / 3
            radius = 1.02 - .43*t + .055 * math.cos(folds*a)
            vertices.append((radius*math.cos(a), radius*math.sin(a), z+exploded))
    for row in range(3):
        for i in range(n):
            j=(i+1)%n
            faces.append((row*n+i,row*n+j,(row+1)*n+j,(row+1)*n+i))
    mesh=bpy.data.meshes.new('Folded paper surface')
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj=bpy.data.objects.new('32-fold lampshade',mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(mat)
    mod=obj.modifiers.new('Paper thickness','SOLIDIFY')
    mod.thickness=.009
    return obj

def lamp(paper,wood,metal, stage='complete'):
    cylinder('Base',.69,.14,(0,0,.08),wood)
    if stage=='base': return
    cylinder('Stem',.055,1.58,(0,0,.91),metal)
    cylinder('Lower mounting plate',.83,.035,(0,0,1.04),wood)
    if stage=='frame': return
    offset=.45 if stage=='exploded' else 0
    shade(paper,offset)
    cylinder('Upper ring',.59,.035,(0,0,2.44+offset),wood)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.19,location=(0,0,1.55))
    bulb=bpy.context.object
    glow=material('Warm bulb',(.95,.78,.46),.25)
    bsdf=glow.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Emission Color'].default_value=(1,.72,.32,1)
    bsdf.inputs['Emission Strength'].default_value=2
    bulb.data.materials.append(glow)
    bpy.ops.object.light_add(type='POINT', location=(0,0,1.6))
    bpy.context.object.data.energy=7
    bpy.context.object.data.color=(1,.79,.52)
    bpy.context.object.data.shadow_soft_size=.3

shots=[
    ('hero',(4,-6,3.3),(0,0,1.35),4.8,'complete'),
    ('front',(0,-7,2.4),(0,0,1.3),3.8,'complete'),
    ('side',(7,0,2.5),(0,0,1.3),3.8,'complete'),
    ('top',(3,-4,7),(0,0,1.3),3.8,'complete'),
    ('detail',(2.6,-4,3.3),(0,0,1.8),2.0,'complete'),
    ('base',(3,-5,3.6),(0,0,.1),2.7,'base'),
    ('frame',(3,-5,3.1),(0,0,1.0),3.5,'frame'),
    ('exploded',(4,-6,3.6),(0,0,1.55),4.4,'exploded'),
    ('fold',(3,-4,2.8),(.0,0,1.6),1.4,'complete'),
]
for name,location,target,scale,stage in shots:
    if opts.only and name not in opts.only.split(','): continue
    paper,wood,metal=setup()
    lamp(paper,wood,metal,stage)
    camera=bpy.context.scene.camera
    camera.location=location
    camera.rotation_euler=(Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.ortho_scale=scale
    bpy.context.scene.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
