from rig import *
# seconds, section, reserved, reserved, visual focus, lens in landscape and portrait
# each lens is x y z azimuth pitch viewWidth ndcShiftX ndcShiftY twice + bokeh
shots=[
(0,'dogs','','','Release under the cover',
 (183,-84,92,15,17,41,.27,.12, 183,-84,109,29,9,34,.32,.13, 2.3),
 (182,-84,94,24,8,25,0,-.06, 183,-84,111,12,12,24,0,-.07, 1.9)),
(3.9,'rack','','','Channels of memory',
 (26,15,11,-36,28,92,.28,.14, 39,18,11,-15,42,76,.26,.19,2.3),
 (43,23,11,22,39,46,0,-.09, 37,12,11,4,55,37,0,-.08,2.1)),
(7.8,'all','','','Reveal',
 (45,-5,40,57,16,792,.29,.01, 41,2,42,25,23,768,.3,.04,.67),
 (47,2,49,64,17,534,-.025,-.08, 47,-3,38,19,29,503,-.015,-.12,.45)),
(14.3,'all','','','Right three quarter',
 (145,15,86,114,22,530,.25,.13, 146,7,87,87,13,463,.24,.11,.78),
 (132,20,67,109,14,366,0,-.09, 156,5,77,78,23,317,0,-.09,.39)),
(17.6,'all','','','Layer separation',
 (73,-2,53,16,23,789,.10,.03, 130,3,31,41,25,1092,.08,.07,.14),
 (62,4,38,20,24,527,-.02,-.1, 134,7,32,54,20,723,-.02,-.1,.08)),
(22.6,'all','','','Layer return',
 (130,3,31,41,25,1092,.08,.07, 42,7,50,59,15,763,.1,.05,.18),
 (134,7,32,54,20,723,-.02,-.1, 49,6,41,71,19,494,-.01,-.08,.14)),
(26.45,'all','','','Grip',
 (226,-48,96,32,16,87,.31,.12, 210,-48,96,49,21,104,.33,.17,2.3),
 (217,-47,95,49,31,61,0,-.13, 222,-47,95,23,32,57,0,-.12,1.8)),
(29.3,'input','','','Pinned input',
 (-32,0,18,31,44,102,.27,.13, -22,0,18,13,55,86,.29,.16,1.4),
 (-21,0,18,-27,42,62,0,-.06, -25,0,18,-45,58,54,0,-.05,1.3)),
(32.2,'read','','','Throat takes pin',
 (-43,-92,5,17,6,79,.25,.15, -37,-92,10,1,4,59,.27,.12,2.25),
 (-42,-92,4,-16,8,51,0,-.1, -38,-92,10,3,3,38,0,-.09,1.36)),
(36.7,'gate','','','Upper bridge',
 (157,16,9,-60,13,114,.28,.17, 157,16,9,-84,5,93,.26,.17,1.12),
 (158,14,8,-69,7,72,0,-.06, 157,18,8,-92,4,60,0,-.05,.91)),
(39.45,'reset','','','Proof wedge',
 (-40,-109,2,45,21,88,.32,.11, -41,-117,-25,30,23,82,.32,.14,1.26),
 (-38,-116,1,32,28,58,0,-.08, -42,-119,-20,48,17,57,0,-.08,1.18)),
(42.05,'teacher','','','Teacher unlock and change',
 (23,4,21,22,32,70,.26,.15, 21,4,20,-3,48,61,.3,.2,1.45),
 (25,5,21,-24,38,50,0,-.08, 21,2,21,10,52,42,0,-.08,1.25)),
(46.1,'compare','','','Write selection',
 (40,0,19,-24,14,61,.29,.16, 40,3,16,-6,24,48,.28,.16,2.4),
 (40,0,20,32,21,38,0,-.08, 40,5,16,13,31,31,0,-.08,1.51)),
(49.35,'drive','','','Eccentric',
 (100,10,80,-63,8,154,.23,.12, 102,14,76,-43,17,141,.25,.14,1.29),
 (101,10,78,-49,17,97,0,-.1, 104,11,76,-68,8,86,0,-.09,1.1)),
(51.2,'write','','','Pin drives rack',
 (38,11,11,28,56,109,.22,.12, 34,21,11,6,70,91,.24,.16,1.5),
 (40,12,12,-32,53,63,0,-.15, 37,20,11,-11,76,50,0,-.1,1.45)),
(55.55,'detent','','','Seated',
 (0,-19,12,-14,11,51,.31,.13, -1,-19,14,16,17,45,.29,.17,1.66),
 (0,-19,15,-23,12,29,0,-.11, 0,-19,14,-5,19,26,0,-.1,1.52)),
(58.75,'all','','','Crank return',
 (69,4,52,49,28,562,.08,.1, 57,1,54,72,21,676,.12,.07,.72),
 (66,12,61,43,35,467,-.02,-.09, 59,9,60,57,23,520,-.02,-.11,.54)),
(62.8,'read','','','Second read',
 (-37,-92,6,11,7,69,.32,.09, -43,-92,11,-4,2,55,.28,.16,1.6),
 (-38,-91,6,17,5,44,0,-.1, -42,-92,10,-5,5,38,0,-.1,1.41)),
(65.25,'lock','','','Witness cap',
 (0,0,23,20,14,49,.31,.1, 0,0,23,8,10,39,.23,.08,1.23),
 (0,0,22,-21,7,28,0,-.08, 0,1,23,2,15,25,0,-.08,1.11)),
(67.13,'compare','','','Both pins stopped',
 (0,2,22,11,12,168,.12,.12, 0,2,22,-6,19,158,.08,.14,1.6),
 (0,2,24,-22,14,142,-.02,-.04, 0,2,23,-10,20,129,-.02,-.06,1.36)),
(69.45,'teacher','','','Change back',
 (21,6,20,-15,34,74,.32,.1, 21,5,18,9,51,69,.31,.11,1.7),
 (21,4,20,23,37,51,0,-.08, 21,5,21,14,54,43,0,-.09,1.45)),
(71.94,'write','','','Positive slot',
 (-39,5,12,-28,48,94,.27,.1, -40,22,11,-9,71,76,.25,.1,1.52),
 (-41,6,12,24,58,60,0,-.08, -39,20,12,8,74,54,0,-.1,1.21)),
(74.7,'all','','','Final pullback',
 (55,-2,51,47,18,631,.24,.04, 43,0,45,29,24,852,.34,.045,.43),
 (54,-3,50,55,17,461,-.02,-.11, 49,1,45,28,25,572,-.01,-.09,.38))]
