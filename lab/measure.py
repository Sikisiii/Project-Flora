"""Run after measurement. Never overwrites CAD or raw data. Preserve raw traces separately."""
import csv,math,json,sys
from pathlib import Path
r=Path(__file__).resolve().parents[1]
limits={
'pin_d':(1.98,2.02,'P01 diameter'),
'mouth_d':(4.15,4.35,'Qguide hole test, with 4.00 shaft'),
'hinge_play':(0,.06,'M06 pivot total play; use precision bushing'),
'blade_width':(.77,.79,'M05'),
'static_half_deg':(.15,.35,'M01 and M05 static flank location each direction'),
'blade_play':(0,.09,'test arm residual tangential play at R100'),
'ramp_s21':(4.75,5.80,'Q01 at u21.4 and d=0.15'),
'ramp_s24':(7.5,8.25,'Q01 at u24 and d=0.15'),
'ramp_return':(0,.3,'Q01 remaining displacement'),
'ramp_missing':(0,.3,'Q01 no pin'),
'read_error':(0,.25,'L04 final sign centre error'),
'FS_5_3':(2.28,2.80,'FS0-7 at 5.30mm'),
'FS_4_2':(3.96,4.84,'FS0-7 at 4.20mm'),
'return_11_4':(10.72,13.12,'Freturn at 11.40mm'),
'return_10_3':(13.67,16.72,'Freturn at 10.30mm'),
'flank_moment_Nm':(.15,None,'steel coupon only; load over 60 seconds'),
'slide_force_ratio':(0,.5,'Q01 drag divided by min installed return'),
'hold_60s_deg':(0,.05,'no detectable creep, instrument resolution <=.05'),
'drift_deg':(0,.5,'full brake only, strict <'),
'reverse_deg':(0,1.,'full brake only'),
}
if '--blank' in sys.argv:
 f=r/'calibration.csv'
 if not f.exists():
    with f.open('w',encoding='utf-8-sig',newline='') as h:
        a=csv.writer(h);a.writerow('metric sample value serial plate material operator instrument evidence note'.split())
        for n,(lo,hi,note) in limits.items():a.writerow([n,1,'','','','','','','',note])
else:
 if len(sys.argv)<2:sys.exit('Usage: measure.py <completed CSV copy>')
 s={};reject=[]
 for row in csv.DictReader(Path(sys.argv[1]).open(encoding='utf-8-sig')):
    if not row['value'].strip():continue
    name=row['metric'];lo,hi,_=limits[name];v=float(row['value'])
    assert math.isfinite(v)
    if v<lo or hi is not None and (v>hi or name=='drift_deg' and v>=hi) or not row['evidence']:reject.append(row)
    s.setdefault(name,[]).append(v)
 out={'measured':{n:[len(a),min(a),max(a)] for n,a in s.items()},'missing':sorted(set(limits)-s.keys()),'review_required':reject,'release':False}
 # Proposed dimensions are candidates, not an automatic drawing change.
 if 'blade_width' in s:out['Fdog_guide_candidate_mm']=max(s['blade_width'])+.09
 if 'mouth_d' in s:out['Q_4p25_compensation_mm']=4.25-sum(s['mouth_d'])/len(s['mouth_d'])
 if 'FS_5_3' in s and 'FS_4_2' in s:out['est_rate_N_mm']=(sum(s['FS_4_2'])/len(s['FS_4_2'])-sum(s['FS_5_3'])/len(s['FS_5_3']))/1.1
 print(json.dumps(out,ensure_ascii=False,indent=2))
