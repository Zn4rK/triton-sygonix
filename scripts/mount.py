# Wall mount: a splined plug that goes into the socket in the motor's end face,
# and a wall cradle with an open-top slot that the plug's tongue drops into.
import numpy as np, trimesh, math
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(96)
# socket in the motor's end face: a round hole with 8 lobes
sp_major=11.20      # across opposite lobes (measured)
sp_lobe=2.47        # lobe width (measured)
sp_minor=8.8        # across the inward teeth between the lobes - ESTIMATED from photo
sp_len=16.0         # plug length in the socket (socket is 18 deep, measured)
fit_d=0.2           # clearance on the diameters
fit_w=0.12          # clearance on the tooth width
# plug
fit=0.3             # tongue in the cradle slot
tg_w=12.0           # tongue width across the flats
tg_up=3.6           # flat print face: this far above the axis, on tongue and spline alike
tg_t=5.0            # tongue thickness (along the tube axis)
# cradle: a round disc matching the motor's end face. No back plate - the wall is the back.
cr_d=48.0           # disc diameter (measured on the motor end)
cr_t=tg_t+0.2       # thickness = wall to motor face
cr_drop=4.0         # the tongue comes in from the front, then drops this far into its seat
cr_screws=[(0.0,-16.0),(-15.0,3.0),(5.0,17.0)]   # the first one sits on the centre line
scr_d=4.5
def tongue(w,up): return CrossSection.square([w,w/2+up]).translate([-w/2,-w/2])
def spline():
    rc=(sp_minor-fit_d)/2; rm=(sp_major-fit_d)/2; w=sp_lobe-fit_w
    cs=CrossSection.circle(rc)
    for a in (45,135,180,225,315):          # degrees from the print face (+y)
        cs+=CrossSection.square([w,rm]).translate([-w/2,0]).rotate(-a)
    # the two sideways teeth get a 45 degree underside so they print without support
    ri=rc-0.2
    side=CrossSection([[(0,-w/2),(rm,-w/2),(rm,w/2-(rm-ri)),(ri,w/2),(0,w/2)]])
    cs+=side+side.mirror([1,0])
    return cs ^ CrossSection.circle(rm) ^ CrossSection.square([40,40]).translate([-20,-40+tg_up])
