import bpy,bmesh
from rig import *
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
sc.unit_settings.scale_length=.001
s=R/'work'
(R/'work').mkdir(exist_ok=True)
materials=[]
for name,rgb,m,r,k in mats:
 a=bpy.data.materials.new(name);a.use_nodes=True
 bs=a.node_tree.nodes.get("Principled BSDF")
 color=[(q/255)**2.2 for q in bytes.fromhex(rgb)]+[1]
 a.diffuse_color=color;a.roughness=r;a.metallic=m
 for key,val in zip(['Base Color','Metallic','Roughness'],[color,m,r]):bs.inputs[key].default_value=val
 materials.append(a)
data=json.loads((R/'results/mesh.json').read_bytes())
parts=[]; coll={}
for i,(n,m) in enumerate(P.items()):
 v,f=coil(n) if spring(n) else data[n]
 me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 g=m['group']
 if g not in coll:
    coll[g]=bpy.data.collections.new(g);sc.collection.children.link(coll[g])
 ob=bpy.data.objects.new(n,me);coll[g].objects.link(ob);me.materials.append(materials[mat(n)])
 ob['component']=m['part'];ob['linkage']=g
 bm=bmesh.new();bm.from_mesh(me)
 if not spring(n):
    bmesh.ops.dissolve_limit(bm,angle_limit=.00005,verts=list(bm.verts),edges=list(bm.edges))
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 else:pass
 bm.to_mesh(me);bm.free();me.update()
 for p in me.polygons:p.use_smooth=True
 if not spring(n):
    me.set_sharp_from_angle(angle=.61)
    mod=ob.modifiers.new('Edge light','BEVEL')
    mod.width=min(.36 if m['plate'] else .19,min(np.subtract(m['box'][3:],m['box'][:3]))*.073)
    if n=='F12R':mod.width=.055
    mod.segments=3;mod.limit_method='ANGLE';mod.angle_limit=.59;mod.harden_normals=True
    mod=ob.modifiers.new('Planar normals','WEIGHTED_NORMAL');mod.keep_sharp=True
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
for i,n in enumerate(P):
 ob=bpy.data.objects[n].evaluated_get(dg);me=ob.data;me.calc_loop_triangles()
 def grab(obj,k,c,tp):
    v=np.empty(len(obj)*c,dtype=tp);obj.foreach_get(k,v);return v.reshape(-1,c)
 tri=grab(me.loop_triangles,'loops',3,'i').ravel()
 ids=grab(me.loops,'vertex_index',1,'i').ravel()[tri]
 vec=np.empty((len(tri),8),'f')
 vec[:,:3]=grab(me.vertices,'co',3,'f')[ids]
 vec[:,3:6]=grab(me.corner_normals,'vector',3,'f')[tri]
 vec[:,6:]=[i,mat(n)]
 parts.append(vec)
geo=np.vstack(parts)
print(len(geo)//3,'triangles')
np.savez_compressed(s/'geometry.npz',v=geo)
bpy.ops.wm.save_as_mainfile(filepath=str(R/'work/base.blend'))
