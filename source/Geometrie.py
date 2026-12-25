import FreeCAD,Part,json
from pathlib import Path
here=Path(__file__).resolve().parent
print(FreeCAD.Version()[:3])
V=FreeCAD.Vector
o=Part.read(str(here.parent/'models/JC3248W535.step')).Solids[0]
o.rotate(V(),V(0,1,0),180)
o.translate(V(0,0,5))
wire=max((f for f in o.Faces if f.BoundBox.ZMin>11.99),key=lambda f:f.Area).OuterWire
def extrude(inset,z,d):
    w=wire.makeOffset2D(-inset)
    print(w.BoundBox)
    assert w.BoundBox.XLength<83
    w.translate(V(0,0,z-12))
    return Part.Face(w).extrude(V(0,0,d))
frame=o.cut(extrude(1.05,5,8)).cut(Part.makeBox(15.8,4,2.4,V(-16.4,27,6.65)))
lid=extrude(1.28,10.8,1.2)
for name,obj in [('Rahmen',frame),('Deckel',lid)]:
    assert obj.isValid() and len(obj.Solids)==1
    v,f=obj.tessellate(.006)
    print(name,len(v),len(f),obj.Volume)
    json.dump(([list(p) for p in v],f),open(here/(name+'.json'),'w'))
