"""Witness R11. mm. Home in the STEP is −8 deg. Printing coordinates kept independent."""
from station import *
from arrest import *
def change(p,n,s,g=None,side=None):
    v=p.meta.pop(n);del p.o[n]
    p.put(n,s,g or v['group'],v['plate'],v['part'],side if side!=None else v['side'])
def remove(p,*ns):
    for n in ns:p.o.pop(n);p.meta.pop(n)
def tube(x,y,z,d,h,bore,k=2):
    return cut(rod(x,y,z,d,h,k),rod(x,y,z,bore,h,k))
def xz(pts,y,length):
    return mv(cq.Workplane('XZ').polyline(pts).close().extrude(length).val(),0,y)
def yz(pts,x,length):
    return mv(cq.Workplane('YZ').polyline(pts).close().extrude(length).val(),x)
def cone(x,y,z,a,b,h):
    return cq.Solid.makeCone(a,b,h,cq.Vector(x,y,z))
def spring(p,n,x,y,z,d,L,b,group='base',k=2):
    # coil design envelope between seats; not a solid spring.
    p.put(n,tube(x,y,z,d,L,b,k),group,part='compression spring envelope')
def head(p,n,x,y,z,od,ht,shaft,group='base'):
    p.put(n,union(rod(x,y,z,od,ht),rod(x,y,z+ht,3,shaft)),group,part='M3 low bolt')
def base():
 p=make();add=p.put
 remove(p,'K1','J06','J01','J03','D01','D02','D03','D04','J05')
 # genuine travel slots in fixed base & guide rails
 change(p,'A01',cut(p.o['A01'],h3(-45,-20,4.3)))
 change(p,'A03',cut(p.o['A03'],box(-49,-32,-37,-12,15.3,5)))
 # travelling prediction leaf: 6 mm throw instead of 8. Positive alignment wells.
 leaf=box(-65,65,-8,8,15.7,1.6)
 tongue=union(leaf,box(-47,-39,-78,-7,15.7,1.6),box(-47,-39,-78,-69,6.8,9.1))
 tongue=cut(tongue,slot(-61,0,-55,0,4.65),slot(49,0,55,0,4.65),
     slot(-27,0,-21,0,4.3),slot(15,0,21,0,4.3),h3(-6,0,3.3),h3(0,0,3.3),
     h3(-40,0,5.8),h3(34,0,5.8),Yhole(-43,10,2.08))
 change(p,'B07',tongue,side='down')
 add('P01',rod(-43,-94,10,2,25,1),'gate1',part='2x25 hardened cross pin')
 change(p,'B08',union(p.o['B08'],box(21,30,6,22,17.8,1.6)))
 # input permanently enabled in single-bay experiment. Teacher and old prediction independent.
 change(p,'B08',cut(p.o['B08'],slot(-8,0,0,0,5.0)))
 change(p,'B05',cut(p.o['B05'],rod(0,0,19,6.5,7.5)))
 pl=union(cone(0,0,15.95,.30,1.85,1.55),rod(0,0,17.5,3.7,2.7),rod(0,0,20.2,6,1),rod(0,0,21.2,3,8.0))
 add('P02',pl,'travel',part='auto index plunger 3/6')
 spring(p,'S01',0,0,21.2,5.7,5.3,3.5,'travel')
 spring(p,'S02',0,-19,17.8,6.3,10.8,3.55,'detent')
 for j,x in enumerate(XPOS):spring(p,'S0'+str(j+3),x,0,59,8,23,5,'spring'+str(j))
 for j in range(2):change(p,'N'+str(j),mv(p.o['N'+str(j)],z=1))
 change(p,'C01',cut(p.o['C01'],*[rod(v,0,47,6.5,3.4) for v in (-56,56)]))
 # pin head and collar envelopes. Housing cross ties and beam.
 for j,x in enumerate((-56,-13,13,56)):
    if abs(x)==56:change(p,'Ft'+str(j),rod(x,0,50.4,3,45.6))
    else:change(p,'Ft'+str(j),rod(x,0,48,3,48))
    add('FtHead'+str(j),rod(x,0,48.2 if abs(x)==56 else 45.8,5.8,2.2),'press',part='M3 head')
    add('FtNut'+str(j),tube(x,0,92,6.4,3,3.15),'press',part='M3 lock nut')
 for j,x in enumerate((-55,55)):
    change(p,'H'+str(j),union(rod(x,0,12.6,9,0.8),rod(x,0,13.4,4,18.6)))
    add('HNut'+str(j),tube(x,0,28,7.4,3.0,4.15),'travel',part='M4 thin nut')
 # X guide forces the sign comb to follow memory. Locking prong enters holes before sampling.
 a=union(box(-102,24,-65,-48,-8,4),box(-72,10,-53,-14,-8,4),box(-6,6,-20,-4,-8,4),
         *[box(x-6,x+6,-96,-62,-8,4) for x in [-96,14]])
 a=cut(a,h3(0,-9,4.2),slot(-70,-20,-20,-20,4.6),*[h3(x,-88,5.2) for x in [-96,14]],*[h3(w*12,-55,5.2) for w in range(-2,3)])
 add('P03',a,'memory','P')
 add('P04',union(rod(0,-9,-8,4,17),rod(0,-9,9,7.4,2.6)),'memory',part='M4 shoulder with 9 spacer')
 add('P05',union(rod(-45,-20,-8.5,4,13.5),rod(-45,-20,-10,8,1.5)),part='guide stud')
 add('P04h',rod(0,-9,-10.5,7.8,2.5),'memory',part='M4 keeper head')
 add('P04s',tube(0,-9,-4,4.8,9,4.1),'memory',part='spacer')
 add('P05s',tube(-45,-20,-4,7,4,4.1),part='spacer')
 for j,x in enumerate((-96,14)):add('P6'+str(j),rod(x,-88,-8,5,44),'memory',part='d5x44 guide')
 return p
