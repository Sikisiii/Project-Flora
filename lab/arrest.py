"""R12 brake. Axial engagement into fixed internal teeth. SI stress model independent of CAD."""
from proof import *
N=240;pitch=360/N;half=.49;offsets=[(i-3.5)*(4.5+pitch/8) for i in range(8)]
def spin(s,a):return s.rotate((0,16,87),(1,16,87),a)
def tooth(t,r):return (16-r*math.cos(math.radians(t)),87-r*math.sin(math.radians(t)))
def ring():
 # One wire for 240 pockets prevents cumulative boolean / edge drift
 pts=[]
 for i in range(N):
    a=i*pitch
    pts.extend([tooth(a-half,94),tooth(a-half,106),tooth(a+half,106),tooth(a+half,94)])
 outer=union(rod(174,16,87,236,4,0),box(174,178,-66,98,-82,100))
 return cut(outer,yz12(pts,173,6),*[rod(171,y,z,4.4,10,0) for y in (-51,83) for z in (-72,-55)])
def brake(p):
 a=p.put
 for n in ['J05','D04','Jgrip']:
    del p.o[n];del p.meta[n]
 for k in range(4):
    for key in ['Bpad','Bface','S1']:
        del p.o[key+str(k)];del p.meta[key+str(k)]
 a('F12R',ring(),part='steel stator 4mm')
 for j,y in enumerate((-51,83)):
    tee=cut(box(178,193,y-8,y+8,-82,37),*[rod(176,y,z,3.5,16,0) for z in (-72,-55)],*[rod(188,b,-84,3.5,13) for b in (y-4.5,y+4.5)])
    # no cross drill conflict in X / Y
    a('F12B'+str(j),tee,part='Al foot')
    for k,z in enumerate((-72,-55)):
        a(f'F12X{j}{k}',union(rod(174,y,z,3.35,18,0),rod(172.3,y,z,7,1.7,0)),part='M4 low head')
    for k,b in enumerate((y-4.5,y+4.5)):
        update(p,'U01',cut(p.o['U01'],h3(188,b,4.4)))
        a(f'F12Z{j}{k}',union(rod(188,b,-88,3.35,16),rod(188,b,-91,7,3)),part='M4x16')
 # Remake handle as machined clamped carrier (no PETG drive flat)
 shoe=union(p.o['D03'],box(180,190.4,-95,-71,49,76),box(180,188,-76,-45,80,14))
 cover=box(190.4,192.4,-95,-71,49,76)
 bar=union(box(193,195,-92,-74,55.25,63.5),box(193,195,-89,-40,81,12))
 # 64 mm hand radius. Sliding grip integral with release bridge
 bar=cut(bar,Xhole(-48,87,5.24))
 a('Fgrip',tube12(195,-48,87,16,34,13.6,0),'release',part='thin tube grip')
 for i,x in enumerate([195,226]):a('Fbush'+str(i),tube12(x,-48,87,13.6,3,5.24,0),'release',part='sleeve')
 a('Freturn',tube12(229,-48,87,11,11.4,8.8,0),'gripspring',part='positive grip return envelope')
 for i,ang in enumerate(offsets):
    def w(s):return spin(s,ang)
    # local r=100, tangential blade and guide, working overlap 0.7
    blade=union(box(177.3,184.3,-87,-81,86.61,.78),rod(184.3,-84,87,5.3,.8,0),rod(185.1,-84,87,2,9.9,0),rod(195,-84,87,5,1,0))
    a('Fdog'+str(i),w(blade),'blade'+str(i),part='tool steel dog + removable head')
    a('FS'+str(i),w(tube12(185.1,-84,87,5,5.3,2.6,0)),'dogspring'+str(i),part='brake spring')
    shoe=cut(shoe,w(box(179,186,-87.12,-80.88,86.565,.87)),w(rod(184,-84,87,6,9,0)))
    cover=cut(cover,w(Xhole(-84,87,2.35)))
    bar=cut(bar,w(Xhole(-84,87,2.6)))
 for j,y in enumerate((-92,-74)):
    for k,z in enumerate((52,122)):
        shoe=cut(shoe,rod(182,y,z,2.6,10,0));cover=cut(cover,Xhole(y,z,3.3))
        a(f'Fc{j}{k}',union(rod(182.4,y,z,2.5,10,0),rod(192.4,y,z,5,2,0)),'rotor',part='M3 cover')
 update(p,'D03',cut(shoe,Xhole(-48,87,5.45)));p.meta['D03'].update(part='machined Al carrier',plate='')
 a('Fcap',cover,'rotor',part='stainless cover')
 a('Fbar',bar,'release',part='machined slide plate')
 a('J05',union(rod(180,-48,87,5,60.4,0),rod(188,-48,87,7,5,0),rod(230.1,-48,87,7.6,10.3,0),rod(240.4,-48,87,13,3,0)),'rotor',part='d5 shoulder axle + locking cap')
def driver(n,g,s,theta,unlock):
 if g=='gripspring':return spin(tube12(229+unlock*1.1,-48,87,11,11.4-unlock*1.1,8.8,0),theta)
 if g=='release':return spin(mv(s,x=1.1*unlock),theta)
 i=int(g[-1]);ang=offsets[i]
 phase=(theta+ang+pitch/2)%pitch-pitch/2
 can=abs(phase)+math.degrees(math.atan(.39/97))<=half
 advance=max(1.1*unlock,0 if can else .7)
 if g.startswith('blade'):return spin(mv(s,x=advance),theta)
 return spin(tube12(185.1+advance,-84,87,5,5.3-advance,2.6,0),theta+ang)
