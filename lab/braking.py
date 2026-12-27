"""Brake design-envelope calculation. No static PETG/disk friction credited. No claim of validated dynamics."""
from pathlib import Path
import math,json,csv,itertools
import numpy as np
r=Path(__file__).resolve().parents[1];d=r/'results'
def load(n):return json.loads((d/n).read_bytes())
mesh=load('mesh.json')
# Extract face layout from the actual exported coordinate mesh, not CAD module parameters.
v=np.array(mesh['F12R'][0]);rr=np.hypot(v[:,1]-16,v[:,2]-87)
arc=v[abs(rr-106)<.002]
edges=sorted(set(round(math.degrees(math.atan2(87-z,16-y))%360,5) for x,y,z in arc))
assert len(edges)==480
spacing=np.diff(edges+[edges[0]+360]);pitch=720/len(edges)
width=float(np.median(spacing[spacing>pitch/2]))
offset=[]
for j in range(8):
    a=np.array(mesh['Fdog'+str(j)][0])
    pts=a[abs(a[:,0]-177.3)<.001]
    y,z=pts[:,1:].mean(axis=0);offset.append(math.degrees(math.atan2(87-z,16-y)))
assert max(abs(np.diff(offset)-4.6875))<.001
def gap(offset):
    a=sorted(t%pitch for t in offset)
    return max(np.diff(a+[a[0]+pitch]))
g=gap(offset);assert g<.188
rate=79000*.5**4/(8*4*4.5**3)
returnrate=79000*1.1**4/(8*5*9.9**3)
base=load('stress.json')['brake'];T=base['assumed_Nm']
def write(n,cols,rows):
    with (d/n).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(cols.split());w.writerows(rows)
def sim(f,rpm,sign=1,wear=0,err=.02,mass=.035,loss=0,extra=0,I=.0035,k=2e6):
    # A common grip is pulled out to rotate. Two stages, ignore velocity carried from stage 1 to 2.
    # Stage 1: all heads follow the plate to the lands. Stage 2: only free plungers push.
    P=rate*1.5*f
    direct=returnrate*4*f
    angular=gap(offset[loss:])+2*err
    window=width-math.degrees(2*math.atan(.39/97))-2*err
    free=int(math.floor(window/angular))
    if min((8-loss)*P+direct-.8,free*P+direct-.45)<=0 or .7-wear<.2:return [free,None,None,None,None,None,'NO_BOUND']
    t1=math.sqrt(2*mass*(.4+wear)*.001/((8-loss)*P+direct-.8))
    t2=math.sqrt(2*mass*.2e-3/(free*P+direct-.45))
    # The bridge can retreat but cannot pull a blade into the ring. Check the independent blade.
    own=math.sqrt(2*.0015*(.6+wear)*.001/(P-.15))
    t=max(t1+t2,own)
    M=max(0,sign*T+extra);v=rpm*math.pi/30
    theta=v*t+M/I*t*t/2+math.radians(angular)
    energy=I*v*v/2+M*theta
    # Compliance at R=.1 m. Include forcing torque during spring deformation.
    x=(M/.1+math.sqrt((M/.1)**2+2*k*energy))/k
    drift=math.degrees(theta+x/.1)
    return [free,t*1000,angular,energy,k*x,drift,'HOLD' if drift<.5 else 'FAIL']
old=list(csv.DictReader((d/'brake.csv').open()));rows=[]
for b in old:
    f,mu,rpm=[float(b[k]) for k in ['preload_factor','mu','rpm']]
    ans=sim(f,rpm)
    rows.append([f,mu,rpm,b['gate_0.5deg'],*ans])
cols='preload inherited_mu rpm R11 n_free delay_ms phase_deg energy_J peak_N upper_deg screen'
write('brake_R12.csv',cols,rows)
sc=[]
for name,args in [('new',{}),('axial_play_0.12',dict(wear=.12)),('loose_phase',dict(err=.08)),('worn',dict(wear=.15,err=.04)),('low_stiffness',dict(k=4e5)),('reverse_load',dict(sign=-1)),('coast_plus_0.15Nm',dict(extra=.15)),('heavy_grip',dict(mass=.06,I=.005)),('one_dog_lost',dict(loss=1)),('edge_recession',dict(wear=.55))]:
    for f,speed in itertools.product([1,.75,.4],[3,8,20]):sc.append([name,f,speed,*sim(f,speed,**args)])
write('brake_abuse.csv','scenario preload rpm n_free delay_ms phase_deg energy_J peak_N upper_deg screen',sc)
# Static phase sweep, both load directions; no relief from the HFL.
err=0;angles=np.linspace(0,pitch,15001);profiles=[]
for loss in [0,1,2]:
 phase=(np.array(offset[loss:])[:,None]+angles+pitch/2)%pitch-pitch/2
 h=width/2-math.degrees(math.atan(.39/97))
 live=abs(phase)<=h
 stop=[np.where(live,h-side*phase,np.inf).min(axis=0) for side in [1,-1]]
 profiles.append([loss,int(live.sum(0).min()),*[float(s.max()) if np.isfinite(s).all() else None for s in stop]])
# Conditional geometric hazard intervals at readout and detent. No resampling and no zero-motion guarantee.
haz=[]
for rpm in (3,8,20):
 for f in [1,.75,.4]:
    drift=sim(f,rpm)[-2]
    for w in [-1,0]:
        for event,a in [('needle enters',41.4908169),('first displacement',55.7711337),('centre',90.),('detent capture',math.degrees(math.acos(1-(7+18*(1-2.15/12))/16))),('one full step',124.2288663)]:
            haz.append([rpm,f,w,event,a-drift,a,16*2/3*math.radians(drift)])
write('coast_windows.csv','rpm preload initial event release_from_deg until_deg max_rack_mm',haz)
result=dict(ring_pitch=pitch,opening=width,measured_angles=offset,rate=rate,returnrate=returnrate,static_loss_min_forward_reverse=profiles,
 nominal_R11_fail=sum(b[-1]=='FAIL' for b in list(csv.reader((d/'brake.csv').open()))[1:]),R12_not_pass=sum(b[-1]!='HOLD' for b in rows),
 negative_screens=[b for b in rows if b[-1]!='HOLD'],nominal=[b for b in rows if b[0]==1 and b[1]==.06],abuse_nonpass={name:sum(i[0]==name and i[-1]!='HOLD' for i in sc) for name in sorted(set(s[0] for s in sc))})
(d/'braking.json').write_text(json.dumps(result,indent=1,allow_nan=False),'utf8')
print({k:v for k,v in result.items() if k!='negative_screens'})