def comb(p):
 # pins, state codes and throat. Fillets are intentionally omitted at the entrance.
 s=union(box(-78,0,-94,-82,-35,40),box(-102,20,-94,-82,-2,7))
 for w in range(-2,3):
    a=-43-12*w;v=a+6*(w>=0)
    poly=[(a-1.85,7),(a+7.85,7),(a+7.85,4),(v+1.60,-10),(v+1.60,-16.5),(v-1.60,-16.5),(v-1.60,-10),(a-1.85,4)]
    s=cut(s,xz(poly,-80,16))
 s=cut(s,*[h3(x,-88,5.5) for x in [-96,14]],*[rod(x,-88,-36,3.1,14) for x in (-68,-12)])
 p.put('P07',s,'comb','P',side='rear')
 for j,x in enumerate((-68,-12)):
    p.put('P8'+str(j),union(rod(x,-88,-45.3,4,10.3),rod(x,-88,-35,3,11),rod(x,-88,-47.3,9,2)),'comb',part='slide stud M3/4')
def lifter(p):
 # displacement 0..24. bolted two piece carriage, with continuous metal rails underneath.
 add=p.put
 holes=[(x,y) for x in (-108,108) for y in (-40,70)]
 # base plate blanks, metal; guide posts with end fixing, bottom spacers
 add('U01',cut(box(-132,157,-121,86,-88,6),*[h3(x,y,5.4) for x,y in holes]),part='Al 289x207x6')
 for j,(x,y) in enumerate(holes):
    add('U1'+str(j),rod(x,y,-82,8,82),part='8x82 tapped guide')
    add('U2'+str(j),tube(x,y,-82,14,37,8.3),part='bottom stop 8.3x14x37')
    add('U3'+str(j),tube(x,y,-11,14,11,8.3),part='upper stop 8.3x14x11')
    add('Uf'+str(j),rod(x,y,-88,5,6),part='M5 seat')
    add('Ut'+str(j),rod(x,y,0,3,5),part='M3 seat')
 # side split at x=46, moving platform
 rails=[-24,38]
 for j,(l,r) in enumerate([(-120,46),(46,155)]):
    s=box(l,r,-102,78,-45,10)
    tools=[h3(x,y,8.6) for x,y in holes if l<x<r]
    tools.extend(h3(x,y,3.4) for y in rails for x in (-87,26,65,143) if l<x<r)
    if not j:
        tools.extend(slot(x-25,-88,x+25,-88,4.6) for x in (-68,-12))
        tools.extend([h3(0,-55,4.2),box(-84,26,-14,27,-60,40),box(-85,-20,44,65,-60,40)])
    else:
        tools.extend(h3(x,y,4.35) for x in (131,148) for y in (4,26))
        tools.append(box(58,94,-86,-49,-60,40))
    add('U4'+str(j),cut(s,*tools),'lift','U'+str(j))
 for j,y in enumerate(rails):
    add('U5'+str(j),cut(box(-99,153,y-7,y+7,-55,10),*[h3(x,y,3.4) for x in (-87,26,65,143)]),'lift',part='Al bar 252x14x10')
    for x in (-87,26,65,143):head(p,'Ubolt%d_%d'%(j,x),x,y,-57,6,2,20,'lift')
 add('U60',union(rod(0,-55,-45,4,33.4),cone(0,-55,-11.6,2,1,1)),'lift',part='register pin 4x34.4')
 # adjustable follower tower
 q=cut(box(126,155,-4,35,-35,31),Xhole(16,-13,6.20),*[rod(x,y,-36,4.3,20) for x in (131,148) for y in (4,26)])
 add('U61',q,'lift','U1',side='rear')
 for x in (131,148):
    for y in (4,26):add('Ufix%d_%d'%(x,y),rod(x,y,-45,4,28),'lift',part='M4 stud')
 add('U62',rod(126,16,-13,6,39,0),'lift',part='6x39 follower')
 # Press both exposed lips symmetrically, no drive via cam.
