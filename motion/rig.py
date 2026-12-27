"""Witness cinema rig. Native units millimetres. Master time seconds."""
import json, math, csv
from math import sin,cos,pi,radians
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parents[1]
P=json.loads((R/'results/objects.json').read_bytes())
# name, display RGB, metallic, perceptual roughness, material type
mats=[('Titanium graphite','4E5861',.78,.36,1),('Satin steel','B5C2C7',.93,.275,1),
 ('Pale champagne','D4A66C',.88,.29,1),('Carbon PETG','303B43',.015,.50,2),('Ash PETG','8A8D8A',.02,.48,2),
 ('Ochre PETG','B58853',.025,.42,2),('Cyan PETG','378891',.035,.40,2),('Steel blue','536B73',.86,.28,1),
 ('Warm PETG','BCB7A7',.025,.42,2),('Palladium','D6D3C6',.84,.255,1),('Oxide black','202A30',.64,.36,1),('Cyan accent','63BFBD',.59,.24,1)]
def mat(n):
 if n in ['B06','B07','P07']:return 6
 if n in ['G01','B08','A02','D02']:return 5
 if n in ['C01','C02','B05','Q01']:return 8
 if n in ['C10','C11','C12','C13','A03','A04','P03','A05','U61']:return 4
 if P[n]['plate']:return 3
 if n in ['K0','P02','W01']:return 11
 if n in ['P01','N0','N1','A06','K2','J04','Fgrip','H0','H1','T01','U62','D0','D1','J01','J08'] or n.startswith(('Fdog','U2','P8','Qguide','Vc','Jend')):return 2
 if n=='U01' or n.startswith(('Qstop','F12B','Fcap','U5')):return 0
 if n in ['Fbar','W02','D03','F12R']:return 7
 if n.startswith(('Ubolt','Un','Tfix','Qfix','F12X','F12Z','Fc','FtNut','Jpin')):return 10
 if n.startswith(('S0','FS','QS','WS','Freturn','U1','V0','V1','R0','R1','J0')):return 1
 return 9
def spring(n):
 if n=='S01':return 2,5.7,.3,8
 if n=='S02':return 2,6.3,.4,9
 if n in ['S03','S04']:return 2,8,.42,9
 if n.startswith('QS'):return 1,5,.25,10
 if n.startswith('WS'):return 2,3.2,.15,7
 if n=='Freturn':return 0,11,1.1,7
 if n.startswith('FS'):return 0,5,.5,6
def coil(n):
 ax,od,wire,N=spring(n);b=np.array(P[n]['box']);c=(b[:3]+b[3:])/2
 L=b[3+ax]-b[ax]-wire
 u,v=np.meshgrid(np.linspace(0,1,64*N+1),np.arange(12)*2*pi/12,indexing='ij')
 phi=2*pi*N*u; rr=(od-wire+wire*np.cos(v))/2
 pos=np.stack([(u-.5)*L+wire/2*np.sin(v),rr*np.cos(phi),rr*np.sin(phi)],-1)
 verts=np.roll(pos.reshape(-1,3),ax,axis=1)+c
 faces=[]
 for k in range(64*N):
    for j in range(12):
        a=12*k+j;b=12*k+(j+1)%12
        faces.extend([[a,a+12,b],[b,a+12,b+12]])
 return verts.tolist(),faces
def smooth(x):x=min(1,max(0,x));return x*x*(3-2*x)
def ease(t,s,b):return smooth((t-s)/(b-s))
def lerp(a,b,p):return a+(b-a)*p
def curve(t,knots):
 for (s,v),(e,w) in zip(knots,knots[1:]):
    if t<=e:return lerp(v,w,ease(t,s,e))
 return knots[-1][1]
