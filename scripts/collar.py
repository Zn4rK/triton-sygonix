import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(160)
tube_id=28.2; angles=[0,49,180,229]; slot_w=0.85; slot_d=1.0
c_od=28.3; c_bore=23.6; gap_w=10; gx=((c_bore/2)**2-(gap_w/2)**2)**0.5; gap_a=294.5; c_len=5.8; fl_d=29.5; fl_t=2; ch=0.4
sl=CrossSection()
for a in angles: sl+=CrossSection.square([slot_d+2,slot_w]).translate([tube_id/2-slot_d,-slot_w/2]).rotate(a)
sleeve=(CrossSection.circle(c_od/2)-sl).extrude(c_len) ^ (Manifold.cylinder(c_len-ch,c_od/2)+Manifold.cylinder(ch,c_od/2,c_od/2-ch).translate([0,0,c_len-ch]))
m=Manifold.cylinder(fl_t,fl_d/2)+sleeve.translate([0,0,fl_t])-Manifold.cylinder(30,c_bore/2).translate([0,0,-1])-CrossSection([[(0,-gap_w/2),(gx,-gap_w/2),(15.5,-gap_w/2-2.75),(15.5,gap_w/2+2.75),(gx,gap_w/2),(0,gap_w/2)]]).rotate(gap_a).extrude(30).translate([0,0,-1])
print(m.status(),round(m.volume(),1),len(m.decompose()))
me=m.to_mesh(); w=trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False); w.export('triton-krage.stl'); print(w.bounds.tolist())
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig=plt.figure(figsize=(6,5)); ax=fig.add_subplot(111,projection='3d')
n=np.cross(w.triangles[:,1]-w.triangles[:,0],w.triangles[:,2]-w.triangles[:,0]); n/=(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
l=np.clip(n@np.array([0.3,-0.6,0.75]),0,1)*0.65+0.3
ax.add_collection3d(Poly3DCollection(w.triangles,facecolors=np.c_[l*0.3,l*0.6,l],edgecolor='none'))
ax.set_xlim(-15,15);ax.set_ylim(-15,15);ax.set_zlim(-10,20);ax.set_box_aspect((1,1,1));ax.view_init(55,-65);ax.axis('off')
plt.savefig('krage-preview.png',dpi=90,bbox_inches='tight')
