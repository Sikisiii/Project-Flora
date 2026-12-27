"""Independent disabled-path challenges with OCCT solids at forced positions."""
from device import *
p=assembly()
tests=[]
def pair(a,b,th,u,y,tag,hit,**kwargs):
 o=frames(p,th,u,0,y,0,**kwargs)
 vol=o[a].intersect(o[b]).Volume()
 tests.append([tag,th,u,y,a,b,kwargs,vol,hit])
def write():
 save(OUT/'trip.json',dict(columns='scenario theta lift bit a b forced volume_mm3 expect_contact'.split(),tests=tests,failed=[i for i in tests if (i[-2]>1e-5)!=i[-1]]))
for y in (0,1):
 pair('Q01','Qstop0',-8,22,y,'pin_lost_same_or_different',True,pin=False)
 pair('Q01','Qstop1',-8,22,y,'wedge_jam',True,stuck=2)
 pair('Q01','Q03',8,2,y,'reset_jam',True,stuck=6)
 pair('P01','Q01',-8,20,y,'pin_vs_stuck_wedge',True,stuck=0)
 pair('W01','W02',32,0,y,'P02_missing',True,plunger=False)
 pair('W01','W02',32,0,y,'P02_incomplete',True,tail=.6)
 pair('W01','W02',32,0,y,'P02_full',False)
 pair('G01','U62',0,21.4,y,'insufficient_lift',True)
 pair('G01','U62',20,3,y,'insufficient_reset',True)
pair('P01','P07',-8,23,0,'old_zero_jammed_against_positive_code',True)
pair('W01','W02',32,0,.5,'shutter_between_codes',True)
pair('W01','W02',32,0,.25,'shutter_unseated',True)
pair('W01','W02',32,0,0,'small_residual_is_not_detected',False,tail=.2)
# partial withdrawal changes the tip position and will bottom against the fixed stop
a=frames(p,-8,22,0,1)
for withdrawal in (2,5):
 s=frames(p,-8,22,0,1,stuck=max(0,6-16*(1-math.cos(math.radians(8)))-withdrawal))
 tests.append(['pin_short',-8,22,1,'Q01','Qstop0',dict(withdrawal=withdrawal),s['Q01'].intersect(s['Qstop0']).Volume(),True])
# Validate static selection against the real teeth, both plungers on lands and fully seated
for th in [-8,0,.06,.12,.18,.24,.30,90,179]:
 o=frames(p,th,unlock=0)
 for i in range(8):
    n='Fdog'+str(i)
    # Crop tooth mesh to a local sector by doing normal B-rep intersection
    vol=o[n].intersect(o['F12R']).Volume()
    tests.append(['released_at_rest',th,0,0,n,'F12R',{},vol,False])
 write()
# Impact envelopes at +/-0.4 deg after aligning dog #0 to a pocket
s=frames(p,-offsets[0],unlock=0)
for d in [-.4,.4]:
 v=spin(s['Fdog0'],d).intersect(s['F12R']).Volume()
 tests.append(['forced_past_flank',d,0,0,'Fdog0','F12R',{},v,True])
# Reset / unlock at the exact park position and midway. Count physical overlap excluding intentionally loaded faces.
for u in (0,.25,.50,.75,1):
 channels=frames(p,-8,unlock=u)
 names=[n for n in channels if n.startswith(('Fbar','Fdog','Fgrip','Fbush','Freturn','Fcap','Fc0','Fc1','FS','J05','D03'))]
 for a,b,v in collide({n:channels[n] for n in names})['overlap']:tests.append(['grip',-8,0,0,a,b,dict(u=u),v,False])
write()
print(len(tests),[i for i in tests if (i[-2]>1e-5)!=i[-1]])
