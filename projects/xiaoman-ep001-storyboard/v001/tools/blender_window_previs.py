"""Spatial blocking only; excludes reflection and character animation claims."""
import bpy, math, json
from pathlib import Path
from mathutils import Vector
BASE=Path(__file__).resolve().parents[1]; OUT=BASE/'output/blender'; OUT.mkdir(parents=True,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(name,color):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); return m
grey=mat('Character grey',(.38,.42,.46)); cream=mat('Carrier beige',(.65,.53,.37)); dark=mat('Display coat',(.12,.14,.18)); blue=mat('Luggage',(.10,.18,.29)); floor=mat('Pavement',(.4,.4,.4))
def cube(name,loc,scale,material):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material); return o
cube('GROUND',(0,0,-.1),(7,6,.2),floor)
cube('WINDOW_SILL',(0,.08,.22),(5,.18,.44),grey)
for x in [-2.5,2.5]: cube('FRAME',(x,.08,1.6),(.10,.12,2.8),dark)
cube('FRAME_TOP',(0,.08,3),(5,.12,.1),dark)
# Window boundary y=0.08. Exterior person y=-0.9; display y=+0.9.
cube('COAT_INSIDE',(0,.9,1.65),(.7,.24,1.1),dark)
cube('DISPLAY_PLINTH',(0,.9,.4),(1,.7,.8),grey)
cube('XM_TORSO_OUTSIDE',(.35,-.9,1.05),(.42,.25,.75),grey)
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.16,location=(.35,-.9,1.62)); bpy.context.object.name='XM_HEAD'; bpy.context.object.data.materials.append(grey)
for x in [.24,.46]: cube('XM_LEG',(x,-.9,.37),(.13,.16,.7),grey)
cube('CARRIER_OUTSIDE',(.85,-.9,.25),(.35,.27,.43),cream)
cube('LUGGAGE_OUTSIDE',(-.15,-1.05,.19),(.55,.29,.34),blue)
cube('CUSHION_INSIDE',(.85,.7,.62),(.5,.35,.18),cream)
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.device='CPU'; scene.cycles.samples=8
scene.render.resolution_x=960; scene.render.resolution_y=540; scene.render.resolution_percentage=100
scene.world.color=(.35,.35,.35)
bpy.ops.object.light_add(type='AREA',location=(1,-3,5)); bpy.context.object.data.energy=800; bpy.context.object.data.shape='DISK'; bpy.context.object.data.size=5
bpy.ops.object.camera_add(location=(4,-5,3)); camera=bpy.context.object; camera.name='ExteriorCamera'; camera.rotation_euler=(Vector((0,0,1.2))-camera.location).to_track_quat('-Z','Y').to_euler(); camera.data.type='ORTHO'; camera.data.ortho_scale=5.5; scene.camera=camera
scene.render.filepath=str(OUT/'window-exterior-blocking.png'); bpy.ops.render.render(write_still=True)
camera.location=(3,-4,7); camera.rotation_euler=(Vector((0,0,.4))-camera.location).to_track_quat('-Z','Y').to_euler(); camera.data.ortho_scale=6
scene.render.filepath=str(OUT/'window-space-blocking.png'); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'window-spatial-blocking-v001.blend'))
(BASE/'source/blender-spatial-test.json').write_text(json.dumps({'version':bpy.app.version_string,'window_boundary_y':.08,'xm_y':-.9,'display_y':.9,'carrier_y':-.9,'claim':'空间分隔灰模；未含玻璃材质、倒影、绑定、动画和最终构图'},ensure_ascii=False,indent=2),encoding='utf-8')
