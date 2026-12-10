# End cap for the side without motor, for the wall mount: an M5 socket head cap screw is
# driven into the centre hole (it cuts its own thread in the plastic). Its smooth cylindrical
# head sticks out and is the axle that turns in the screw-side wall holder.
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(160)
tube_id=28.2; angles=[0,49,180,229]; slot_w=0.85; slot_d=1.3
fl_d=40.5; fl_t=3; ch=1.0; cap_od=28.4; total=25.4
th_d=4.5        # hole the screw cuts its thread into; the thread measures 4.6 mm across. Same size all the way through
sl=CrossSection()
for a in angles: sl+=CrossSection.square([slot_d+2,slot_w]).translate([tube_id/2-slot_d,-slot_w/2]).rotate(a)
h=total-fl_t
plug=(CrossSection.circle(cap_od/2)-sl).extrude(h) ^ (Manifold.cylinder(h-ch,cap_od/2)+Manifold.cylinder(ch,cap_od/2,cap_od/2-ch).translate([0,0,h-ch]))
m=Manifold.cylinder(fl_t,fl_d/2)+plug.translate([0,0,fl_t])
m-=Manifold.cylinder(total+2,th_d/2).translate([0,0,-1])
m-=Manifold.cylinder(0.5,th_d/2+0.5,th_d/2).translate([0,0,-0.01])          # lead-in for the screw
print(m.status(),round(m.volume()/1000,1),'cm3')
me=m.to_mesh(); w=trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
w.export('stl/triton-cap-skruv.stl'); print(w.bounds.tolist())
