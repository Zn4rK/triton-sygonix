import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(120)
tube_id=28.2; fit=0.0; angles=[0,49,180,229]; slot_w=0.85; slot_d=1.3
length=15.32; chamfer=1.2; bore_size=6; bore_flat=5; bore_fit=0.15
ring_h=5; ring_wall=3
od=tube_id-fit
def slots():
    cs=CrossSection()
    for a in angles:
        cs+=CrossSection.square([slot_d+1,slot_w]).translate([tube_id/2-slot_d,-slot_w/2]).rotate(a)
    return cs
def bore():
    s=bore_size+bore_fit
    return CrossSection.circle(s/2) ^ CrossSection.square([s,bore_flat+bore_fit]).translate([-s/2,-s/2])
def save(m,name):
    me=m.to_mesh()
    t=trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
    print(name,t.is_watertight,t.bounds.tolist(),round(t.volume,1))
    t.export(name)
    return t
wheel=(CrossSection.circle(od/2)-slots()-bore()).extrude(length) ^ (
    Manifold.cylinder(length-chamfer,od/2)+Manifold.cylinder(chamfer,od/2,od/2-chamfer).translate([0,0,length-chamfer]))
ring=(CrossSection.circle(od/2)-slots()-CrossSection.circle(od/2-slot_d-ring_wall)).extrude(ring_h)
w=save(wheel,'triton-medbringare.stl'); save(ring,'triton-testring.stl')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig=plt.figure(figsize=(10,5))
for i,(el,az) in enumerate([(90,-90),(25,-60)]):
    ax=fig.add_subplot(1,2,i+1,projection='3d')
    n=w.face_normals; l=np.clip(n@np.array([0.3,-0.5,0.8]),0,1)*0.6+0.35
    ax.add_collection3d(Poly3DCollection(w.triangles,facecolors=np.c_[l*0.3,l*0.6,l],edgecolor='none'))
    ax.set_xlim(-14,14);ax.set_ylim(-14,14);ax.set_zlim(-4,24);ax.set_box_aspect((1,1,1));ax.view_init(el,az);ax.axis('off')
plt.savefig('preview.png',dpi=90,bbox_inches='tight')
