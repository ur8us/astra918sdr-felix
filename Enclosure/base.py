from geometry import *
FLOOR=-5.4
def build():
 # Open-ended saddle. Nothing traps the panels after the cap is removed.
 s=hull(Z0,SEAM,1.65)
 s=cut(s,[box(-2,W+2,-10,90,FLOOR,2)])
 lip=box(-10,65,END,-.5,Z0+1,PZ).common(hull(-7,PZ))
 s=join(s,both(lip))
 s=cut(s,both(box(PX-SLOT,W-PX+SLOT,-8,-.5,PZ,0)))
 bosses=[]; holes=[]
 for x,y in HOLES:
  bosses.append(cyl(x,y,FLOOR-.25,-2.5,3.55).fuse(Part.makeCone(3.55,2.60,1.2,V(x,y,-2.5))).fuse(cyl(x,y,-1.3,0,2.6)))
  holes.append(cyl(x,y,-5.3,.5,PILOT/2).fuse(Part.makeCone(PILOT/2,1.87,.32,V(x,y,-.28))))
 s=join(s,bosses)
 # Dished shadow lines, uninterrupted floor beneath the electronics
 for x,X in [(EDGE-1,EDGE+.9),(W-EDGE-.9,W-EDGE+1)]:
  holes.append(side([(7,-4.7),(73,-4.7),(71.5,-3.2),(8.5,-3.2)],x,X))
 return validate(cut(s,holes),'Base')
