from device import *
p=assembly(blank=True); checkplate(p);rig(p)
x=Parts();folder=CAD/'coupons';folder.mkdir(exist_ok=True)
for n,m in p.meta.items():
 if m['plate'] in ('L','M','Q'):
    s=p.o[n]
    s.exportStep(str(folder/(n+'.step')))
    f=folder/(n+'.stl')
    plateorient(s,m['side']).exportStl(str(f),.024,.13,relative=False)
    checkmesh(f)
    if n in ['Q01','Q02','L02']:x.put(n,s)
for n in ('QS0','QS1','Qguide0','Qguide1','Qfix0','Qfix1'):
 x.put(n,p.o[n],part=p.meta[n]['part'])
x.put('testPin',rod(-43,-105,-6,2,36,1),part='reference, held in test stand')
x.step('Read_test')
runs=[]
for dz in (0,2,4,5.4,6,8):
 o=x.o.copy()
 o.update(testPin=mv(o['testPin'],z=-dz),Q01=mv(o['Q01'],y=-dz))
 for j,a in enumerate((-51,-29)):o['QS'+str(j)]=tube12(a,-131,-29,5,18-dz,3.4,1)
 runs.append([dz,collide(o)])
save(OUT/'read_rig.json',runs)
assert all(not x[1]['overlap'] for x in runs),runs
for f in ['Read_test','Sector_test']:
 a=cq.importers.importStep(str(CAD/(f+'.step'))).val()
 print(f,len(a.Solids()),a.isValid())
 assert a.isValid() and len(a.Solids())==len(json.loads((OUT/(f+'.json')).read_bytes()))
save(OUT/'rigmesh.json',{n:mesh(s) for n,s in {**x.o,**{n:p.o[n] for n in p.o if n.startswith('M')}}.items()})