def select(t):
 i=max(j for j,s in enumerate(shots) if s[0]<=max(0,t))
 return i,shots[i],shots[i+1][0] if i+1<len(shots) else 80.
def cam(t,vertical):
 i,s,b=select(t);p=s[5+int(vertical)]
 v=(t-s[0])/(b-s[0])
 a=smooth(v) if i in (4,5) else v*.54+smooth(v)*.46
 val=np.array([lerp(x,y,a) for x,y in zip(p[:8],p[8:16])]+[p[-1]])
 if i!=2:
    if vertical:
        val[7]=-.024
        if i in (4,5):val[6]=.074
        if i==22:val[5]*=1.065;val[6]=.052
        if i==16:val[5]*=1.104;val[6]=.115;val[2]-=12
    else:
        val[6]*=.19;val[7]*=.32
        if i==16:val[5]*=lerp(1.24,1.08,a);val[2]-=19
        if i==22:val[5]=lerp(742,815,a);val[3]=lerp(50,18,a)
        if i==3:val[6]=.154
        if i in (4,5):val[5]*=1.065
        if i in (14,21):val[6]=.115
 if i==2 and vertical:val[6]=.035
 if i==19:val[1]=16*(1-cos(radians(pose(t)[0])))
 return val
def visible(mode,n):
 g=P[n]['group']
 if mode=='all':return True
 if mode=='dogs':return n in ('F12R','G01','J05','Fgrip') or n.startswith(('FS','Fdog'))
 if mode in ['read','reset']:return not n.startswith(('Qstop','Qf0','Qf1')) and (mode=='reset' or not n.startswith('Q'))
 if mode=='gate':return n in ('U62','G01','D03','J03','J08','F12R','Fgrip','J05','Fbar','Fcap') or n.startswith(('FS','Fdog'))
 if mode=='drive':return not (g.startswith(('press','travel','gate','needle','spring')) and n!='C02') and n not in ('A03','A05','A06','S02','B01','B02','R0','R1')
 if mode in ['compare','teacher','lock','input']:
    if g in ('press','travel','cap','capspring','spring0','spring1') or n.startswith(('T0','W0','Tfix','Tnut','Wfix','Wnut')):return n in (('K2','H1','H0') if mode=='teacher' else ('K0','H1','H0') if mode=='input' else ('P02','S01','W01','Wpost0','Wpost1','WS0','WS1','W02') if mode=='lock' else ())
    if mode=='input' and (g in ('gate1','gate2') or g.startswith('needle')):return False
    if n in ('A03','A05','S02','A06','P60','P61','B01','B02'):return False
    if n.startswith(('Q','R0','R1','Fb-','Fb7','Fb8','Rc','Fcap-','Fcap1')):return False
    return True
 if mode in ('rack','write','detent'):
    if n in ('P60','P61','P04s','P04h'):return False
    if n in ('S02','A06'):return mode=='detent'
    if g.startswith('needle'):return mode=='write' and n[0]=='N'
    return n in ('A01','A02','A04','A07','A08','P04','D01','G01','F12R','U01') or g in ('lift','memory','comb') or n.startswith(('U1','U2','U3'))
 return True
def view(x,y,z,az,el,width,dx,dy,micro,aspect):
 a,b=radians(az),radians(el)
 eye=np.array([sin(a)*cos(b),-cos(a)*cos(b),sin(b)])
 h=np.array([cos(a),sin(a),0]);v=np.cross(eye,h)
 basis=np.stack([h,v,eye]);target=np.array([x,y,z])-h*dx*width/2-v*dy*width/(2*aspect)
 vp=np.eye(4);vp[:3,:3]=np.diag([2/width,2*aspect/width,-1/950])@basis
 vp[:3,3]=-vp[:3,:3]@target
 return vp,eye,basis,target
