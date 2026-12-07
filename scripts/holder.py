# Ceiling holder: the metal bracket's top flange slides in from the front and
# drops onto two bumps that sit in the flange's existing screw slots.
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(64)
# bracket, measured
fl_w=48.15              # flange width, along the slide direction (y)
fl_t=1.63               # sheet thickness
slot_w=4.36; slot_l=12.57
# bracket, ESTIMATED from photos - measure!
fl_d=26.0               # flange depth from the vertical plate's inner face to the free edge (x)
slot_y=7.5              # slot centre from the flange's front and back edge
slot_x=13.5             # slot centre from the vertical plate's inner face
corner=3.5              # keep-out next to the vertical plate (bend radius)
# holder
c=0.3; top=4.0; bump=1.0; bot=2.4; wall=3.0; ear=16.0; lead=2.5
leg_t=1.6; leg_h=25.0   # wall leg (set leg_t=0 to drop it)
def build(leg_t=leg_t, ear=ear, screws=True):
    gap=fl_t+bump+0.25
    H=top+gap+bot
    xw=-(fl_t+c)            # where the wall leg's inner face is
    x0=xw-leg_t; x1=fl_d+c; x2=x1+wall+ear; y1=fl_w+c+wall
    def box(xa,xb,ya,yb,za,zb): return Manifold.cube([xb-xa,yb-ya,zb-za]).translate([xa,ya,za])
    def yz(poly,xa,xb):
        cs=CrossSection([poly]); assert cs.area()>0, poly
        return cs.extrude(xb-xa).rotate([90,0,90]).translate([xa,0,0])
    m =box(x0,x2,-lead,y1,H-top,H)                          # top plate against the ceiling
    m+=box(x1,x2,-lead,y1,0,H)                              # inner side wall + screw ear
    m+=box(corner,x1,fl_w+c,y1,0,H)                         # back stop
    m+=yz([(-lead+1,bot),(-lead,bot-1),(-lead,0),(y1,0),(y1,bot)],corner,x1)   # bottom plate with lead-in
    if leg_t>0: m+=box(x0,xw,-lead,y1,H-leg_h,H)            # wall leg
    # bumps for the two slots: ramp towards the front, steep face towards the back
    for yc in (slot_y, fl_w-slot_y):
        m+=yz([(yc+1.8,bot-0.01),(yc+1.4,bot+bump),(yc+0.6,bot+bump),(yc-1.8,bot-0.01)],slot_x-4.5,slot_x+4.5)
    if screws:
      # screws near the wall: countersunk in the top plate, access holes through the bottom plate
      for y in (18.0, fl_w-18.0):
          xs=9.0
          m-=Manifold.cylinder(top+2,2.25).translate([xs,y,H-top-1])
          m-=Manifold.cylinder(2.2,4.4,2.25).translate([xs,y,H-top-0.01])
          m-=Manifold.cylinder(bot+2,4.75).translate([xs,y,-1])
      # screws in the ear, heads recessed from below
      for y in (10.0, fl_w-10.0):
          xs=x1+wall+ear/2
          m-=Manifold.cylinder(H+2,2.25).translate([xs,y,-1]); m-=Manifold.cylinder(H-4.0,4.5).translate([xs,y,-0.01])

    return m,H,gap,xw,x0,x1,x2,y1

m,H,gap,xw,x0,x1,x2,y1=build()
def box(xa,xb,ya,yb,za,zb): return Manifold.cube([xb-xa,yb-ya,zb-za]).translate([xa,ya,za])
if __name__=="__main__":
    print(m.status(),round(m.volume()/1000,1),'cm3','H',round(H,2),'gap',round(gap,2))
    def tm(m):
        me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
    def printable(m):  # stand on the back stop, front opening up
        r=m.rotate([-90,0,0]); b=r.bounding_box(); return r.translate([-b[0],-b[1],-b[2]])
    tm(printable(m)).export('stl/triton-takhallare-a.stl')
    tm(printable(m.mirror([1,0,0]))).export('stl/triton-takhallare-b.stl')
    t=build(leg_t=0, ear=8.0, screws=False)[0]
    print('test',t.status(),tm(printable(t)).bounds.tolist()); tm(printable(t)).export('stl/triton-takhallare-test.stl')
    print(tm(printable(m)).bounds.tolist())
    def v(*a): return round((m^box(*a)).volume(),3)
    print('gap empty',v(4,25,-2,48,bot+bump+0.05,H-top-0.05),'plate slot empty',v(xw+0.05,3.4,-2,51,H-leg_h,H-top-0.05),'bump',v(10,17,slot_y+0.7,slot_y+1.3,bot+0.1,bot+0.9),'/3.36')
    # 2D drawings: section across the slide direction, and a view from below
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig,axs=plt.subplots(1,2,figsize=(12,5))
    for poly in m.rotate([90,0,0]).slice(25.0).to_polygons():
        p=np.array(poly); axs[0].fill(p[:,0],-p[:,1],color='#3b78c4')
    br=np.array([(-fl_t,bot+fl_t),(fl_d,bot+fl_t),(fl_d,bot),(0,bot),(0,bot-26),(-fl_t,bot-26),(-fl_t,bot+fl_t)])
    axs[0].plot(br[:,0],br[:,1],color='#d9822b',lw=2)
    axs[0].set_title('Snitt tvärs skjutriktningen (tak uppåt, vägg till vänster)\norange = metallfästet på plats'); axs[0].set_aspect('equal')
    for poly in m.slice(bot-0.3).to_polygons():
        p=np.array(poly); axs[1].fill(p[:,0],p[:,1],color='#3b78c4' if CrossSection([poly]).area()>0 else 'white')
    for poly in m.slice(bot+0.5).to_polygons():
        p=np.array(poly)
        if p[:,0].max()<x1-1 and p[:,0].min()>corner+1: axs[1].fill(p[:,0],p[:,1],color='#12335e')
    axs[1].set_title('Underifrån genom bottenplattan (fram = nedåt)\nmörkt = kullar, vitt = skruvhål'); axs[1].set_aspect('equal')
    for a in axs: a.set_xlabel('mm från plåtens insida')
    plt.tight_layout(); plt.savefig('/home/claude/hallare-preview.png',dpi=85)
