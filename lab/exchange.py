"""Deliver individual STEP for custom and printed parts, individual STL and planar CNC outlines."""
from device import *
import csv
p=assembly();blank=assembly(blank=True);d=CAD/'parts';d.mkdir(exist_ok=True)
# Drawings are in assembly coordinates. Z-range 0 for planar projections only.
metal='U01 U10 U20 U30 U50 U51 U60 U62 P02 P04 P04s P05 P05s P60 P80 J01 J03 J04 J07 J08 T01 T02 K2 H0 D03 F12R F12B0 Fcap Fdog0 Fbar Fgrip Fbush0 J05 Jpin1 Jpin2 Jpin3 W01 W02 Wpost0 Qstop0 Q03 Qguide0 A06'.split()
for n in metal+[k for k,v in p.meta.items() if v['plate']]:
 s=p.o[n]
 s.exportStep(str(d/(n+'.step')))
 if p.meta[n]['plate']:
    f=d/(n+'.stl')
    plateorient(blank.o[n],p.meta[n]['side']).exportStl(str(f),.024,.13,relative=False)
    checkmesh(f)
 if n in ['U01','U50','U51','T01','T02']:
    face=max([a for a in s.Faces() if a.geomType()=='PLANE' and abs(a.normalAt().z)>.99],key=lambda a:a.Center().z)
    cq.exporters.exportDXF(cq.Workplane('XY').newObject([mv(face,z=-face.Center().z)]),str(d/(n+'.dxf')))
a=cq.importers.importStep(str(CAD/'Witness_R12.step')).val()
sums=sum(s.Volume() for s in frames(p,unlock=0).values())
ret=dict(count=len(a.Solids()),valid=a.isValid(),read_volume=a.Volume(),source_volume=sums,bounds=bb(a),sha256=sha(CAD/'Witness_R12.step'))
assert ret['count']==len(p.o) and ret['valid'] and abs(ret['read_volume']-sums)<.1
save(OUT/'exchange.json',ret);print(ret)
