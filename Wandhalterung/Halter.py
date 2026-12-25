"""FreeCAD. construction x right viewed from rear, exports mirrored to front, y up, z from wall to front, mm."""
import FreeCAD as A, Part as P, MeshPart
from pathlib import Path
import math
V=A.Vector
w,h,t=94.5,62,12
depth,lip,wall,clearance=38.6,1.6,2.0,.4
glass=depth-lip
back=glass-t
pitch=30
hole, head, seat = 4.2, 8.6, 2.2  # flache Kopfauflage, ab Wand
usb_x,usb_y=34.45,4.8
# Nominal cable centre from left trim, based on the ruler photo.
distance=47.5
trim=20
edge=usb_x-distance
step_x=-6.05  # retain the V3.1 mounting pattern
relief=.5
post_x=step_x+5.9
axis=(post_x+18.5)/2
button=22

# Design checks
def check(a,b,d):
    assert all(o.isValid() and len(o.Solids)==1 for o in (a,b,d))
    assert a.BoundBox.ZMin>=-1e-5 and abs(b.BoundBox.ZMax-depth)<1e-4
    for p,q in [(a,b),(a,d),(b,d)]:
        overlap=p.common(q)
        collision=overlap.Volume
        if collision>.0001: print([i.BoundBox for i in overlap.Solids])
        assert collision<.001,collision
    for y in (-pitch/2,pitch/2):
        assert a.common(P.makeCylinder(hole/2-.01,15,V(axis,y,0))).Volume<.001
        assert a.common(P.makeCylinder(head/2-.01,25,V(axis,y,seat))).Volume<.001
        disk=P.makeCylinder(3.2,seat,V(axis,y,0))
        assert abs(a.common(disk).Volume-math.pi*(3.2**2-(hole/2)**2)*seat)<.001
    for x in (post_x,18.5):
        for y in (-14,14):
            assert a.isInside(V(x,y,back-.4),1e-6,False)
    for o in (a,b):
        assert o.common(rect(usb_x,usb_y,16,21,-1,back)).Volume<.001
    trim_box=rect(edge-40,0,80,100,-1,trim)
    assert a.common(trim_box).Volume<.001 and a.distToShape(trim_box)[0]<1e-5
    assert abs(b.distToShape(trim_box)[0]-relief)<1e-5
    assert d.distToShape(trim_box)[0]>4.99
    for y in (-26,0,26):
        for z in (2.1,14.9):
            assert a.isInside(V(edge+.001,y,z),1e-6,False)
    for y in (-15,15):
        assert a.common(P.makeCylinder(4,30,V(axis,y,2.21))).Volume<.001
    for distance_mm in (43,47.5,48):
        assert a.common(P.makeCylinder(4.5,6,V(edge+distance_mm,usb_y,-1))).Volume<.001
    print("contact",a.distToShape(trim_box)[0],"carrier gap",b.distToShape(trim_box)[0],"screw datum",axis-edge)
    assert abs(back-25)<.001
    print(b.BoundBox,b.optimalBoundingBox())
    assert abs(b.optimalBoundingBox().XLength-99.3)<.001
    print("V",a.Volume,b.Volume,"screws x",axis, "trim overlap",49.65+edge)
    assert a.Volume+b.Volume<46000
    assert 31.05-30.15>.8 and 27.95-26.35>1.3
def rect(x,y,L,H,z,Z,r=0):
    box=P.makeBox(L,H,Z-z,V(x-L/2,y-H/2,z))
    if r:box=box.makeFillet(r,[e for e in box.Edges if e.BoundBox.ZLength>Z-z-.001])
    return box
def yz(x,X,pts):
    v=[V(x,y,z) for y,z in pts]
    return P.Face(P.makePolygon(v+[v[0]])).extrude(V(X-x,0,0))
def symmetric(s):
    return [s,s.mirror(V(),V(0,1,0))]
def makewall():
    a=rect((step_x+47.2)/2,0,47.2-step_x,62,0,3.2,3.8)
    # Flat 55 mm datum against trim. Bottom chamfer clears the wall joint.
    stop=yz(-27.5,27.5,[(edge+2,0),(step_x+1,0),(step_x+1,3.2),
        (edge+3,3.2),(edge+3,15),(edge,15),(edge,2)])
    stop.rotate(V(),V(0,0,1),-90)
    a=a.fuse(stop)
    for y in [-pitch/2,pitch/2]:
        a=a.cut(P.makeCylinder(hole/2,5,V(axis,y,-1))).cut(P.makeCylinder(head/2,2,V(axis,y,seat)))
    for tool in symmetric(rect(21,31,43,13,-1,10,1.8)):
        a=a.cut(tool)
    a=a.cut(rect(usb_x,usb_y,19,25,-1,5,3))
    for x in (post_x,18.5):
        for y in (-14,14):
            a=a.fuse(P.makeCone(4.4,3.8,back-3.3,V(x,y,3.1)))

    beam=rect(19,28.95,44,2,0,7.6)
    beam=beam.fuse(rect(-1.6,28.95,4.8,4,0,7.6,1.1))
    beam=beam.fuse(rect(button,31.25,12,7.5,0,7.6,1.4))
    # hook lead-in. small flat land carries axial load
    beam=beam.fuse(yz(31,40,[(29.6,5),(29.95,5),(30.45,5.5),(31.05,5.5),(31.05,6.1),(29.6,7.55)]))
    for item in symmetric(beam)+symmetric(rect(button,25,9,2.7,0,4,.65)):
        a=a.fuse(item)
    a=a.removeSplitter()
    # generous radius at the concave root in the layer plane
    roots=[e for e in a.Edges if e.BoundBox.ZLength>7 and abs(e.CenterOfMass.x-.8)<.05 and abs(abs(e.CenterOfMass.y)-27.95)<.05]
    print("roots",len(roots))
    assert len(roots)==2
    a=a.makeFillet(.85,roots)
    return a
