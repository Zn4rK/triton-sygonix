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
fit=0.05            # tongue in the cradle slot
tg_w=12.0           # tongue width across the flats
tg_up=3.6           # flat print face this far from the axis; the tongue is symmetric: +-tg_up
tg_t=4.0            # tongue thickness (along the tube axis)
# cradle: a round disc matching the motor's end face. No back plate - the wall is the back.
cr_d=48.0           # disc diameter (measured on the motor end)
cr_t=tg_t+0.2       # thickness = wall to motor face
cr_drop=2*tg_up+0.3 # the tongue comes in from the front, then drops its full height into the seat
cr_screws=[(0.0,17.5),(-15.16,-8.75),(15.16,-8.75)]   # 120 degrees apart on a 35 mm circle, all clear of the jig
scr_d=4.5
def tongue(w,up): return CrossSection.square([w,2*up],center=True)      # centred on the axis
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
floor=-(tg_up+fit/2); roof=tg_up+cr_drop+0.4
path=CrossSection.square([sw,roof-floor]).translate([-sw/2,floor])                       # seat
path+=CrossSection.square([cr_d,roof-(floor+cr_drop)]).translate([-sw/2,floor+cr_drop])    # entry channel to the front (+x)
path=path.offset(-0.6).offset(0.6).offset(0.6).offset(-0.6)
path+=CrossSection([[(cr_d/2-4,floor+cr_drop),(cr_d/2+1,floor+cr_drop-2.5),(cr_d/2+1,roof+2.5),(cr_d/2-4,roof)]])  # flared mouth
# cover plug: a solid piece that fills the entry channel and the gap above the seated
# tongue, so the opening is closed. Held by friction: two small ribs on its top edge
# press against the channel roof. Symmetric in thickness: flip it for the other wall.
cv_fit=0.03; cv_t=cr_t-0.2; cv_rib=0.25
yf=floor+cr_drop
cover=(path ^ CrossSection.circle(cr_d/2))-CrossSection.square([sw/2+0.05+20,tg_up+0.05+20]).translate([-20,-20])
# nothing may hang below the channel floor, or the plug catches on the seat's front wall
# when it slides in or out. Only the flared mouth goes lower.
cover-=CrossSection.square([cr_d/2-4+20,yf+20]).translate([-20,-20])
cover=cover.offset(-cv_fit)
for rx in (0.0,13.0):
    cover+=CrossSection.circle(0.6).translate([rx,roof-cv_fit-0.6+cv_fit+cv_rib])
# pry gap underneath: the plug's lower outer corner is cut at a slight angle, leaving a
# wedge-shaped gap against the holder's flared mouth (pry_gap at the rim, closing pry_len
# further in). Slip a small screwdriver in and lever the plug out.
pry_gap=1.0; pry_len=3.0
px=cr_d/2-pry_len; py=yf-0.5*(px-(cr_d/2-4))      # a point on the mouth's lower flare
cover-=CrossSection([[(px,py),(px,py-6),(cr_d/2+1,py-6),(cr_d/2+1,py-0.5*(pry_len+1)+pry_gap*(pry_len+1)/pry_len)]])
cover_m=cover.extrude(cv_t)
# mounting jig: its flat top goes against the ceiling, the holder's round rim sits in a
# full ring, and a key goes into the holder's opening (the slot the blind is pushed into)
# and fixes the rotation. It sets both the angle and the distance to the ceiling, the same
# on both walls. The key sits in the upper part of the seat, which has the same width on the
# motor side and the screw side, and it is symmetric - so one jig fits all four holders.
# All three screws can be driven with the jig in place. Pull it straight off afterwards.
jig_gap=8.0          # ceiling to the top of the holder: the lift needed to get the tongue in, plus a little
jig_w=cr_d+40.0; jig_face=2.0; jig_chord=14.0; jig_strip=16.0; jig_key_h=3.5
jig_ring=3.2; jig_grip=0.1
jig_top=cr_d/2+jig_gap
def make_jig(key,key_bottom):
    band=CrossSection.square([jig_w,jig_top-jig_chord]).translate([-jig_w/2,jig_chord])
    strip=CrossSection.square([jig_strip,jig_chord-(key_bottom-0.5)]).translate([-jig_strip/2,key_bottom-0.5])
    face=band+strip-CrossSection.circle(5.0).translate([cr_screws[0][0],cr_screws[0][1]])
    # a full ring around the holder carries it: push the holder into the jig from the wall side.
    # Three small ribs inside the ring grip the rim so it stays put.
    ledge=(band+CrossSection.circle(cr_d/2+0.15+jig_ring))-CrossSection.circle(cr_d/2+0.15)
    for a in (90,210,330):
        ledge+=CrossSection.circle(0.6).translate([(cr_d/2+0.6-jig_grip)*math.cos(math.radians(a)),(cr_d/2+0.6-jig_grip)*math.sin(math.radians(a))])
    # the ring goes all the way down to the print bed, so nothing starts in mid-air
    ring=ledge-band     # ring and grip ribs, without the band (the face plate already covers that)
    return face.extrude(jig_face)+ring.extrude(jig_face)+ledge.extrude(cr_t).translate([0,0,jig_face])+key.extrude(jig_key_h).translate([0,0,jig_face])