def pose(t):
 # read start, crest, crossover end, return, feedback interval, write start, ramp in, ramp out, clear, home
 cycles=[(32.2,36.7,39.45,41.6,42.2,45.85,46.35,51.2,56.85,59.35,62.7,0,0,1,0),
 (63,65.2,65.85,66.55,66.6,67.1,67.15,67.65,68.4,68.7,69.4,-1,1,0,0),
 (69.5,70.25,70.6,71.05,71.1,71.85,71.9,72.6,74.25,74.7,75.65,-1,0,0,1)]
 cyc=cycles[0 if t<62.9 else 1 if t<69.45 else 2]
 a,b,c,d,e,f,g,h,i,j,k,w,old,initial,label=cyc
 up=ease(t,a,b);u=24*(up-ease(t,c,d))
 y=int(w>=0);leaf=lerp(old,y,min(1,max(0,(24*up-6)/14)))
 teacher=lerp(initial,label,ease(t,lerp(e,f,.27),lerp(e,f,.72)))
 pin=5.85*(ease(t,e,lerp(e,f,.23))-ease(t,lerp(e,f,.76),f)) if initial!=label else 0
 ang=-8+16*ease(t,b,c)
 if t>=g:
    # Vary angular speed continuously through the three timing marks
    knots=[(g,8),(h,55.77113367),(i,124.22886633),(j,157),(k,352)]
    if t>=k:ang=352
    else:
        for l,((ta,va),(tb,vb)) in enumerate(zip(knots,knots[1:])):
            if t<=tb:
                q=(t-ta)/(tb-ta); slopes=[0,(knots[2][1]-8)/(i-g),(157-knots[1][1])/(j-h),min((352-knots[2][1])/(k-i),2.4*(157-knots[2][1])/(j-i)),0]
                ang=lerp(va,vb,smooth(q))+(tb-ta)*q*(1-q)*((1-q)*slopes[l]-q*slopes[l+1]);break
 Y=16*(1-cos(radians(ang)))
 progress=min(1,max(0,(Y-7)/18)) if ang<180 else 1
 mem=w+progress*(label-y)
 release=curve(t,[(0,0),(1,0),(2.8,1),(3.7,1),(5,0),(26,0),(28.8,1),(75.7,1),(76.7,0)])
 exp=ease(t,17.6,21.9)-ease(t,23.1,26.35)
 return ang,u,mem,leaf,teacher,pin,release,exp
def layers(n,g):
 # Rigid parts travelling together. XYZ disassembly offsets for illustration only.
 if n=='U01' or n.startswith(('Uf','Qf','Q03','F12Z')):return (0,0,-83)
 if n.startswith(('F12R','F12X','F12B')):return (96,0,0)
 if n.startswith(('U1','U2','U3')):return (0,0,-37)
 if n.startswith(('Qstop',)):return (0,-32,-35)
 if g in ('sense','lift','return'):return (0,0,-46)
 if g=='comb':return (0,0,-18)
 if g=='press':return (0,0,129 if n=='C02' else 102)
 if g.startswith(('spring','needle')):return (0,0,91)
 if g in ('travel','cap','capspring') or n.startswith(('T','W')):return (0,0,76)
 if g.startswith('gate'):return (0,0,26+int(g[-1])*16)
 if g in ('memory','detent') or n in ('A03','A04','A05'):return (0,0,13)
 if n.startswith(('B0','R0','R1','Rc','Fb-','Fb7','Fb8')):return (0,0,76)
 if n in ('D01','J01','J02','J07','J08') or n.startswith('Jmount'):return (24,0,0)
 if n in ('D02','J04','Jpin2','Jend0'):return (0,0,87)
 if n in ('G01','Jpin3'):return (58,0,0)
 if g.startswith(('release','gripspring')):return (169,0,0)
 if g.startswith(('blade','dogspring')):return (143,0,0)
 if g=='rotor':return (125 if n!='J03' else 41,0,0)
 return (0,0,0)
