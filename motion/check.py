"""Replay the authored motion at 24 Hz against two expected write outcomes."""
from director import frames, pose, P, cam
import numpy as np
assert len(P)==243
names=list(P)
tracks=[]
for k in range(1920):
    t=k/24
    p=pose(t)
    mats=frames(p)
    assert np.isfinite(mats).all()
    for vertical in (False,True):
        assert np.isfinite(cam(t,vertical)).all()
    tracks.append([t,p[2],p[3],p[4],mats[names.index("A02")][0,3]])
a=np.asarray(tracks)
d=a[(a[:,0]>=51.2)&(a[:,0]<69.45)]
assert np.all(np.diff(d[:,1])<=1e-7)
assert abs(d[-1,1]+1)<1e-6
assert abs(d[-1,4]-a[0,4]+12)<1e-5
for t,w,y,label in [(37,0,1,1),(47,0,1,0),(60,-1,1,0),(69,-1,0,0),(76,0,0,1)]:
    assert np.allclose(a[24*t,1:4],[w,y,label]),t
print("1,920 keyed states, 243 component transforms per frame, two camera paths.")
print("Sections and explosions are illustrative. Prescribed motion is not a dynamics test.")
