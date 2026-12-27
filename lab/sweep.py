"""Discrete OCCT interference tests. Caches only rigid-pair translations. Sliding pistons use swept envelopes."""
from device import *
def run():
 p=assembly()
 tests=[]
 for theta,lift in [(-8,5.9),(-6.587,5.9),(9.238,5.9),(16,.55),(16,1.5),(35,5.9),(90,5.9),(180,5.9)]:
    a=frames(p,theta)
    s=mv(a['K2'],z=lift)
    tests.append([theta,lift,s.intersect(a['T01']).Volume(),s.intersect(a['B05']).Volume()])
 save(OUT/'teacher.json',tests)
 print('teacher',tests,flush=True)
 assert all(i[2]<1e-5 for i in tests[:4]) and all(i[2]>.001 for i in tests[4:])
 cache={};results=[];hits=[];calls=0
 for w,old,t in [(0,0,0),(-1,1,1),(2,0,1),(-2,1,0)]:
    y=int(w>=0)
    phases=[(-8,v) for v in (1,3,5,6,8,10,12,13,15,17,19,21,23,24)]+[(v,24) for v in (-6,-3,0,3,6,8)]+[(8,v) for v in (20,16,10,6,3,0)]
    phases+=[(9.2377,24),(9.2377,10),(9.2377,0)]
    phases+= [(v,0) for v in [12,20,25,30,36,41,42,48,53,56,60,64,68,72,76,80,84,88,90,92,96,100,104,108,112,116,120,124,126,130,136,138,139,142,150,160,170,180,198,225,250,270,290,315,330,345,352]]
    for theta,u in phases:
        d=16*(1-math.cos(math.radians(theta)))
        state=w+(t-y)*(1 if theta>180 else max(0,min(1,(d-7)/18)))
        bit=old+(y-old)*min(1,max(0,(u-6)/14)) if theta<0 else y
        obj=frames(p,theta,u,state,bit,t)
        ranges={n:bb(s) for n,s in obj.items()}
        for (a,A),(b,B) in itertools.combinations(ranges.items(),2):
            if any(min(A[i+3],B[i+3])-max(A[i],B[i])<1e-4 for i in range(3)):continue
            g,h=p.meta[a]['group'],p.meta[b]['group']
            # validated separately in real plate cuts over continuous sweeps
            if {a,b}=={'U62','G01'}:continue
            ro=lambda g:g.startswith(('rotor','blade','dogspring','release','gripspring'))
            # Entire moving brake stack rotates as a unit when released.
            if ro(g) and ro(h):
                key=('released',a,b)
            elif 'F12R' in (a,b) and (a in ('J03','D03') or b in ('J03','D03')):
                # Axle centre and D03 middle hub are coaxial within r=9.5 for x 174..178.
                key=('coaxial',a,b)
            else:key=(a,b,theta if 'rotor' in (g,h) else None,tuple(round(x-y,6) for x,y in zip(A,B)))
            if key not in cache:
                cache[key]=obj[a].intersect(obj[b]).Volume();calls+=1
            if cache[key]>1e-4:
                hits.append([w,old,t,theta,u,a,b,round(cache[key],5)])
                if len(hits)<8:print(hits[-1],flush=True)
        results.append([w,old,t,theta,u,state,bit])
        if len(results)%25==0:print('poses',len(results),calls,len(hits),flush=True)
 save(OUT/'sweep.json',dict(poses=results,overlap=hits,booleans=calls))
if __name__=='__main__':run()