def frames(par,explode=None):
 theta,u,w,y,t,pin,unlock,exp=par
 if explode!=None:exp=explode
 A=radians(theta);d=16*(1-cos(A));Z=-16*sin(A)
 X=12*w;det=min(2.15,abs(X-round(X/12)*12));q=min(1.35,6*min(y,1-y));travel=max(0,u-16-d)
 tr={'base':(0,0,0),'memory':(X,0,0),'comb':(X,0,u),'lift':(0,0,u),'press':(0,d,Z),'gate0':(8,d,0),'gate1':(6*y,d,0),'gate2':(8*t,d,0),'detent':(0,0,det),'travel':(0,d,0),'cap':(0,d,q),'sense':(0,-travel,u),'return':(0,0,u),'capspring':(0,d,0)}
 for i in range(2):
    bound=19.4 if t!=1-i else 17.3 if y!=i else 0
    tr['needle'+str(i)]=(0,d,max(Z,bound-22.8))
 rot=np.array([[1,0,0,0],[0,cos(A),-sin(A),16*d/16+87*sin(A)],[0,sin(A),cos(A),87*(1-cos(A))-16*sin(A)],[0,0,0,1.]])
 result=[]
 for n,m in P.items():
    g=m['group'];M=np.eye(4)
    M[:3,3]=tr.get(g,(0,0,0))
    def sc(ax,reference,L,new):
        M[ax,ax]=new/L;M[ax,3]+=reference*(1-new/L)
    if g.startswith(('rotor','release','gripspring','blade','dogspring')):
        if g=='release':M[0,3]=1.1*unlock
        if g=='gripspring':sc(0,240.4,11.4,11.4-1.1*unlock)
        if g.startswith(('blade','dogspring')):
            phase=(theta+(int(g[-1])-3.5)*4.6875+.75)%1.5-.75
            move=max(1.1*unlock,0 if abs(phase)+math.degrees(math.atan(.39/97))<=.49 else .7)
            if g.startswith('blade'):M[0,3]=move
            else:sc(0,190.4,5.3,5.3-move)
        M=rot@M
    elif n=='K2':M[2,3]=pin
    elif n=='P02':M[2,3]=q
    elif n=='S01':sc(2,26.5,5.3,5.3-q)
    elif n=='S02':M[2,3]=0;sc(2,28.6,10.8,10.8-det)
    elif g=='capspring':sc(2,26.2,3.75,3.75-q)
    elif g=='return':sc(1,-131,18,18-travel)
    elif g.startswith('spring'):
        z=tr['needle'+g[-1]][2];M[:3,3]=(0,d,z);sc(2,59,23,23+Z-z)
    if exp:
        v=np.array(layers(n,g),float)
        if g in ('sense','return','lift','comb'):v[:]=(0,0,-53)
        if n.startswith(('Qstop','Qf0','Qf1','Q03','Uf0','Uf1','Uf2','Uf3','F12Z')) or n=='U01':v[:]=(0,0,-102)
        if g=='base' and n.startswith(('U1','U2','U3')):v[:]=(0,0,-40)
        if n in ('Jpin1','Jpin2','Jpin3'):v[:]=(60,0,0)
        if n in ('D02','J04','Jend0','J03','J07','J08','D01','J01','J02','Jpin2') or n.startswith('Jmount'):v[:]=(54,0,0)
        if n in ('G01','Jpin3'):v[:]=(83,0,0)
        if n.startswith(('F12R','F12X','F12B')):v[:]=(128,0,0)
        if n in ('D03','Jend1','J05','Fcap','Jpin1','Fc00','Fc01','Fc10','Fc11') or g.startswith(('dogspring','blade')):v[:]=(174,0,0)
        if g.startswith(('gripspring','release')):v[:]=(186,0,0)
        if g=='press' or g.startswith(('spring','needle')):v[:]=(0,0,132)
        if n.startswith('Shim'):v[:]=(0,0,76)
        if n.startswith(('Ut','Fcap-','Fcap1')):v[:]=0
        if n in ('P02','S01','W01') or n.startswith(('WS','Wpost')):v[:]=(0,0,76)
        fac=min(1,exp*2.35) if v[0]>0 else (max(0,(exp-.22)/.78) if v[2]>0 else exp)
        if v[0]>54:v[0]=54*fac+(v[0]-54)*exp;fac=1
        M[:3,3]+=v*fac
    result.append(M)
 return np.asarray(result,dtype=np.float32)