def disk(p):
 # local radius R=100 at low, R=76 at high. follower angle in body coordinates is -theta.
 def arc(r,start,stop):
    return [(16-r*math.sin(math.radians(t)),87-r*math.cos(math.radians(t))) for t in np.linspace(start,stop,math.ceil(abs(stop-start)*2)+1)]
 import numpy as np
 # outer void with a solid inward tooth at the crossover, inner island relief for lift
 outer=arc(104,5,355)+arc(80,356,364)
 inner=arc(96,11.5,348.5)+arc(72,348.5,371.5)
 pocket=yz(outer,156,10).cut(yz(inner,155,12))
# boolean extrusions start at x=157 from disk face
 def flat(s,t,d,c):
    return cut(rod(s,16,87,d,t,0),box(s-1,s+t+1,16+c,36,75,100))
 wheel=cut(rod(157,16,87,224,15,0),pocket,flat(151,23,8.22,3.12),
           *[rod(154,16+54*math.sin(k*math.pi/4),87+54*math.cos(k*math.pi/4),23,20,0) for k in range(8)])
 p.put('G01',wheel,'rotor','G',side='side')
 p.put('J03',union(flat(101,10,8,3),rod(111,16,87,8,30,0),flat(141,47,8,3)),'rotor',part='ground d8 x87 double flat')
 for j,x in enumerate((97,188)):
    p.put('Jend'+str(j),rod(x,16,87,10,4,0),'rotor',part='M4 end head')
 p.put('Jgrip',rod(226,-48,87,10,3,0),'rotor',part='M5 keeper')
 d2=cut(rod(101,16,87,64,9,0),flat(100,11,8.22,3.12),Xhole(0,87,6.12))
 p.put('D02',d2,'rotor','D',side='side')
 handle=cut(union(box(180,188,-53,23,80,14),rod(172,16,87,19,16,0)),flat(168,24,8.22,3.12),Xhole(-48,87,5.45))
 p.put('D03',handle,'rotor','D',side='side')
 p.put('D04',tube(190,-48,87,17,36,5.5,0),'rotor','D',side='side')
 p.put('J05',rod(180,-48,87,5,46,0),'rotor',part='M5 handle')

def bearing(p):
 # sleeve locks by two flange screws on x face. steel N6 bore is a supplier operation
 add=p.put
 s=cut(box(112,139,-16,48,17,110),Xhole(16,87,20.28),box(125,145,-7,38,16,24),*[rod(115,y,16,3.2,16) for y in (-8,16,39)])
 flange=cut(box(139,143,6,26,66,42),Xhole(16,87,11),Xhole(16,71,3.5),Xhole(16,103,3.5))
 s=cut(s,*[rod(124,16,z,3.3,18,0) for z in (71,103)])
 add('J01',union(tube(114,16,87,20,22,12,0),tube(136,16,87,20,3,10,0),flange),part='steel flanged HFL carrier')
 for j,z in enumerate((71,103)):
    add('Jmount'+str(j),union(rod(125,16,z,3,18,0),rod(143,16,z,6,2,0)),part='M3 flange')
 add('J07',tube(110,16,87,19,1.8,8.4,0),part='thrust washer')
 add('J08',tube(143,16,87,17,14,8.4,0),'rotor',part='shaft spacer')
 # four pads in blind bores. pad heads captive under backing wheel
 for j,(y,z) in enumerate(itertools.product((-6,38),(65,109))):
    s=cut(s,rod(119,y,z,13,22,0))
    spring(p,'S1'+str(j),119,y,z,11,13,6,'base',0)
    add('Bpad'+str(j),rod(132,y,z,12.6,23,0),part='guided friction piston')
    add('Bface'+str(j),rod(155,y,z,12,2,0),part='brake lining')
 add('D01',s,'base','D',side='opposite')
