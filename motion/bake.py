import bpy,mathutils
from director import *
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.open_mainfile(filepath=str(R/'work/base.blend'))
sc=bpy.context.scene;sc.name='Wide'
sc.render.fps=24;sc.frame_end=1920;sc.render.resolution_percentage=100
t=np.arange(1920)/24
pars=[pose(s) for s in t]
matrices=np.stack([frames(p) for p in pars])
theta=np.unwrap(np.radians([p[0] for p in pars]))
def curve_to(ob,key,axis,v,how='LINEAR'):
 v=np.array(v,dtype=float)
 needed=np.r_[True,(v[:-1]!=v[1:])]|np.r_[(v[:-1]!=v[1:]),True]
 if np.all(v==v[0]):return
 if not ob.animation_data:ob.animation_data_create()
 a=ob.animation_data.action
 if a is None:
    a=bpy.data.actions.new(ob.name+'_timing');slot=a.slots.new(id_type=ob.id_type,name=ob.name);ob.animation_data.action=a;ob.animation_data.action_slot=slot
 fc=a.fcurves.new(data_path=key,index=axis)
 fc.keyframe_points.add(sum(needed));fc.keyframe_points.foreach_set('co',np.column_stack((np.where(needed)[0]+1,v[needed])).astype('f').ravel())
 for kp in fc.keyframe_points:kp.interpolation=how
 fc.update()
modes=[select(s)[1][1] for s in t]
for j,(n,m) in enumerate(P.items()):
 ob=bpy.data.objects[n];T=matrices[:,j]
 ob.location=T[0,:3,3];ob.scale=np.linalg.norm(T[0,:3,:3],axis=0)
 for k in range(3):
    curve_to(ob,'location',k,T[:,k,3])
    v=np.linalg.norm(T[:,:3,k],axis=1);v[np.abs(v-1)<.00001]=1;curve_to(ob,'scale',k,v)
 if m['group'].startswith(('rotor','blade','dogspring','release','gripspring')):
    ob.rotation_euler.x=theta[0];curve_to(ob,'rotation_euler',0,theta)
 hide=[not visible(s,n) for s in modes]
 for key in ('hide_render','hide_viewport'):curve_to(ob,key,0,hide,'CONSTANT')
print('objects animated',flush=True)
world=bpy.data.worlds.new('Graphite');world.use_nodes=True
bg=world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.035,.051,.08,1);bg.inputs[1].default_value=.48
sc.world=world;sc.render.engine='CYCLES';sc.cycles.samples=64;sc.cycles.use_denoising=True
def aim(ob,pt):ob.rotation_euler=(mathutils.Vector(pt)-ob.location).to_track_quat('-Z','Y').to_euler()
lights=bpy.data.collections.new('Softboxes');sc.collection.children.link(lights)
for n,pos,size,watt,col in [
 ('West',(-420,-310,630),470,6600000,(1,.95,.9)),('Strip',(220,340,456),455,7000000,(.58,.78,1)),('Edge',(520,-231,266),330,3900000,(1,.84,.65)),('Fill',(-95,-491,60),254,1050000,(.71,.86,1))]:
 d=bpy.data.lights.new(n,'AREA');d.shape='RECTANGLE';d.size=size;d.size_y=size*.34;d.energy=watt;d.color=col
 l=bpy.data.objects.new(n,d);lights.objects.link(l);l.location=pos;aim(l,(32,3,55))
for v in (False,True):
 s=sc if not v else sc.copy()
 if v:s.name='Portrait';s.use_fake_user=True
 W,H=(2160,3840) if v else (3840,2160)
 s.render.resolution_x=W;s.render.resolution_y=H
 d=bpy.data.cameras.new(s.name+' Optics');d.type='ORTHO';d.clip_start=.1;d.clip_end=5000
 ob=bpy.data.objects.new(s.name+' Camera',d);s.collection.objects.link(ob);s.camera=ob
 shotdata=[]
 for sec in t:
    lens=cam(sec,v)
    _,eye,basis,target=view(*lens,W/H)
    shotdata.append([*(target+eye*1210),radians(90-lens[4]),0,radians(lens[3]),lens[5]*max(1,H/W)])
 vals=np.array(shotdata);ob.location=vals[0,:3];ob.rotation_euler=vals[0,3:6]
 for k in range(3):
    curve_to(ob,'location',k,vals[:,k]);curve_to(ob,'rotation_euler',k,vals[:,k+3])
 d.ortho_scale=vals[0,-1];curve_to(d,'ortho_scale',0,vals[:,-1])
 s.timeline_markers.clear()
 for i,shot in enumerate(shots):s.timeline_markers.new(f'{i+1:02} {shot[4]}',frame=1+math.ceil(shot[0]*24))
 s.render.filepath='//frames/'+s.name+'/frame_';s.frame_set(264)
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        space=area.spaces.active;space.clip_end=6000;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.color_type='MATERIAL'
bpy.data.texts.new('Readme').write('Kinematic study in mm. Frame one starts at zero seconds. Two scenes share objects. Hidden parts are section masks. Press play from frame one or select frame 264 for assembled view. Final grade and typography use the separate Python render project.')
bpy.ops.wm.save_as_mainfile(filepath=str(R/'work/Mechanism.blend'),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'work/Mechanism.blend'))
maxerr=0;worlderr=0
assert len(bpy.data.scenes)==2
for s in bpy.data.scenes:
 bpy.context.window.scene=s
 graph=bpy.context.evaluated_depsgraph_get()
 for j in [0,264,531,853,907,1043,1162,1299,1413,1465,1528,1642,1749,1893]:
    s.frame_set(j+1);graph.update()
    for k,n in enumerate(P):
        ob=s.objects[n]
        # The depsgraph culls hidden transforms. Rebuild all keyed local matrices as well.
        if not ob.hide_viewport:worlderr=max(worlderr,np.max(np.abs(matrices[j,k]-np.asarray(ob.matrix_world))))
        channels={k1:getattr(ob,k1).copy() for k1 in ['location','scale','rotation_euler']}
        if ob.animation_data and ob.animation_data.action:
            for fc in ob.animation_data.action.fcurves:
                if fc.data_path in channels:channels[fc.data_path][fc.array_index]=fc.evaluate(j+1)
        actual=np.asarray(mathutils.Matrix.LocRotScale(channels['location'],channels['rotation_euler'],channels['scale']))
        maxerr=max(maxerr,np.max(np.abs(matrices[j,k]-actual)))
        assert bool(ob.hide_render)==(not visible(modes[j],n)),(j,n)
    assert abs(s.camera.data.ortho_scale-max(1,s.render.resolution_y/s.render.resolution_x)*cam(t[j],s.name=='Portrait')[5])<.001
print('matrix check',maxerr,flush=True)
assert maxerr<.001 and worlderr<.001
(R/'work/blend.json').write_text(json.dumps(dict(scenes=[s.name for s in bpy.data.scenes],objects=len(P),poses_per_scene=14,matrix_error=float(maxerr),visible_world_error=float(worlderr)),indent=2))
