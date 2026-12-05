import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments, JoinType
from plate import plate, dd, hole_d, hole_f
set_circular_segments(120)
tube_id=28.2; fit=0.0; angles=[0,49,180,229]; slot_w=0.85; slot_d=1.3
length=17.32; chamfer=1.2
recess_depth=9; recess_d=18            # measured on the old drive wheel
plate_t=2; plate_clr=0.2; pocket_h=plate_t+0.2
od=tube_id-fit
base=length-recess_depth               # 8.32 solid part
cover=3.06; pz=base-cover-pocket_h   # plastic between plate and recess floor
sl=CrossSection()
for a in angles: sl+=CrossSection.square([slot_d+1,slot_w]).translate([tube_id/2-slot_d,-slot_w/2]).rotate(a)
body=(CrossSection.circle(od/2)-sl).extrude(length) ^ (Manifold.cylinder(length-chamfer,od/2)+Manifold.cylinder(chamfer,od/2,od/2-chamfer).translate([0,0,length-chamfer]))
pocket=plate().offset(plate_clr+0.6,JoinType.Round).offset(-0.6,JoinType.Round).extrude(pocket_h).translate([0,0,pz])
shaft=dd(hole_d+plate_clr,hole_f+plate_clr).extrude(base+1).translate([0,0,-0.5])
recess=Manifold.cylinder(recess_depth+1,recess_d/2).translate([0,0,base])
m=body-pocket-shaft-recess
print(m.status(), 'pocket z %.2f-%.2f'%(pz,pz+pocket_h), 'vol',round(m.volume(),1))
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
tm(m).export('triton-medbringare.stl')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
cut=m ^ Manifold.cube([40,40,40]).translate([-20,0,-5]).rotate([0,0,20])
fig=plt.figure(figsize=(11,5))
for i,(obj,el,az) in enumerate([(m,35,-60),(cut,25,-70)]):
    w=tm(obj); w.fix_normals() if False else None
    ax=fig.add_subplot(1,2,i+1,projection='3d')
    n=np.cross(w.triangles[:,1]-w.triangles[:,0],w.triangles[:,2]-w.triangles[:,0]); n/= (np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
    l=np.clip(n@np.array([0.3,-0.6,0.75]),0,1)*0.65+0.3
    ax.add_collection3d(Poly3DCollection(w.triangles,facecolors=np.c_[l*0.3,l*0.6,l],edgecolor='none'))
    ax.set_xlim(-14,14);ax.set_ylim(-14,14);ax.set_zlim(-6,22);ax.set_box_aspect((1,1,1));ax.view_init(el,az);ax.axis('off')
plt.savefig('preview.png',dpi=90,bbox_inches='tight')
