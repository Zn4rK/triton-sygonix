import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(160)
tube_id=28.2; angles=[0,49,180,229]; slot_w=0.85; slot_d=1.3
fl_d=40.5; fl_t=3; ch=1.0; cap_od=28.4
pin_d=15.6; pin_fit=0; pin_depth=24.2; lip_t=2; lip_id=12; br=0.2
total=pin_depth+lip_t
sl=CrossSection()
for a in angles: sl+=CrossSection.square([slot_d+2,slot_w]).translate([tube_id/2-slot_d,-slot_w/2]).rotate(a)
h=total-fl_t
plug=(CrossSection.circle(cap_od/2)-sl).extrude(h) ^ (Manifold.cylinder(h-ch,cap_od/2)+Manifold.cylinder(ch,cap_od/2,cap_od/2-ch).translate([0,0,h-ch]))
m=Manifold.cylinder(fl_t,fl_d/2)+plug.translate([0,0,fl_t])
m=m-Manifold.cylinder(pin_depth+1,(pin_d+pin_fit)/2).translate([0,0,-1])-Manifold.cylinder(total+2,lip_id/2).translate([0,0,-1])
# flat lip printed as two bridge layers instead of a 45 degree cone
hole=CrossSection.circle((pin_d+pin_fit)/2)
m=m-(hole ^ CrossSection.square([40,lip_id],center=True)).extrude(br).translate([0,0,pin_depth])
m=m-(hole ^ CrossSection.square([lip_id,lip_id],center=True)).extrude(br).translate([0,0,pin_depth+br])
print(m.status(),round(m.volume(),1))
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
w=tm(m); w.export('stl/triton-cap.stl'); print(w.bounds.tolist())
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
cut=m ^ Manifold.cube([60,60,60]).translate([-30,0,-5]).rotate([0,0,20])
fig=plt.figure(figsize=(11,5))
for i,(obj,el,az) in enumerate([(m,30,-60),(cut,20,-70)]):
    w=tm(obj); ax=fig.add_subplot(1,2,i+1,projection='3d')
    n=np.cross(w.triangles[:,1]-w.triangles[:,0],w.triangles[:,2]-w.triangles[:,0]); n/=(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
    l=np.clip(n@np.array([0.3,-0.6,0.75]),0,1)*0.65+0.3
    ax.add_collection3d(Poly3DCollection(w.triangles,facecolors=np.c_[l*0.3,l*0.6,l],edgecolor='none'))
    ax.set_xlim(-21,21);ax.set_ylim(-21,21);ax.set_zlim(-7,35);ax.set_box_aspect((1,1,1));ax.view_init(el,az);ax.axis('off')
plt.savefig('/home/claude/cap-preview.png',dpi=90,bbox_inches='tight')