def carrier():
    W,H=w+2*clearance,h+2*clearance
    b=rect(0,0,W+2*wall,H+2*wall,.4,depth,6.4)
    b=b.cut(rect(0,0,W,H,-1,glass,4.4)).cut(rect(0,0,89,56,glass-.1,depth+1,3))
    for tool in symmetric(rect(button,33,13.4,9,-1,9)):
        b=b.cut(tool)
    b=b.cut(rect(edge+relief-50,0,100,100,-1,trim+relief))
    # release catches, mirrored top and bottom
    for part in symmetric(yz(30,41,[(31.6,2),(31.4,2),(30.15,3.4),(30.15,4.85),(30.7,4.85),(31.4,5.55),(31.6,5.55)])):
        b=b.fuse(part)
    # Relief in the exposed short side. Elastic bridge runs across the layers in XY.
    slit=rect(0,0,49,2.4,0,5,1.1)
    slit.rotate(V(),V(1,1,1),120)
    slit.translate(V(-51,0,33.8))
    b=b.cut(slit)
    # 1.6 mm spring section, scalloped outer face provides purchase for release
    thin=rect(-51,0,3.0+0.5,46,21,32.9,1.6)
    b=b.cut(thin)
    def rail(length,tip,z,side):
        q=yz(-length/2,length/2,[(47.95,z-3),(47.65,z-3),(tip,z-1.1),
            (tip,z),(tip+.90,z),(47.65,z+47.65-tip-.90),(47.95,z+47.65-tip-.90)])
        q.rotate(V(),V(0,0,1),-90*side)
        return q
    global sprung, fixed, free_shell
    fixed=rail(29,46.05,31.4,1)
    sprung=rail(10,46.30,31.6,-1)
    free_shell=b.fuse(fixed)
    b=free_shell.fuse(sprung)
    # Two accessible sacrificial PETG webs divide the bridge into 16 mm spans.
    for y in (-8,8):
        b=b.fuse(rect(-48.45,y,1.5,.5,32.3,35.2))
    b=b.removeSplitter()
    rim=[e for e in b.Edges if abs(e.CenterOfMass.z-depth)<.001]
    return b.makeFillet(.65,rim)
a=makewall()
b=carrier()
d=P.read('Display.step')
d.translate(V(0,0,glass-5))
check(a,b,d)
for dx in (-.29,.29):
    trial=d.copy();trial.translate(V(dx,0,0));assert trial.common(b).Volume<.001
# Check retention on axial removal, and the tilt path with the spring manually released.
for fastener in (fixed,sprung):
    shifted=d.copy()
    shifted.translate(V(0,0,-1.2))
    assert shifted.common(fastener).Volume>2
released=sprung.copy()
released.translate(V(-1.3,0,0))
for angle,offset,drop in [(14,-20,-i) for i in range(40,-1,-2)]+[(14,-i,0) for i in range(20,1,-1)]+[(14,-1.4,0),(14,-.7,0)]+[(i/2,0,0) for i in range(28,-1,-1)]:
    test=d.copy()
    test.rotate(V(47.25,0,32),V(0,1,0),-angle)
    test.translate(V(offset,0,drop))
    assert test.common(released).Volume < .001
    hit=test.common(free_shell)
    print('tilt',angle,offset,drop,hit.Volume,[u.BoundBox for u in hit.Solids][:2])
    assert hit.Volume<.001
# The correct front view has USB on the left. Flip every CAD body together.
a,b,d=[q.mirror(V(),V(1,0,0)) for q in (a,b,d)]
for part in (a,b):
    assert part.common(rect(-usb_x,usb_y,16,21,-1,back)).Volume<.001
print('back',back,'volume',a.Volume,b.Volume)
def export(name,obj,flip=False):
    obj=obj.copy()
    if flip:
        obj.rotate(V(),V(1,0,0),180)
        obj.translate(V(0,0,depth))
    assert obj.isValid() and len(obj.Solids)==1 and abs(obj.BoundBox.ZMin)<.001
    obj.exportStep(name+'.step')
    mesh=MeshPart.meshFromShape(Shape=obj,LinearDeflection=.035,AngularDeflection=.12,Relative=False)
    assert mesh.isSolid()
    mesh.write(name+'.stl')
    print(name,obj.BoundBox)
export('Wandplatte',a)
export('Traeger',b,True)
assembly=P.makeCompound([a,b,d])
assembly.rotate(V(),V(0,0,1),180)
assembly.exportStep('Montage.step')
# Optional print of one complete pair of catches. Use the same bed faces as the full parts.
Path('Probe').mkdir(exist_ok=True)
export('Probe/Feder',a.common(rect(-20,29,60,15,-1,12)))
export('Probe/Raste',b.common(rect(-20,32,52,7,-1,40)),True)
