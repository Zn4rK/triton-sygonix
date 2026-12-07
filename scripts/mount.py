# Wall mount: a splined plug that goes into the socket in the motor's end face,
# and a wall cradle with an open-top slot that the plug's tongue drops into.
import numpy as np, trimesh, math
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(96)
# socket in the motor's end face (measured; which is which is ASSUMED)
sp_minor=7.47       # across opposite tooth tips of the star hole
sp_major=11.20      # across opposite notches
sp_n=8
# ESTIMATED - measure!
sp_len=17.0         # plug length in the socket (socket is 18 deep, measured)
sp_tooth=1.6        # tooth width
# plug
fit=0.3
tg_w=12.0           # tongue width across the flats
tg_up=3.3           # flat print face: this far above the axis, on tongue and spline alike
tg_t=5.0            # tongue thickness (along the tube axis)
# cradle
pl_w=46.0; pl_h=26.0; pl_t=3.0
blk_wall=5.0; blk_d=tg_t+0.2; blk_top=10.0
scr_x=17.5; scr_d=4.5
# The plug prints lying down on the flat at y=+tg_up, so the layers run along the axis.
# Teeth that would hang in the air in that position (top and the two sideways ones) are left out.
def tongue(w,up): return CrossSection.square([w,w/2+up]).translate([-w/2,-w/2])
def spline():
    cs=CrossSection.circle((sp_minor-fit)/2)
    for a in (45,135,180,225,315):          # degrees from straight up (+y)
        cs+=CrossSection.square([sp_tooth,(sp_major-fit)/2]).translate([-sp_tooth/2,0]).rotate(-a)
    return cs ^ CrossSection.circle((sp_major-fit)/2) ^ CrossSection.square([40,40]).translate([-20,-40+tg_up])
plug=tongue(tg_w,tg_up).offset(-0.6).offset(0.6).extrude(tg_t)+spline().extrude(sp_len).translate([0,0,tg_t])
plug=plug ^ (Manifold.cylinder(tg_t+sp_len-0.6,20)+Manifold.cylinder(0.6,(sp_major-fit)/2,(sp_major-fit)/2-0.6).translate([0,0,tg_t+sp_len-0.6]))
sw=tg_w+fit
plate=CrossSection.square([pl_w,pl_h],center=True).offset(-3).offset(3)
block=CrossSection.square([sw+2*blk_wall,sw/2+blk_wall+blk_top]).translate([-(sw/2+blk_wall),-(sw/2+blk_wall)])
slot=tongue(sw,blk_top+5).offset(-0.5).offset(0.5)+CrossSection.square([sw,10]).translate([-sw/2,blk_top-5])+CrossSection([[(-sw/2,blk_top-1.5),(sw/2,blk_top-1.5),(sw/2+1.5,blk_top+0.1),(-sw/2-1.5,blk_top+0.1)]])
cradle=plate.extrude(pl_t)+(block-slot).extrude(blk_d).translate([0,0,pl_t])
for sx in (-scr_x,scr_x):
    cradle-=Manifold.cylinder(pl_t+2,scr_d/2).translate([sx,0,-1])
    cradle-=Manifold.cylinder(1.6,scr_d/2,scr_d/2+1.6).translate([sx,0,pl_t-1.59])
print(plug.status(),cradle.status(),'wall to motor face',pl_t+blk_d)
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
pp=plug.rotate([-90,0,0]); bb=pp.bounding_box(); pp=pp.translate([-bb[0],-bb[1],-bb[2]])
tm(pp).export('stl/triton-vaggplugg.stl'); tm(cradle).export('stl/triton-vagghallare.stl')
print(tm(pp).bounds.tolist(),tm(cradle).bounds.tolist())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,axs=plt.subplots(1,3,figsize=(13,4.6))
def fill(ax,cs,col):
    for poly in cs.to_polygons():
        p=np.array(poly); ax.fill(p[:,0],p[:,1],color=col if CrossSection([poly]).area()>0 else 'white')
fill(axs[0],cradle.slice(pl_t/2),'#9fbfe6'); fill(axs[0],cradle.slice(pl_t+1),'#3b78c4'); fill(axs[0],plug.slice(1),'#d9822b')
axs[0].set_title('Vägghållare framifrån\norange = pluggens tunga på plats')
fill(axs[1],plug.slice(1),'#d9822b'); fill(axs[1],plug.slice(tg_t+2),'#7a4a12'); axs[1].set_title('Plugg: tunga (ljus) och splines (mörk)')
side=cradle.rotate([90,0,0]).slice(0.0)
for poly in side.to_polygons():
    p=np.array(poly); axs[2].fill(-p[:,1],p[:,0],color='#3b78c4')
for poly in plug.rotate([0,90,0]).slice(0.0).to_polygons():
    p=np.array(poly); axs[2].fill(p[:,1]*0+0,p[:,1],alpha=0)
ps=plug.rotate([90,0,0]).slice(0.0)
for poly in ps.to_polygons():
    p=np.array(poly); axs[2].fill(-p[:,1]+pl_t+0.1,p[:,0],color='#d9822b',alpha=0.85)
axs[2].axvline(0,color='k',lw=2); axs[2].set_title('Sett uppifrån: vägg till vänster (svart)\nmotorn ansluter till höger')
for a in axs: a.set_aspect('equal'); a.set_xlabel('mm')
plt.tight_layout(); plt.savefig('/home/claude/vaggfaste-preview.png',dpi=85)