jig_key_y=1.35       # the key starts here, just above the step in the screw-side seat
key=CrossSection.square([sw-0.3,(roof-0.15)-jig_key_y]).translate([-(sw-0.3)/2,jig_key_y]).offset(-0.7).offset(0.7)
jig_m=make_jig(key,jig_key_y)
cradle=(CrossSection.circle(cr_d/2)-path).extrude(cr_t)
for (sx,sy) in cr_screws:
    cradle-=Manifold.cylinder(cr_t+2,scr_d/2).translate([sx,sy,-1])
    cradle-=Manifold.cylinder(2.3,scr_d/2,scr_d/2+2.3).translate([sx,sy,cr_t-2.29])
def drill(m,t):
    for (sx,sy) in cr_screws:
        m-=Manifold.cylinder(t+2,scr_d/2).translate([sx,sy,-1])
        m-=Manifold.cylinder(2.3,scr_d/2,scr_d/2+2.3).translate([sx,sy,t-2.29])
    return m
# ---- screw side: the tube's end cap carries a socket head cap screw whose smooth cylindrical
# head is the axle. It lies in a U-shaped seat in this holder and turns there.
hd_d=7.8; hd_h=4.9          # head diameter and height, measured (M5, 10 mm thread)
sc_t=hd_h+0.2               # holder thickness = wall to the cap's end face
sc_r=hd_d/2+0.1             # seat radius
sc_yf=3.3                   # top of the front wall = channel floor; lift needed is sc_yf+sc_r
sc_roof=sc_yf+hd_d+0.4
sc_step=1.2                 # above this height the seat is as wide as the motor side's, so the same jig key fits
spath=CrossSection.circle(sc_r)+CrossSection.square([2*sc_r,sc_roof]).translate([-sc_r,0])
spath+=CrossSection.square([sw,sc_roof-sc_step]).translate([-sw/2,sc_step])
spath+=CrossSection.square([cr_d,sc_roof-sc_yf]).translate([-sc_r,sc_yf])
spath=spath.offset(-0.6).offset(0.6).offset(0.6).offset(-0.6)
spath+=CrossSection([[(cr_d/2-4,sc_yf),(cr_d/2+1,sc_yf-2.5),(cr_d/2+1,sc_roof+2.5),(cr_d/2-4,sc_roof)]])
scradle=drill((CrossSection.circle(cr_d/2)-spath).extrude(sc_t),sc_t)
# its cover plug: clears the head from above (0.35 mm) and has the same ribs and pry gap
scover=(spath ^ CrossSection.circle(cr_d/2))-CrossSection.square([sc_r+0.4+20,hd_d/2+0.35+20]).translate([-20,-20])
# nothing may hang below the channel floor, or the plug cannot slide in from the front
# (the widened upper seat used to leave a tab there). Only the flared mouth goes lower.
scover-=CrossSection.square([cr_d/2-4+20,sc_yf+20]).translate([-20,-20])
scover=scover.offset(-cv_fit)
for rx in (0.0,13.0):
    scover+=CrossSection.circle(0.6).translate([rx,sc_roof-0.6+cv_rib])
