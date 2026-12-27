"""Flora 1A • units millimetres. W increases in +X. XY is the bench."""
import cadquery as cq
from pathlib import Path
import sys, json, math, itertools, hashlib,struct,collections
R=Path(__file__).resolve().parents[1]; OUT=R/'results'; CAD=R/'cad';PL=R/'plates'
for folder in (CAD, PL, OUT): folder.mkdir(exist_ok=True)
def save(f,x):f.write_text(json.dumps(x,indent=1,ensure_ascii=False),'utf8')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def box(l,r,b,t,z,h):return cq.Solid.makeBox(r-l,t-b,h,cq.Vector(l,b,z))
def rod(x,y,z,d,h,k=2):
    a=[0,0,0];a[k]=1
    return cq.Solid.makeCylinder(d/2,h,cq.Vector(x,y,z),cq.Vector(*a))
def mv(s,x=0,y=0,z=0):return s.translate(cq.Vector(x,y,z))
def cut(s,*q):return s.cut(*q).clean()
def union(s,*q):return s.fuse(*q).clean()
def slot(x,y,u,v,d,z=-120,h=320):
    return mv(cq.Workplane('XY').center((u+x)/2,(v+y)/2).slot2D(math.hypot(u-x,v-y)+d,d,math.degrees(math.atan2(v-y,u-x))).extrude(h).val(),z=z)
def h3(x,y,d=3.5):return rod(x,y,-250,d,450)
def Xhole(y,z,d):return rod(-200,y,z,d,460,0)
def Yhole(x,z,d):return rod(x,-160,z,d,350,1)
def around(s,axis,deg):
    a=[0,0,0];a[axis]=1
    return s.rotate((0,0,0),tuple(a),deg)
def bb(s):
    q=s.BoundingBox()
    return [round(getattr(q,p),6) for p in ('xmin','ymin','zmin','xmax','ymax','zmax')]
def plateorient(s,side):
    if side=='down':s=around(s,0,180)
    if side=='opposite':s=around(s,1,-90)
    if side=='side':s=around(s,1,90)
    if side=='front':s=around(s,0,-90)
    if side=='rear':s=around(s,0,90)
    l,b,z,u,v,t=bb(s)
    return mv(s,-l,-b,-z)
class Parts:
 def __init__(self):self.o={};self.meta={}
 def put(self,n,s,group='base',plate='',part='PETG',side='',fit=''):
    assert n not in self.o
    if not s.isValid() or len(s.Solids())!=1:raise ValueError((n,len(s.Solids()),s.isValid()))
    self.o[n]=s;self.meta[n]=dict(group=group,plate=plate,part=part,side=side,fit=fit,box=bb(s))
 def step(self,name):
    a=cq.Assembly(name=name)
    for n,s in self.o.items():a.add(s,name=n)
    a.export(str(CAD/(name+'.step')))
    save(OUT/(name+'.json'),self.meta)
 def checks(self):
    return collide(self.o)
def collide(o):
    hits=[];count=0;bounds={n:bb(s) for n,s in o.items()}
    for a,b in itertools.combinations(o,2):
        A,B=bounds[a],bounds[b]
        if any(min(A[i+3],B[i+3])-max(A[i],B[i])<1e-4 for i in range(3)):continue
        count+=1
        v=o[a].intersect(o[b]).Volume()
        if v>.0001:hits.append([a,b,round(v,5)])
    return dict(filtered=count,overlap=hits)
def mesh(s):
    v,t=s.tessellate(.065,.24)
    pts=[tuple(round(c,3) for c in k.toTuple()) for k in v]
    ids={k:i for i,k in enumerate(dict.fromkeys(pts))}
    return [list(ids),[[ids[pts[j]] for j in tri] for tri in t]]
def checkmesh(f):
    import numpy as np
    b=f.read_bytes();n=struct.unpack_from('<I',b,80)[0]
    assert len(b)==84+50*n
    a=np.frombuffer(b,offset=84,dtype=[('n','<f4',3),('v','<f4',(3,3)),('attr','<u2')])['v']
    e=collections.Counter((tuple(p),tuple(q)) for t in a for p,q in zip(t,t[[1,2,0]]))
    assert all(p!=q and k==1 and e[q,p]==1 for (p,q),k in e.items()),f.name
    return n
def plates(p,extra=False):
    layouts={}; groups=collections.defaultdict(list)
    for n,m in p.meta.items():
        if m['plate']:groups[m['plate']].append(n)
    for name,names in groups.items():
        x=y=h=0;shapes=[];layout={}
        for n in names:
            s=plateorient(p.o[n],p.meta[n]['side'])
            l,b,z,u,v,t=bb(s)
            if x+u>243:x=0;y+=h+5;h=0
            if u>243 or y+v>243:raise ValueError((name,n,x,y,u,v))
            shapes.append(mv(s,x,y));layout[n]=[round(i,4) for i in (x,y,u,v,t)]
            x+=u+5;h=max(h,v)
        q=cq.Compound.makeCompound(shapes)
        f=PL/(name+'.stl');q.exportStl(str(f),.024,.13,relative=False)
        layouts[name]=dict(sha256=sha(f),layout=layout,triangles=checkmesh(f),box=bb(q),volume=q.Volume())
        print('plate',name,len(names),bb(q),flush=True)
    if extra:layouts={**json.loads((OUT/'plates.json').read_text()),**layouts}
    save(OUT/'plates.json',layouts)
