# Blender 5.3 - blender -b --factory-startup -P Modell.py
import bpy as b, math as m
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
b.context.preferences.filepaths.save_version=0
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=.001
s.unit_settings.length_unit='MILLIMETERS'
def group(name):
    global g
    g=b.data.collections.new(name)
    s.collection.children.link(g)
def mat(name,color,metal=0,rough=.4):
    a=b.data.materials.new(name)
    if not a.use_nodes: a.use_nodes=True
    p=a.node_tree.nodes.get('Principled BSDF')
    a.diffuse_color=(*color,1)
    p.inputs['Base Color'].default_value=a.diffuse_color
    p.inputs['Metallic'].default_value=metal
    p.inputs['Roughness'].default_value=rough
    return a
absblack=mat('ABS • Anthrazit',(.024,.028,.034),0,.38)
black=mat('Schwarz',(.004,.006,.009))
glass=mat('Glas',(.008,.011,.016),.32,.15)
lcd=mat('IPS • aus',(.018,.035,.057),.22,.19)
gold=mat('Messing',(.86,.43,.09),.88,.26)
steel=mat('Stahl',(.56,.58,.61),.83,.24)
ivory=mat('Polyamid',(.9,.82,.65))
pcb=mat('Lötstopplack',(.009,.013,.018))
def block(name,x,y,z,w,h,d,r=0,a=absblack):
    # z bezeichnet die Unterkante
    pts=[]
    for j,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for i in range(13 if r else 1):
            t=(j+i/12)*m.pi/2
            pt=(u*(w/2-r)+r*m.cos(t),v*(h/2-r)+r*m.sin(t))
            if not pts or min(m.dist(pt,pts[-1]),m.dist(pt,pts[0]))>1e-6:pts.append(pt)
    n=len(pts)
    mesh=b.data.meshes.new(name)
    mesh.from_pydata([(u,v,k) for k in (0,d) for u,v in pts],[],
        [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
    mesh.update()
    o=b.data.objects.new(name,mesh)
    g.objects.link(o)
    o.location=x,y,z
    mesh.materials.append(a)
    return o
def cyl(name,x,y,z,d,H,a):
    return block(name,x,y,z,d,d,H,d/2,a)
def cut(o,*args):
    tool=block('Werkzeug',*args)
    mod=o.modifiers.new('Ausschnitt','BOOLEAN')
    mod.object=tool
    mod.operation='DIFFERENCE'
    b.context.view_layer.objects.active=o
    b.ops.object.modifier_apply(modifier=mod.name)
    b.data.objects.remove(tool,do_unlink=True)
    assert len(o.data.vertices)>0,o.name
def bevel(o,v=.07):
    mod=o.modifiers.new('Kanten','BEVEL')
    mod.width=v
    mod.segments=4
    mod.harden_normals=True
    mod.use_clamp_overlap=False
    return o
import json,bmesh
def cad(name):
    v,f=json.loads((out/(name+'.json')).read_text())
    mesh=b.data.meshes.new(name)
    mesh.from_pydata(v,[],f)
    mesh.update()
    o=b.data.objects.new(name,mesh)
    g.objects.link(o)
    mesh.materials.append(absblack)
    return o
group('01  STEP • Gehäuse')
base=cad('Rahmen')
for material in [glass,lcd,gold]: base.data.materials.append(material)
for p in base.data.polygons:
    x,y,z=p.center
    if abs(z)<.00001:p.material_index=1
    elif abs(z-.1)<.00001 and abs(p.normal.z)>.99:p.material_index=2
    elif (abs(x)-42.15)**2+(abs(y)-26.15)**2<1.86**2 and z>5.01 and z<9.999:p.material_index=3
# Messingkragen bündig um die STEP-Bohrung
group('02  Montage')
for x in (-42.15,42.15):
    for y in (-26.15,26.15):
        ring=cyl('Einsatz',x,y,10,3.55,.025,gold)
        cut(ring,x,y,9.9,2.52,2.52,.4,1.26)
        bevel(ring,.009)
        for j in range(20):
            t=m.pi*j/10
            o=block('Rändelung',x+1.55*m.cos(t),y+1.55*m.sin(t),10.025,.23,.09,.019,.04,gold)
            o.rotation_euler.z=t
group('03  Rückdeckel')
lid=cad('Deckel')
screws=[(x,y) for x in (-25.3,29.45) for y in (-20.8,20.2)]
for x,y in screws:
    cut(lid,x,y,10,2.35,2.35,3,1.175)
    cut(lid,x,y,11.15,3.9,3.9,1,1.95)
for x,y,w,h,r in [(34.45,-.4,5.25,22.4,.95),(-29.65,-24,7.1,3.85,.56),(-18.4,-23.9,8.6,4.25,.65),(4,-23.9,16.3,4.6,.8),(21.8,-23.6,6.1,4.2,.65),(22.55,23.3,5.6,4.45,.65),(30.4,24.2,2.1,2.1,1.05),(-34.55,-17.9,6.5,3,.9)]:
    cut(lid,x,y,10,w,h,4,r)

group('04  Deckelschrauben')
for x,y in screws:
    head=cyl('Kreuzschlitz',x,y,11.15,3.65,.85,steel)
    for w,h in [(2.55,.62),(.62,2.55)]:cut(head,x,y,11.47,w,h,1,.1)
    bevel(head,.09)
    cyl('Schaft',x,y,7.15,2,4,steel)
    sleeve=cyl('Distanzhülse',x,y,6.6,3.7,4.2,gold)
    cut(sleeve,x,y,7.10,2.05,2.05,4,1.025)
group('05  Platine • vereinfacht')
block('PCB',0,0,5,77.5,53,1.6,5,pcb)
bevel(block('ESP32-S3',-23,0,6.6,18,16,2.3,.5,steel))
block('Flex',10,0,6.61,14,20,.14,.1,gold)
for i in range(40):block('Leiterbahn',10,-9.75+i*.5,6.75,14,.18,.025,0,black)
block('FPC',3,0,6.6,4,23,1,.2,ivory)
group('06  Anschlüsse und Taster')
sd=block('microSD',-8.5,21.25,6.6,15,14.4,2.35,.2,steel)
cut(sd,-8.5,23,7,12.4,12,1.55)
bevel(sd)
usb=block('USB-C',34.45,4.8,6.6,3.3,9,5.15,1.6,steel)
cut(usb,34.45,4.8,7,2.8,8.5,6,1.4)
bevel(usb,.055)
block('USB-C • Zunge',34.45,4.8,7,.65,6.6,4,.3,black)
for i in range(12):
    for x in (34.11,34.79):block('USB Kontakt',x,2.05+i*.5,8,.04,.22,2.6,0,gold)
def port(name,x,y,n,p=1.25,vertical=False):
    w=(n-1)*p+3.1
    def shape(w,h):return (h,w) if vertical else (w,h)
    o=block(name,x,y,6.6,*shape(w,3.35),5,.23,ivory)
    cut(o,x,y,8,*shape(w-1,2.5),4,.12)
    cut(o,x+(1.6 if vertical else 0),y+(0 if vertical else 1.6),10.75,*shape(w-2,.9),1)
    bevel(o,.055)
    for i in range(n):
        v=(i-(n-1)/2)*p
        bevel(block(name+' • Pin',x+(.36 if vertical else v),y+(v if vertical else -.36),8,.32,.32,2.95,0,gold),.045)
port('P1 POWER',34.45,-5.5,4,vertical=True)
port('P2 IO',4,-23.9,8)
port('P3',-18.4,-23.9,4)
port('P4 HC',-29.65,-24,4,1)
port('SPEAK',21.8,-23.6,2)
port('BAT',22.55,23.3,2)
for x,y,name in [(-36.1,-17.9,'RESET'),(-33,-17.9,'BOOT'),(30.4,24.2,'POWER')]:
    block(name+' Sockel',x,y,6.6,3,3.6,2.4,.2,steel)
    bevel(cyl(name,x,y,9,1.75,1.65,black))
b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
zs=[]
for obj in s.objects:
    e=obj.evaluated_get(dg)
    bm=bmesh.new()
    bm.from_mesh(e.data)
    assert bm.verts and all(edge.is_manifold for edge in bm.edges), obj.name
    zs.extend((e.matrix_world @ v.co).z for v in bm.verts)
    bm.free()
assert abs(max(zs)-min(zs)-12.00)<.001
assert abs(base.dimensions.x-94.5)<.001 and abs(base.dimensions.y-62)<.001
for x in (-42.15,42.15):
    for y in (-26.15,26.15):
        hit,pt,*_=s.ray_cast(dg,(x,y,20),(0,0,-1))
        assert hit and abs(pt.z-5.24892)<.001
for x,y in [(34.45,4.8),(34.45,-5.5),(-29.65,-24),(-18.4,-23.9),(4,-23.9),(21.8,-23.6),(22.55,23.3),(30.4,24.2),(-36.1,-17.9),(-33,-17.9),*screws]:
    hit,pt,_,_,obj,_=s.ray_cast(dg,(x,y,20),(0,0,-1))
    print(x,y,obj.name,pt.z,flush=True)
    assert hit and obj not in (base,lid)
hit,pt,_,_,obj,_=s.ray_cast(dg,(-8.5,35,7.8),(0,-1,0))
assert hit and obj.name=='microSD' and pt.y<20
print('Geprüft:',len(s.objects),'Objekte',min(zs),max(zs))
group('07  Studio')
s.world=b.data.worlds.new('Studio')
s.world.color=(.5,.55,.63)
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.use_denoising=True
s.render.film_transparent=True
s.render.resolution_x=1680
s.render.resolution_y=1200
s.render.resolution_percentage=100
def aim(o,pos):
    o.location=pos
    o.rotation_euler=(Vector((0,0,6))-o.location).to_track_quat('-Z','Y').to_euler()
for i,pos in enumerate([(-60,45,95),(80,-60,50),(20,60,-100),(-80,-40,-65)]):
    l=b.data.lights.new('Softbox','AREA')
    l.energy=[190000,95000,105000,35000][i]
    l.size=85
    l.shape='RECTANGLE'
    l.size_y=38
    o=b.data.objects.new('Softbox',l)
    g.objects.link(o)
    aim(o,pos)
for name,pos in [('Rueckseite',(32,54,160)),('Front',(-34,43,-155)),('Oben',(0,149,79)),('Anschluesse',(0,0,160))]:
    cam=b.data.cameras.new(name)
    cam.type='ORTHO'
    cam.ortho_scale=122
    s.camera=b.data.objects.new(name,cam)
    g.objects.link(s.camera)
    aim(s.camera,pos)
    # Obere Kante im Bild oben halten
    z=(Vector(pos)-Vector((0,0,6))).normalized()
    x=Vector((0,1,0)).cross(z).normalized()
    from mathutils import Matrix
    s.camera.rotation_euler=Matrix((x,z.cross(x),z)).transposed().to_euler()
    s.render.filepath='//../images/'+name+'.png'
    if name=='Rueckseite':
        for area in b.context.screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.region_3d.view_distance=138
                space.region_3d.view_location=(0,0,6)
                space.region_3d.view_rotation=s.camera.rotation_euler.to_quaternion()
                space.region_3d.view_perspective='ORTHO'
                space.overlay.show_overlays=False
                space.shading.color_type='MATERIAL'
                space.shading.show_cavity=True
        b.context.view_layer.objects.active=lid
        b.data.texts.new('Dimensions.md').write((out.parent/'Dimensions.md').read_text(encoding='utf-8'))
        b.ops.wm.save_as_mainfile(filepath=str(out.parent/'models/JC3248W535.blend'),relative_remap=False)
    s.render.filepath=str(out.parent/'images'/(name+'.png'))
    b.ops.render.render(write_still=True)