spy=sc_yf-0.5*(px-(cr_d/2-4))
scover-=CrossSection([[(px,spy),(px,spy-6),(cr_d/2+1,spy-6),(cr_d/2+1,spy-0.5*(pry_len+1)+pry_gap*(pry_len+1)/pry_len)]])
scover_m=scover.extrude(sc_t-0.2)
def insertion_check(name,cov2d,hold_path,obstacle,ribs_y):
    solid=CrossSection.circle(cr_d/2)-hold_path             # holder material
    body=cov2d ^ CrossSection.square([80,ribs_y+40]).translate([-40,-40])   # ignore the friction ribs on top
    worst=0
    for i in range(0,61):
        d=i*0.5
        moved=body.translate([d,0])
        worst=max(worst,(moved ^ solid).area(),(moved ^ obstacle).area())
    print('insertion',name,'worst overlap mm2:',round(worst,3))
insertion_check('motor',cover,path,tongue(tg_w,tg_up),roof-0.2)
insertion_check('screw',scover,spath,CrossSection.circle(hd_d/2),sc_roof-0.2)
print(plug.status(),cradle.status(),cover_m.status(),scradle.status(),scover_m.status(),jig_m.status(),len(cover_m.decompose()),len(scover_m.decompose()),'wall to motor face',cr_t,'parts',len(cradle.decompose()))
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
pp=plug.rotate([-90,0,0]); bb=pp.bounding_box(); pp=pp.translate([-bb[0],-bb[1],-bb[2]])
tm(pp).export('stl/triton-vaggplugg.stl'); tm(cover_m).export('stl/triton-vagghallare-lock.stl'); tm(jig_m).export('stl/triton-vagghallare-jigg.stl'); print('jig',tm(jig_m).bounds.tolist()); tm(cradle).export('stl/triton-vagghallare-a.stl'); tm(cradle.mirror([1,0,0])).export('stl/triton-vagghallare-b.stl')
tm(scradle).export('stl/triton-vagghallare-skruv-a.stl'); tm(scradle.mirror([1,0,0])).export('stl/triton-vagghallare-skruv-b.stl'); tm(scover_m).export('stl/triton-vagghallare-skruv-lock.stl')
print(tm(pp).bounds.tolist(),tm(cradle).bounds.tolist())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,axs=plt.subplots(1,3,figsize=(16,5.2))
def fill(ax,cs,col,dx=0,dy=0):
    for poly in cs.to_polygons():
        p=np.array(poly); ax.fill(p[:,0]+dx,p[:,1]+dy,color=col if CrossSection([poly]).area()>0 else 'white')
tg=plug.slice(1)
fill(axs[0],cradle.slice(1),'#3b78c4'); fill(axs[0],tg,'#d9822b'); fill(axs[0],cover_m.slice(1),'#5fae5a')
axs[0].set_title('Motorsidan: hållare, pluggens tunga (orange), lock (grön)')
fill(axs[1],scradle.slice(1),'#3b78c4'); fill(axs[1],CrossSection.circle(hd_d/2),'#d9822b'); fill(axs[1],scover_m.slice(1),'#5fae5a')
axs[1].set_title('Skruvsidan: hållare, skruvskalle (orange), lock (grön)')
fill(axs[2],jig_m.slice(jig_face+1),'#8a8f98'); fill(axs[2],scradle.slice(1),'#3b78c4'); fill(axs[2],jig_m.slice(jig_face+1) ^ CrossSection.circle(cr_d/2-1),'#8a8f98')
axs[2].plot([-60,60],[jig_top,jig_top],color='#d9822b',lw=5)
axs[2].set_title('Jiggen i skruvsidans hållare, nyckel i öppningen')
for a in axs: a.set_aspect('equal'); a.set_xlabel('mm')
axs[0].set_xlim(-27,27); axs[1].set_xlim(-27,27); axs[2].set_xlim(-50,50); axs[2].set_ylim(-30,36)
plt.tight_layout(); plt.savefig('/home/claude/vaggfaste-preview.png',dpi=80)
