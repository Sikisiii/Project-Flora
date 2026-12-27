"""Coordinates in mm relative to R11. Explicit hardware except threads, preload and soft edges."""
from engine import *
def update(p,n,s):
 m=p.meta.pop(n);del p.o[n];p.put(n,s,m['group'],m['plate'],m['part'],m['side'])
def tube12(x,y,z,d,L,b,k=2):return cut(rod(x,y,z,d,L,k),rod(x,y,z,b,L,k))
def yz12(poly,x,L):return mv(cq.Workplane('YZ').polyline(poly).close().extrude(L).val(),x)
def proof(p):
 a=p.put
 # U40 front extension. Sliding wedge and two independent physical stops.
 changebase=cut(box(-132,195,-165,144,-88,6),*[h3(x,y,5.4) for x in (-108,108) for y in (-40,70)])
 broad=union(p.o['U40'],box(-68,-12,-138,-100,-45,10))
 holes=[(x,y) for x in [-51,-29] for y in [-156,-146]]
 broad=cut(broad,*[h3(x,-109,4.3) for x in (-59,-21)],*[h3(x,-134,3.4) for x in (-59,-21)],box(-43,-37,-121,-114.3,-47,15))
 update(p,'U40',broad)
 update(p,'U01',cut(changebase,*[h3(x,y,4.4) for x,y in holes],h3(-40,-117.5,4.4)))
 p.meta['U01']['part']='Al 327x309x6'
 update(p,'P01',rod(-43,-105,10,2,36,1));p.meta['P01']['part']='2x36 hardened keyed probe'
 # tip at y=-105+d, underside z=9. slope z=-7 at y=-105, dy/dz=-1
 ramp=yz12([(-107,-23),(-107,-5),(-96,-16),(-96,-23)],-47,14)
 shoe=union(box(-64,-16,-113,-96,-35,12),ramp,*[box(x-2,x+2,-100,-96.5,-24,8) for x in (-51,-29)])
 shoe=cut(shoe,*[slot(x,-109.2,x,-99.8,4.25) for x in (-59,-21)])
 a('Q01',shoe,'sense','Q')
 wall=cut(box(-64,-16,-137,-131,-35,13),h3(-59,-134,3.4),h3(-21,-134,3.4))
 a('Q02',wall,'lift','Q')
 for i,x in enumerate((-59,-21)):
    a('Qguide'+str(i),union(rod(x,-109,-45,4,22.3),rod(x,-109,-22.7,7,2)),'lift',part='shoulder 4x22.3')
    a('Qfix'+str(i),union(rod(x,-134,-45,3,23),rod(x,-134,-47,6,2)),'lift',part='M3 x23 seat')
 for j,x in enumerate((-51,-29)):
    a('QS'+str(j),tube12(x,-131,-29,5,18,3.4,1),'return',part='proof spring')
    foot=union(box(x-4,x+4,-162,-140,-82,101),box(x-4,x+4,-148,-96,14,5),box(x-3,x+3,-100.6,-96,5.4,9.6))
    a('Qstop'+str(j),cut(foot,*[rod(x,y,-83,3.5,14) for y in (-156,-146)]),part='Al machined overarm')
    for k,y in enumerate((-156,-146)):a(f'Qf{j}{k}',union(rod(x,y,-88,3,16),rod(x,y,-91,7,3)),part='M4 nominal thread core')
 # Post checks wedge reset. A stuck, advanced Q01 stops at u=3, before release.
 a('Q03',rod(-40,-117.5,-82,4,50),part='reset stud M4')
 a('Q03f',union(rod(-40,-117.5,-88,4,6),rod(-40,-117.5,-91,7,3)),part='M4 lower stud')
 # Spring loaded tail witness. P02 missing => rests on deck; unseated => hits roof.
 b=cut(p.o['B05'],*[h3(x,0,1.84) for x in [-5.6,5.6]],*[rod(x,0,19.9,3.75,6.3) for x in [-5.6,5.6]])
 update(p,'B05',b)
 a('W01',box(-7,7,-1.8,1.8,29.2,1),'cap',part='stainless proof cap')
 for i,x in enumerate((-5.6,5.6)):
    a('Wpost'+str(i),union(rod(x,0,22.45,1.6,6.75),rod(x,0,21.65,3.25,.8)),'cap',part='headed stem 1.6')
    a('WS'+str(i),tube12(x,0,22.45,3.2,3.75,2),'capspring',part='cap return spring')
 # cantilever from rear edge. second side open for follower stems.
 tools=[h3(x,53,3.4) for x in (-12,-5)]
 for n in ('A01','A04'):update(p,n,cut(p.o[n],*tools))
 fork=union(box(-15,1,47,58,16.6,15),box(-4,0,3.3,50,30.5,1.1),box(-4,-2.2,3.3,50,28.30,.60))
 a('W02',cut(fork,*tools),part='fork')
 for j,x in enumerate((-12,-5)):
    a('Wfix'+str(j),union(rod(x,53,-2,6,2),rod(x,53,0,3,36)),part='M3x36')
    a('Wnut'+str(j),tube12(x,53,31.6,6.5,3,3.2),part='M3 nut')
