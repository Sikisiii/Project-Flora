"""Crank carriage + spring probes + opposite track banks. Joint model at theta=0."""
from engine import *
S=(-1,1)
XPOS=(-40,40)
# x1, old prediction, label. Columns are the required positions of + and -.
truth=((1,1),(0,1),(1,0))
def storage(low,p=12):
    # the two apertures in each direction terminate in a longitudinal dwell.
    slide=box(-74,86,-27,50,5,7.2)
    tools=[]
    for w in range(low,3):
        tools.append(h3(-p*w,-19,5.2))
        for pin,sign in zip(XPOS,(1,-1)):
            if low<=w+sign<=2:
                x=pin-p*w;u=x-sign*p
                # through groove, no internal bridge
                tools.append(union(slot(x,1.5,x,7,5.6),slot(x,7,u,25,5.6),slot(u,25,u,30.5,5.6)))
    # read stud, removable; counterbore above
    tools.extend([h3(0,-9,4.3),rod(0,-9,9,8,6)])
    return cut(slide,*tools)
def shutter(j,bias=False):
    z=13.6+2.1*j
    panel=box(-65,65,-8,8,z,1.6)
    tools=[slot(u-8,0,u,0,4.6) for u in [-55,55]]
    for k,xc in enumerate((-21,0,21)):
        if k==j:
            tools+=[h3(xc,0,3.6),h3(xc-8,0,3.6)]
        else:tools.append(slot(xc-8,0,xc,0,4.2))
    for u,v in zip(XPOS,truth[j]):
        if bias and j==0:tools.append(slot(u-8,0,u,0,5.8))
        else:tools.append(h3(u-8*v,0,5.8))
    return cut(panel,*tools)
def make(bias=False,powered=True):
    p=Parts();add=p.put
    low=-3 if bias else -2
    L=-74+12*low
    rail_x=(-104,-72,-30,30,72,104)
    mounts=[(x,y) for x in rail_x for y in (-31,54)]
    pillow=[(x,y) for x in (-88,-76,76,88) for y in (-40,68)]
    stops=[(x,y) for x in (L-4,) for y in (2,30)]
    wall=[(115,y) for y in (-8,16,39)]
    feet=[(x,y) for x in (-108,108) for y in (-40,70)]
    h=[h3(x,y) for x,y in mounts+pillow+stops+wall+feet+([(-114,2),(-114,30)] if not bias else [])]
    add('A01',cut(box(-118,119,-46,76,0,5),*h,slot(-38,-9,26,-9,5.2)),'base','A')
    add('A02',storage(low),'memory','A' if not bias else 'E')
    # Two rails. Print with retaining lips on the build surface.
    f=union(box(-116,116,-35,-27.4,5,7.6),box(-116,116,-35,-13,12.6,4))
    f=cut(f,*[h3(x,-31) for x in rail_x],h3(0,-19,6.6),h3(10,-19),h3(-10,-19))
    add('A03',f,'base','B',side='down')
    g=union(box(-116,116,50.4,58,5,7.6),box(-116,116,44,58,12.6,4))
    add('A04',cut(g,*[h3(x,54) for x in rail_x]),'base','B',side='down')
    # load the captive cone from below before tightening A03
    housing=box(-15,15,-25,-13,16.6,15)
    housing=cut(housing,h3(10,-19),h3(-10,-19),rod(0,-19,15,7.4,13.6),h3(0,-19,3.7))
    add('A05',housing,'base','B',side='down')
    # cone half-angle ~45°, seating depth 2.15. pilot through spring and cap
    det=union(cq.Solid.makeCone(.45,3,2.55,cq.Vector(0,-19,10.05)),rod(0,-19,12.6,6,5.2),rod(0,-19,17.8,3,16))
    add('A06',det,'detent',part='turned d6 nose')
    for j,(l,r) in enumerate(((L-8,L-.4),(110.4,118))):
        add('A0'+str(7+j),cut(box(l,r,-5,37,5,7) if not j else box(l,r,-12,43.5,5,12),*[h3(x,y) for x,y in (stops if not j else wall)]),'base','B')
    for i,(x,y) in enumerate(mounts+stops):
        add('F%02d'%i,rod(x,y,0,3,16 if i<12 else 12),part='M3 rail/stop')
    for x in [-10,10]:add('Fcap'+str(x),rod(x,-19,12.6,3,19),part='M3 cap')
    for i,y in enumerate((-40,68)):
        for j,x in enumerate((-82,82)):
            # Insert support rods through pairs of holes before tightening pedestals.
            s=cut(box(x-11,x+11,y-5,y+5,5,36),Yhole(x,32,6.3),*[h3(x+a,y) for a in [-6,6]])
            add('B'+str(i*2+j+1).zfill(2),s,'base','B',side='rear')
            for a in [-6,6]:add('Fb'+str(x+a)+'_'+str(y),rod(x+a,y,0,3,41),part='M3 pedestal')
    for j,x in enumerate((-82,82)):add('R'+str(j),rod(x,-45,32,6,118,1),part='d6x118 rod')
    # moving cross carriage; three aperture leaves suspended below it
    s=union(box(-92,92,-9,9,20,8),box(-92,-74,-9,9,28,12),box(74,92,-9,9,28,12))
    s=cut(s,*[Yhole(x,32,6.5) for x in (-82,82)],*[h3(x,0,6.15) for x in (-68,68)],
        *[h3(x,0,4.25) for x in (-55,55)],*[h3(x,0,4.5) for x in XPOS],
        *[h3(x,0,3.35) for x in (-21,0,21)])
    add('B05',s,'travel','C')
    for j,x in enumerate((-68,68)):
        add('V'+str(j),rod(x,0,20,6,90),'travel',part='d6x90 rod')
    for j,x in enumerate((-55,55)):
        add('H'+str(j),union(rod(x,0,12.6,9,0.8),rod(x,0,13.4,4,17)),'travel',part='d4 shoulder + washer')
        for k in range(2):
            z=15.3+k*2.1
            add('Shim%d%d'%(j,k),cut(rod(x,0,z,9,.3),h3(x,0,4.2)),'travel',part='shim 4x9x0.3')
    for j,x in enumerate((-21,0,21)):
        add('B0'+str(6+j),shutter(j,bias),'gate'+str(j),'C')
        add('K'+str(j),union(rod(x,0,13.1,3,14.9),rod(x,0,28,7,2.8)),'travel',part='d3 pull pin')
    # Press cage: bottom picks up the blocked and active plungers; top compresses springs.
    ties=[-56,-13,13,56]
    bottom=box(-74,74,-8,8,48,6)
    for x in (-68,68):bottom=union(bottom,rod(x,0,54,12,9))
    add('C01',cut(bottom,*[h3(x,0,6.55) for x in (-68,68)],*[h3(x,0,3.5) for x in ties],*[h3(x,0,4.6) for x in XPOS]),'press','C')
    crown=box(-76,99,-8,8,82,10)
    crown=cut(crown,*[h3(x,0,6.6) for x in (-68,68)],*[h3(x,0) for x in ties],
        *[h3(x,0,4.8) for x in XPOS],rod(78,0,87,6.5,30,0))
    # blind bore receives the eccentric from the right

    add('C02',crown,'press','C',side='down')
    for j,x in enumerate(ties):
        add('C1'+str(j),cut(rod(x,0,54,10,28),h3(x,0)),'press','C')
        add('Ft'+str(j),rod(x,0,48,3,44),'press',part='M3 cross tie')
    for j,x in enumerate(XPOS):
        add('N'+str(j),rod(x,0,21.8,4,74),'needle'+str(j),part='d4x74 polished pin')
        add('D'+str(j),cut(rod(x,0,54,10,5),h3(x,0,4.1)),'needle'+str(j),part='4x10x5 collar')
    if powered:power(p,wall)
    else:
        for j,(x,y) in enumerate(wall):add('Fw'+str(j),rod(x,y,0,3,17),part='M3 shoe')
    return p

