import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments, JoinType
set_circular_segments(120)
# metal plate (mm), estimated from photo
R=11; core=9.2; neck_x=6.9; neck_hw=2.6; tip_x=9.5; tip_hw=4.35
hole_d=6.2; hole_f=4.8
def plate():
    arm=CrossSection([[(6.0,-neck_hw),(neck_x,-neck_hw),(tip_x,-tip_hw),(12,-tip_hw),(12,tip_hw),(tip_x,tip_hw),(neck_x,neck_hw),(6.0,neck_hw)]])
    s=CrossSection([[(core,0),(0,core),(-core,0),(0,-core)]])
    for a in (0,90,180,270): s+=arm.rotate(a)
    return s ^ CrossSection.circle(R)
def dd(d,f):
    return (CrossSection.circle(d/2) ^ CrossSection.square([d+1,f],center=True)).rotate(45)
if __name__=="__main__":
    clr=0.2; floor=1.0; depth=2.2; od=26
    pocket=plate().offset(clr+0.6,JoinType.Round).offset(-0.6,JoinType.Round)
    hole=dd(hole_d+0.2,hole_f+0.2)
    m=(CrossSection.circle(od/2)-hole).extrude(floor)+(CrossSection.circle(od/2)-pocket).extrude(depth).translate([0,0,floor])
    me=m.to_mesh(); t=trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
    print(m.status(),t.bounds.tolist(),round(t.volume,1)); t.export('triton-brickficka-test.stl')
    # overlay on photo
    from PIL import Image, ImageDraw
    im=Image.open('plate.png'); d=ImageDraw.Draw(im)
    s=42.9; cx,cy=576,564; th=np.radians(2.4)
    def draw(cs,col):
        for poly in cs.to_polygons():
            p=np.array(poly); x=p[:,0]*np.cos(th)-p[:,1]*np.sin(th); y=p[:,0]*np.sin(th)+p[:,1]*np.cos(th)
            pts=[(cx+s*a,cy+s*b) for a,b in zip(x,y)]; d.line(pts+[pts[0]],fill=col,width=3)
    draw(plate(),(0,255,0)); draw(dd(hole_d,hole_f),(0,255,255)); draw(pocket,(255,0,255))
    im.save('overlay.png')