def guard(p):
 # Captive label pin, installed from below, with a fixed stainless travel guard.
 holes=[(x,53) for x in (8,15)]
 for n in ['A01','A04']:change(p,n,cut(p.o[n],*[h3(x,y,3.4) for x,y in holes]))
 change(p,'B05',cut(p.o['B05'],rod(21,0,19.95,5.85,7.05)))
 change(p,'K2',union(rod(21,0,14,3,14),rod(21,0,20.1,5.4,1),rod(21,0,28,7,1.8)))
 p.meta['K2']['part']='label spool pin with collar, threaded head'
 a=union(box(16.8,27,3.95,58,30.4,1.15),box(4,24,48,58,30.4,1.15))
 tools=[h3(x,y,3.4) for x,y in holes]
 p.put('T01',cut(a,*tools),part='stainless keeper')
 p.put('T02',cut(box(4,18.5,48,58,16.6,13.8),*tools),part='Al foot')
 for j,(x,y) in enumerate(holes):
    p.put('Tfix'+str(j),union(rod(x,y,-2,6,2),rod(x,y,0,3,36)),part='M3x36')
    p.put('Tnut'+str(j),tube(x,y,31.55,6.5,3,3.2),part='M3 nut')
def fastening(p):
 # Nuts are actual swept envelopes; threads/hex drives are manufacturing annotations.
 for n in list(p.o):
    if n.startswith('Ubolt'):
        x,y=[i+3 for i in bb(p.o[n])[:2]]
        change(p,n,union(rod(x,y,-57,6,2),rod(x,y,-55,3,22.3)))
        nut=mv(cq.Workplane('XY').polygon(6,5.5/math.cos(math.pi/6)).extrude(2.3).val(),x,y,-35)
        p.put('Un'+n[5:],cut(nut,h3(x,y,3.14)),'lift',part='M3 thin hex')
    if n.startswith('Ufix'):
        x,y=[i+2 for i in bb(p.o[n])[:2]]
        change(p,n,union(rod(x,y,-45,4,28),rod(x,y,-48,7.5,3)))
 change(p,'U60',union(p.o['U60'],rod(0,-55,-48,7.5,3)))
 p.put('Un60',tube(0,-55,-35,7.5,2.4,4.15),'lift',part='M4 thin nut')
 change(p,'U61',cut(p.o['U61'],*[rod(x,16,-15,3.35,14) for x in [134,147]]))
 for i,x in enumerate([134,147]):
    p.put('Udog'+str(i),rod(x,16,-10,3,6),'lift',part='M3 flat point')
 # Retain horizontal shafts at both ends with tapped washers, vertical rods with base screws.
 for j,x in enumerate((-82,82)):
    for k,y in enumerate((-47,73)):
        p.put(f'Rc{j}{k}',rod(x,y,32,9,2,1),part='M3 retaining head')
 for j,x in enumerate((-68,68)):
    p.put('Vc'+str(j),rod(x,0,110,10,2),'travel',part='M3 end keeper')
 # Positive underheads on the P03 guide posts and fixed upper bearing posts
 for j,x in enumerate((-96,14)):
    p.put('Pc'+str(j),rod(x,-88,-10.5,8,2.5),'memory',part='guide stud flange')
 for i in range(4):
    n='Uf'+str(i);x,y=[i+2.5 for i in bb(p.o[n])[:2]]
    change(p,n,union(p.o[n],rod(x,y,-91,9,3)))
    n='Ut'+str(i);change(p,n,union(p.o[n],rod(x,y,5,6,2.5)))
