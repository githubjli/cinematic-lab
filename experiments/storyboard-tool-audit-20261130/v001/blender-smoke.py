"""Small CPU-only scene test; no existing user project is opened or modified."""
import bpy
import json
from pathlib import Path
from mathutils import Vector

HERE = Path(__file__).resolve().parent
OUT = HERE / 'outputs'
OUT.mkdir(exist_ok=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
bpy.ops.mesh.primitive_cube_add(size=1.5, location=(0, 0, 0.75))
cube = bpy.context.object
mat = bpy.data.materials.new('Neutral clay')
mat.diffuse_color = (0.34, 0.48, 0.65, 1)
cube.data.materials.append(mat)
bpy.ops.mesh.primitive_plane_add(size=200)
bpy.ops.object.camera_add(location=(4, -5, 3.4))
camera = bpy.context.object
camera.rotation_euler = (Vector((0, 0, 0.6)) - camera.location).to_track_quat('-Z', 'Y').to_euler()
bpy.context.scene.camera = camera
bpy.ops.object.light_add(type='AREA', location=(1, -3, 5))
bpy.context.object.data.energy = 500
bpy.context.object.data.shape = 'DISK'
bpy.context.object.data.size = 4
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 4
scene.cycles.use_denoising = False
scene.render.resolution_x = 384
scene.render.resolution_y = 216
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = str(OUT/'blender-clay-smoke.png')
scene.render.fps = 24
if scene.sequence_editor is None:
    scene.sequence_editor_create()
grease_pencil = bpy.data.grease_pencils.new('Readiness check')
grease_obj = bpy.data.objects.new('Readiness GP', grease_pencil)
scene.collection.objects.link(grease_obj)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'blender-clay-smoke.blend'))
bpy.ops.render.render(write_still=True)
(HERE/'blender-result.json').write_text(json.dumps({
    'version':bpy.app.version_string,'factory_startup':True,'engine':'CYCLES','device':'CPU',
    'render_size':[384,216],'samples':4,'grease_pencil_datablock_created':True,
    'sequence_editor_created':scene.sequence_editor is not None,
    'scope':'startup, Python scene, Grease Pencil datablock, VSE datablock, save and single-frame CPU render; no GUI drawing or animatic editing tested'
},ensure_ascii=False,indent=2),encoding='utf-8')