def checkplate(p):
 # actual mating sections, dedicated small fit and stop tests
 e=p.put
 # gauge for guide clearances and proof slit heights
 s=box(0,74,0,37,0,8)
 s=cut(s,*[h3(x,6,2+.05*j) for j,x in enumerate(range(7,74,14))],
      *[h3(x,19,4+.10*j) for j,x in enumerate(range(7,74,14))],
      *[h3(x,30,6+.10*j) for j,x in enumerate(range(7,74,14))])
 e('L01',s,'base','L')
 # Mount ramp in section on a 48x46 plate. Boss seats for both shoulder screws.
 e('L02',cut(box(-64,-16,-138,-92,-45,10),*[h3(x,-109,4.3) for x in (-59,-21)],*[h3(x,-134,3.4) for x in (-59,-21)],box(-43,-37,-121,-114.3,-47,15)),'base','L')
 # slots/pads for metal tooth carrier-fit and lateral wear checks. Print flat.
 e('L03',cut(box(0,66,0,34,0,6),*[box(7+12*i,7+12*i+a,4,30,-1,8) for i,a in enumerate([.85,.90,.95,1.,1.10])]),'base','L')
 # comb cut with both sign positions (w=0,-1)
 e('L04',p.o['P07'].intersect(box(-51,-23,-95,-81,-22,28)),'base','L',side='rear')
 # L05 split gauge for lock heights, effective windows 1.4/1.6/1.8
 g=box(0,58,0,18,0,7)
 e('L05',cut(g,*[box(x,x+12,-1,13,2.8,1.4+.2*i) for i,x in enumerate([4,23,42])]),'base','L',side='front')

def rig(p):
 # Test coupon in XY; +X is the negative Y radial direction of the full stator.
 # Actual arc cropped at tangential +/-32. 4mm steel is the working reference.
 face=max([v for v in p.o['F12R'].Faces() if v.geomType()=='PLANE' and abs(v.normalAt().x)>.99],key=lambda v:v.Area())
 # x,y,z -> -y,-z,x by a proper rotation, then datum.
 s=mv(p.o['F12R'],-174,-16,-87)
 s=around(around(s,1,-90),2,90)
 # x'=-y, y'=-z
 f=math.tan(math.radians(17.25))
 seg=s.intersect(cq.Workplane('XY').polyline([(85,-85*f),(122,-122*f),(122,122*f),(85,85*f)]).close().extrude(8).val().translate((0,0,-2)))
 mount=[(110,-18),(110,18)]
 seg=cut(seg,*[h3(x,y,3.5) for x,y in mount])
 p.put('M01',seg,'base','M')
 fixture=cut(box(-12,122,-37,37,-6,6),h3(0,0,4.3),*[h3(x,y,3.5) for x,y in mount])
 p.put('M02',fixture,'base','M')
 # radial steel blade goes through guide width .95. Start with fit strip and finish reaming.
 guide=cut(box(-9,109,-6,6,5,7),h3(0,0,4.3),box(96.85,103.15,-.475,.475,4,9),h3(64,0,3.5))
 p.put('M03',guide,'base','M')
 p.put('M04',tube12(0,0,0,10,5,4.3),'base','M')
 p.put('M05',box(97,103,-.39,.39,3.3,19),'base',part='gauge blade 6x0.78')
 p.put('M06',rod(0,0,-6,4,18),'base',part='4x18 pivot envelope')
 for i,(x,y) in enumerate(mount):p.put('Mfix'+str(i),rod(x,y,-6,3,10),'base',part='M3')
 names=[n for n in p.o if n.startswith('M')]
 sub=Parts()
 for n in names:sub.put(n,p.o[n],**{k:p.meta[n][k] for k in ('group','plate','part','side')})
 sub.step('Sector_test')
 # auxiliary crop and full metal profiles for cut shops (no kerf offset)
 for n,b,axis in [('M01',seg,'top'),('F12R',s,'top')]:
    top=max([v for v in b.Faces() if v.geomType()=='PLANE' and abs(v.normalAt().z)>.999],key=lambda v:v.Center().z)
    cq.exporters.exportDXF(cq.Workplane('XY').newObject([mv(top,z=-top.Center().z)]),str(CAD/(n+'.dxf')))
 tests=[]
 for th in [0,.2,.4,1.5,-1.5,10.5,-10.5]:
    o={n:(around(p.o[n],2,th) if n in ['M03','M05'] else p.o[n]) for n in names}
    tests.append([th,collide(o)['overlap']])
 save(OUT/'sector.json',tests)
 print('M sector',tests,flush=True)