plug=tongue(tg_w,tg_up).offset(-0.6).offset(0.6).extrude(tg_t)+spline().extrude(sp_len).translate([0,0,tg_t])
plug=plug ^ (Manifold.cylinder(tg_t+sp_len-0.6,20)+Manifold.cylinder(0.6,(sp_major-fit_d)/2,(sp_major-fit_d)/2-0.6).translate([0,0,tg_t+sp_len-0.6]))
sw=tg_w+fit
floor=-sw/2; roof=tg_up+cr_drop+0.4
path=CrossSection.square([sw,roof-floor]).translate([-sw/2,floor])                       # seat
path+=CrossSection.square([cr_d,roof-(floor+cr_drop)]).translate([-sw/2,floor+cr_drop])    # entry channel to the front (+x)
path=path.offset(-0.6).offset(0.6).offset(0.6).offset(-0.6)
path+=CrossSection([[(cr_d/2-4,floor+cr_drop),(cr_d/2+1,floor+cr_drop-2.5),(cr_d/2+1,roof+2.5),(cr_d/2-4,roof)]])  # flared mouth
# cover plug: fills the entry channel and the gap above the seated tongue, so the
# opening is closed and the tongue cannot lift out. A spring arm with a bump clicks
# into a groove in the channel floor. Symmetric in thickness: flip it for the other wall.
cv_fit=0.2; cv_t=cr_t-0.2; bump_x=9.0; bump_h=0.35
yf=floor+cr_drop
groove=CrossSection.circle(0.55).translate([bump_x,yf])
cover=(path ^ CrossSection.circle(cr_d/2))-CrossSection.square([sw/2+0.05+20,tg_up+0.05+20]).translate([-20,-20])
cover=cover.offset(-cv_fit)
arm_t=1.6; x_in=sw/2+cv_fit
cover-=CrossSection.square([cr_d/2-4.5-x_in+1,0.8]).translate([x_in-1,yf+cv_fit+arm_t])        # slit above the spring arm
cover+=CrossSection.circle(0.45).translate([bump_x,yf+cv_fit+0.45-cv_fit-bump_h+0.0]) ^ CrossSection.square([2,2]).translate([bump_x-1,yf-1])
cover_m=cover.extrude(cv_t)
# levelling jig: a small cradle. Its flat bottom rests on a spirit level held against
# the wall, the holder's round rim sits in the arc, and a tongue shaped like the seat
# goes into the holder's slot and fixes the rotation. Symmetric, so one jig fits both
# holders. All three screws stay reachable (hole in the jig over the bottom one).
jig_base=-29.0; jig_w=44.0; jig_face=2.0; jig_chord=-10.0; jig_strip=16.0; jig_key_h=4.0
band=CrossSection.square([jig_w,jig_chord-jig_base]).translate([-jig_w/2,jig_base])
strip=CrossSection.square([jig_strip,roof+0.5-jig_chord]).translate([-jig_strip/2,jig_chord])
face=band+strip-CrossSection.circle(4.75).translate([cr_screws[0][0],cr_screws[0][1]])
ledge=band-CrossSection.circle(cr_d/2+0.15)
key=CrossSection.square([sw-0.3,(roof-0.15)-(floor+0.15)]).translate([-(sw-0.3)/2,floor+0.15]).offset(-0.7).offset(0.7)
jig_m=face.extrude(jig_face)+ledge.extrude(cr_t).translate([0,0,jig_face])+key.extrude(jig_key_h).translate([0,0,jig_face])
path+=groove
cradle=(CrossSection.circle(cr_d/2)-path).extrude(cr_t)
for (sx,sy) in cr_screws:
    cradle-=Manifold.cylinder(cr_t+2,scr_d/2).translate([sx,sy,-1])
    cradle-=Manifold.cylinder(2.3,scr_d/2,scr_d/2+2.3).translate([sx,sy,cr_t-2.29])
print(plug.status(),cradle.status(),cover_m.status(),len(cover_m.decompose()),'wall to motor face',cr_t,'parts',len(cradle.decompose()))
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
pp=plug.rotate([-90,0,0]); bb=pp.bounding_box(); pp=pp.translate([-bb[0],-bb[1],-bb[2]])
tm(pp).export('stl/triton-vaggplugg.stl'); tm(cover_m).export('stl/triton-vagghallare-lock.stl'); tm(jig_m).export('stl/triton-vagghallare-jigg.stl'); print('jig',tm(jig_m).bounds.tolist()); tm(cradle).export('stl/triton-vagghallare-a.stl'); tm(cradle.mirror([1,0,0])).export('stl/triton-vagghallare-b.stl')
print(tm(pp).bounds.tolist(),tm(cradle).bounds.tolist())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,axs=plt.subplots(1,2,figsize=(11,5.2))
def fill(ax,cs,col,dx=0,dy=0):
    for poly in cs.to_polygons():
        p=np.array(poly); ax.fill(p[:,0]+dx,p[:,1]+dy,color=col if CrossSection([poly]).area()>0 else 'white')
tg=plug.slice(1)
fill(axs[0],cradle.slice(1),'#3b78c4'); fill(axs[0],tg,'#d9822b'); fill(axs[0],cover_m.slice(1),'#5fae5a')
axs[0].set_title('Vägghållare sedd längs röret\norange = pluggens tunga, grön = täckpluggen')
fill(axs[1],jig_m.slice(jig_face+1),'#8a8f98'); fill(axs[1],cradle.slice(1),'#3b78c4'); axs[1].plot([-45,45],[jig_base,jig_base],color='#d9822b',lw=5)
axs[1].set_title('Jigg (grå) vilar på ett vattenpass (orange)\ntunga i hållarens spår'); axs[1].set_ylim(-34,27)
for a in axs: a.set_aspect('equal'); a.set_xlabel('mm'); a.set_xlim(-34,34)
plt.tight_layout(); plt.savefig('/home/claude/vaggfaste-preview.png',dpi=85)