def power(p,wall):
    add=p.put
    # Fixed housing. Ø20 OD steel clutch sleeve nominal. HFL0822 envelope only.
    # the pedestal is side printed, bearing axis perpendicular to bed
    s=cut(box(112,139,-16,48,17,104),Xhole(16,87,20.3),Xhole(16,61,5.45),rod(111,16,61,10.4,23,0),
       *[rod(x,y,-5,3.2,36) for x,y in wall])
    # M3 blind heat-set or tapped pilot, ream per insert
    add('D01',s,'base','D',side='side')
    for j,(x,y) in enumerate(wall):add('Fw'+str(j),rod(x,y,0,3,29),part='M3 side cheek')
    add('J01',cut(rod(114,16,87,20,22,0),Xhole(16,87,12)),part='steel HFL carrier')
    add('J02',cut(rod(114,16,87,12,22,0),Xhole(16,87,8)),part='HFL0822')
    # a D flat on both sides, clear of the hardened race
    def flat(x,t,d,c):
        return cut(rod(x,16,87,d,t,0),box(x-1,x+t+1,16+c,30,75,100))
    axle=union(flat(101,10,8,3),rod(111,16,87,8,30,0),flat(141,22,8,3))
    add('J03',axle,'rotor',part='d8 keyed shaft')
    disk=cut(rod(101,16,87,64,9,0),flat(100,11,8.35,3.18),Xhole(0,87,6.2),Xhole(16,61,5.9))
    add('D02',disk,'rotor','D',side='side')
    add('J04',rod(80,0,87,6,30,0),'rotor',part='d6 eccentric stud')
    handle=union(box(155,163,-49,23,80,14),rod(142,16,87,19,21,0))
    handle=cut(handle,flat(140,25,8.35,3.18),Xhole(-42,87,5.5))
    add('D03',handle,'rotor','D',side='side')
    add('D04',cut(rod(165,-42,87,17,36,0),Xhole(-42,87,5.5)),'rotor','D',side='side')
    add('J05',rod(155,-42,87,5,46,0),'rotor',part='M5 grip axle')
    # spring-loaded stop rides on disk when out of the park hole
    add('J06',union(rod(105,16,61,5,35,0),rod(140,16,61,10,2,0),rod(112.4,16,61,9.8,3,0)),'stop',part='d5 return bolt')
def extras():
    p=Parts()
    p.put('E01',storage(-3),'memory','E')
    p.put('E02',shutter(0,True),'gate0','E')
    p.put('E03',cut(box(-118,-110.4,-5,37,5,7),*[h3(-114,y) for y in (2,30)]),'base','E')
    # fit ladder, pass gauges, slope cross-check for friction
    s=box(0,104,0,48,0,7.2)
    s=cut(s,*[h3(10+20*j,8,4.1+.1*j) for j in range(5)],
          *[h3(10+20*j,19,6.2+.1*j) for j in range(5)],
          *[slot(4+20*j,27,16+20*j,43,5+.2*j) for j in range(5)])
    p.put('Z01',s,'base','Z')
    return p