def machining(p):
 # Match-drill printed blanks in the clocking fixture. Shafts are drilled before heat treatment.
 for n,x,y,L,parts in [('Jpin1',178,6.5,19,['J03','D03']),('Jpin2',107.85,8,39.7,['J03','D02'])]:
    for k in parts:update(p,k,cut(p.o[k],rod(x,y-.025,87,2.01,L+.05,1)))
    p.put(n,rod(x,y+.15,87,2,L-.30,1),'rotor',part='d2 phase pin')
 for k in ('G01','D03'):update(p,k,cut(p.o[k],rod(162,16,93.8,2.03,27,0)))
 p.put('Jpin3',rod(162.3,16,93.8,2,25.4,0),'rotor',part='D2 axial dowel')
 # Match-drill the tongue; captured anti-pull screw seats at the top of P01.
 update(p,'B07',cut(p.o['B07'],rod(-43,-74,10,1.72,10)))
 p.put('P01lock',rod(-43,-74,11,1.68,6),'gate1',part='M2x6 flat point')
 update(p,'J07',tube(110,16,87,19,1.88,8.4,0))
def assembly(blank=False):
 p=base()
 comb(p);lifter(p);disk(p);bearing(p);guard(p);fastening(p);proof(p);brake(p)
 if not blank:machining(p)
 return p
def frames(p,theta=-8,u=0,w=0,y=0,t=0,lock=True,contact=False,unlock=1,pin=True,plunger=True,stuck=None,tail=None):
    a=math.radians(theta);d=16*(1-math.cos(a));dz=-16*math.sin(a)
    shift=12*w
    det=min(2.15,abs(shift-round(shift/12)*12))
    tr={'base':(0,0,0),'memory':(shift,0,0),'comb':(shift,0,u),'lift':(0,0,u),'press':(0,d,dz),
        'gate0':(8,d,0),'gate1':(6*y,d,0),'gate2':(8*t,d,0),'detent':(0,0,det),'travel':(0,d,0)}
    obj={}
    for i in range(2):
        stop=19.4 if t!=1-i else 17.3 if y!=i else (12.2 if contact and d<23.64 else 0)
        tr['needle'+str(i)]=(0,d,max(dz,stop-22.8))
    travel=max(0,u-16-d) if pin else 0
    if stuck is not None:travel=stuck
    q=min(1.35,6*min(y,1-y)) if plunger else -1.2
    if tail is not None:q=tail
    tr.update(cap=(0,d,q),sense=(0,-travel,u))
    for n,s in p.o.items():
        if (not pin and n=='P01') or (not plunger and n in ('P02','S01')):continue
        g=p.meta[n]['group']
        if g.startswith(('blade','dogspring','release','gripspring')):s=driver(n,g,s,theta,unlock)
        elif g=='return':s=tube12(-51 if n=='QS0' else -29,-131,-29+u,5,18-travel,3.4,1)
        elif g=='capspring':s=tube12(-5.6 if n=='WS0' else 5.6,d,22.45+q,3.2,3.75-q,2)
        elif g=='rotor':s=s.rotate((0,16,87),(1,16,87),theta)
        elif g.startswith('spring'):
            i=int(g[-1]);v=tr['needle'+str(i)][2]
            s=tube(XPOS[i],d,59+v,8,23+dz-v,5)
        elif n=='S02':s=tube(0,-19,17.8+det,6.3,10.8-det,3.55)
        elif n=='S01':s=tube(0,d,21.2+q,5.7,5.3-q,3.5)
        elif n=='P02':s=mv(s,0,d,q)
        else:s=mv(s,*tr[g])
        obj[n]=s
    return obj
def main():
 p=assembly();print(len(p.o),flush=True)
 poses=[(-8,0,0,0),(-8,24,0,1),(8,24,-1,0),(8,0,0,1),(90,0,-.5,1),(270,0,-1,1)]
 report=[]
 for j,par in enumerate(poses):
    a=frames(p,*par)
    check=collide(a);report.append([par,check])
    print(j,len(check['overlap']),check['overlap'][:20],flush=True)
 save(OUT/'fit.json',report)
 if 'emit' in sys.argv:
    a=frames(p,unlock=0);home=Parts()
    for n,s in a.items():
        assert s.isValid()
        home.o[n]=s;home.meta[n]={**p.meta[n],'box':bb(s)}
    home.step('Witness_R12')
    save(OUT/'objects.json',p.meta)
    save(OUT/'mesh.json',{n:mesh(s) for n,s in p.o.items()})
if __name__=='__main__':main()
