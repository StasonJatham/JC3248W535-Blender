import bpy as b, math
from mathutils import Matrix,Vector
from pathlib import Path
out=Path(__file__).resolve().parent
s=b.context.scene
b.context.preferences.filepaths.save_version=0
s.render.resolution_x=1200
s.render.resolution_y=820
s.render.resolution_percentage=100
s.render.film_transparent=False
s.cycles.samples=6
s.world.color=(.55,.59,.65)
def mat(name,c):
 a=b.data.materials.new(name)
 a.diffuse_color=(*c,1)
 if not a.use_nodes:a.use_nodes=True
 a.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*c,1)
 return a
abs=mat('PETG Weiß',(.89,.89,.89))
wp=abs
ivory=mat('Kalkweiß',(.79,.74,.66))
oak=mat('Zarge • Eiche',(.53,.32,.16))
line=mat('Dunkelgrau',(.018,.021,.028))
def group(name):
 g=b.data.collections.new(name)
 s.collection.children.link(g)
 return g
def put(o,g,m):
 for c in list(o.users_collection):c.objects.unlink(o)
 g.objects.link(o)
 o.data.materials.clear()
 o.data.materials.append(m)
 return o
def cube(n,p,d,c,r=0):
 b.ops.mesh.primitive_cube_add(size=1,location=p)
 o=b.context.object
 o.name=n
 o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if r:
  f=o.modifiers.new('Kanten','BEVEL');f.width=r;f.segments=4
 return put(o,env,c)
def stl(name,m):
 b.ops.wm.stl_import(filepath=str(out/(name+'.stl')))
 return put(b.context.object,parts,m)
disp=[o for o in s.objects if o.type=='MESH']
for o in disp:
 o.matrix_world=Matrix.Translation((0,0,37)) @ Matrix.Rotation(math.pi,4,'Y') @ o.matrix_world
env=group('09  Wand und Zarge • Beispiel')
parts=group('08  Wandhalter • zwei Druckteile')
a=stl('Wandplatte',wp);a.rotation_euler=(0,0,0)
c=stl('Traeger',abs);c.rotation_euler.x=math.pi;c.location.z=38.6
panel=cube('Wand',(-50,0,-13),(420,500,26),ivory)
b.ops.mesh.primitive_cylinder_add(vertices=64,radius=4.5,depth=65,location=(-34.45,4.8,0))
hole=b.context.object
mod=panel.modifiers.new('Kabeldurchgang','BOOLEAN');mod.object=hole;mod.operation='DIFFERENCE'
b.context.view_layer.objects.active=panel
b.ops.object.modifier_apply(modifier=mod.name);b.data.objects.remove(hole,do_unlink=True)
b.ops.mesh.primitive_cylinder_add(vertices=48,radius=1.9,depth=39,location=(-34.45,4.8,-10))
wire=put(b.context.object,env,line)
plug=cube('USB-C • Beispiel',(-34.45,4.8,16.9),(7,12,16.5),line,1.8)
cube('Türrahmen',(44.05,0,10),(62,490,20),oak,1.2)
cube('Fuge',(77,0,5),(4,480,10),line)
cube('Türblatt',(152,0,7),(146,490,14),oak)
for o in s.objects:
 if o.type=='LIGHT':o.hide_render=True
def aim(o,pos,target):
 o.location=pos
 z=(Vector(pos)-Vector(target)).normalized()
 x=Vector((0,1,0)).cross(z).normalized()
 o.rotation_euler=Matrix((x,z.cross(x),z)).transposed().to_euler()
for pos,power,size in [((-80,130,130),310000,100),((140,35,90),170000,85),((0,-80,140),90000,120),((10,20,-90),110000,85)]:
 l=b.data.lights.new('Softbox','AREA');l.energy=power;l.size=size
 o=b.data.objects.new('Softbox',l);parts.objects.link(o);aim(o,pos,(0,0,20))
cam=b.data.cameras.new('Einbau')
cam.type='ORTHO'
s.camera=b.data.objects.new('Einbau',cam);parts.objects.link(s.camera)
def view(name,pos,target,width):
 aim(s.camera,pos,target);cam.ortho_scale=width
 if name=='Montiert':
  for area in b.context.screen.areas:
   if area.type=='VIEW_3D':
    v=area.spaces.active.region_3d
    v.view_rotation=s.camera.rotation_euler.to_quaternion()
    v.view_location=target
    v.view_distance=148
  s.render.filepath='//Montiert.png'
  b.ops.wm.save_as_mainfile(filepath=str(out/'Halter.blend'),relative_remap=False)
 s.render.filepath=str(out/(name+'.png'))
 b.ops.render.render(write_still=True)
# Mark only the removable webs for the instructions.
mark=mat('Entfernen • orange',(.95,.16,.012))
c.data.materials.append(mark)
for f in c.data.polygons:
 x,y,z=f.center
 if x>47 and 7.7<math.fabs(y)<8.3 and 3.5<z<6.2:f.material_index=1
env.hide_render=True
a.hide_render=True
for o in disp:o.hide_render=True
s.render.film_transparent=True
view('Stege',(147,18,-28),(48,0,31),67)
# Remove the two print aids for the installed view.
for y in (-8,8):
 b.ops.mesh.primitive_cube_add(size=1,location=(48.45,y,33.8))
 tool=b.context.object
 tool.dimensions=(5,1.3,2.4)
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mod=c.modifiers.new('Steg entfernen','BOOLEAN')
 mod.object=tool
 mod.operation='DIFFERENCE'
 b.context.view_layer.objects.active=c
 b.ops.object.modifier_apply(modifier=mod.name)
 b.data.objects.remove(tool,do_unlink=True)
assert len(c.data.polygons)>9000
for f in c.data.polygons:f.material_index=0
for o in disp:o.hide_render=False
orig=[o.matrix_world.copy() for o in disp]
for name,angle,dx in [('Einschieben',14,20),('Einhaken',14,0),('Eingerastet',0,0)]:
 pivot=Vector((-47.25,0,32))
 motion=Matrix.Translation((dx,0,0)) @ Matrix.Translation(pivot) @ Matrix.Rotation(math.radians(angle),4,'Y') @ Matrix.Translation(-pivot)
 for o,base in zip(disp,orig):o.matrix_world=motion @ base
 view(name,(-53,96,-158),(5,0,18),158)
view('Sicherung',(-15,30,-100),(44,0,29),52)
a.hide_render=False
env.hide_render=False
s.render.film_transparent=False
for o in s.objects:
 if o.type=='MESH' and not o.parent:o.matrix_world=Matrix.Rotation(math.pi,4,'Z') @ o.matrix_world
b.context.view_layer.update()
s.cycles.samples=24
view('Montiert',(-94,65,194),(0,0,17),164)
s.cycles.samples=10
view('Profil',(180,295,75),(0,0,14),144)
c.hide_render=True
for o in disp:o.hide_render=True
view('Platte',(15,28,185),(20,0,8),122)
env.hide_render=True
s.render.film_transparent=True
c.hide_render=False
for o in disp:o.hide_render=False;o.location.z+=45
c.location.z+=96
view('Explosionsansicht',(-210,100,227),(0,0,65),252)
for o in disp:o.hide_render=True
a.hide_render=True
view('Innenseite',(-95,78,-50),(0,0,116),157)
