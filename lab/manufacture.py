"""Slicer inputs are volume-identical copies of the plate meshes. No hardware output."""
from device import *
import numpy as np
from xml.etree import ElementTree as ET
from zipfile import ZipFile,ZIP_DEFLATED
def three(k,m):
    f=PL/(k+'.stl');b=f.read_bytes()
    v=np.frombuffer(b,offset=84,dtype=[('n','<f4',3),('v','<f4',(3,3)),('attr','<u2')])['v']
    mid=v[:,:,:2].mean(axis=1)
    xml=['<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>']
    total=0;assignment=np.zeros(len(v))
    # Center the relative layout on a 256 square bed in the model coordinate system.
    dx,dy=128-m['box'][3]/2,128-m['box'][4]/2
    for i,(n,(x,y,w,d,h)) in enumerate(m['layout'].items(),1):
        keep=(mid[:,0]>x-.05)&(mid[:,0]<x+w+.05)&(mid[:,1]>y-.05)&(mid[:,1]<y+d+.05)
        assignment+=keep;pts=v[keep].reshape(-1,3)
        coords,ids=np.unique(pts,axis=0,return_inverse=True)
        xml.append(f'<object id="{i}" type="model" name="{n}"><mesh><vertices>')
        xml.extend(f'<vertex x="{x+dx:.7f}" y="{y+dy:.7f}" z="{max(z,0):.7f}"/>' for x,y,z in coords.astype(float))
        xml.append('</vertices><triangles>')
        xml.extend(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in ids.reshape(-1,3))
        xml.append('</triangles></mesh></object>');total+=len(pts)//3
    assert np.all(assignment==1)
    xml.append('</resources><build>'+''.join(f'<item objectid="{j}"/>' for j in range(1,i+1))+'</build></model>')
    path=PL/(k+'.3mf')
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',''.join(xml))
    vol=0.
    with ZipFile(path) as z:
        assert not z.testzip()
        for entry in z.namelist():ET.fromstring(z.read(entry))
        a=ET.fromstring(z.read('3D/3dmodel.model'))
        for obj in a.findall('.//{*}object'):
            P=np.array([[float(e.get(s)) for s in 'xyz'] for e in obj.findall('.//{*}vertex')])
            T=np.array([[int(e.get(s)) for s in ('v1','v2','v3')] for e in obj.findall('.//{*}triangle')])
            q=P[T];ed=collections.Counter((int(i),int(j)) for t in T for i,j in zip(t,t[[1,2,0]]))
            assert all(ed[b,a]==c==1 for (a,b),c in ed.items())
            V=np.sum(q[:,0]*np.cross(q[:,1],q[:,2]))/6
            assert V>0
            vol+=V
    assert abs(vol-m['volume'])<.005*m['volume']
    return dict(sha256=sha(path),mesh_volume=vol,faces=total,objects=i,offset=[dx,dy])
if __name__=='__main__':
 p=assembly(blank=True)
 e=extras()
 # E optional test adapter is retained for the three-channel regression. It is NOT part of Witness.
 for n,s in e.o.items():p.o[n]=s;p.meta[n]=e.meta[n]
 p.put('Z02',cut(box(0,104,0,45,0,7),*[h3(x,9,2.0+.1*i) for i,x in enumerate(range(10,100,20))],*[h3(x,27,8.2+.1*i) for i,x in enumerate(range(10,100,20))]),'base','Z')
 # exact cutaway from G01 to test the follower throat without making the wheel
 q=p.o['G01'].intersect(box(155,175,-15,47,-29,48))
 p.put('Z03',q,'base','Z',side='side')
 checkplate(p);rig(p)
 plates(p)
 save(OUT/'print_meta.json',p.meta)
 r={}
 for k,m in json.loads((OUT/'plates.json').read_bytes()).items():
    r[k]=three(k,m)
    print(k,r[k]['faces'],flush=True)
 save(OUT/'3mf.json',r)
