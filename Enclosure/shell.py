from geometry import *
VENT_WIDTH=3.65
def build():
 s=hull(SEAM,TOP)
 s=cut(s,[box(-2,W+2,-10,90,-3,ROOF)])
 # Top and side guide channels retain both interchangeable-width bezels.
 front=box(-3,W+3,END,1.3,24.8,ROOF+.2)
 s=join(s,both(front))
 s=cut(s,both(box(PX-SLOT,W-PX+SLOT,-3.2-SLOT,-PANEL_IN+SLOT,-2,ROOF)))
 webs=[];holes=[]
 for x,y in HOLES:
  # Strong stepped pillar with a narrow pad-contact end.
  col=cyl(x,y,CONTACT,12.5,2.60).fuse(Part.makeCone(2.6,3.4,1.2,V(x,y,12.5))).fuse(cyl(x,y,13.7,ROOF+.2,3.4))
  web=box(-2.2,x,y-2.55,y+2.55,13.7,ROOF+.2) if x<C else box(x,W+2.2,y-2.55,y+2.55,13.7,ROOF+.2)
  col=col.fuse(web).common(box(-4,55,-.20,80.20,1,29))
  if x>C and y<40:
   # J8 moulding comes within 2.40 of the bolt. Open the inboard side.
   col=col.cut(box(40,45.77,-1,7,0,12.2)).cut(box(44,47,2.20,3.8,0,12.2))
  webs.append(col)
  holes.append(cyl(x,y,0,TOP+1,THRU/2))
 s=join(s,webs)
 # Diamond-ended, swept louvres; short roof bridges in inverted print.
 for i in range(10):
  y=5.8+i*6.37
  a=VENT_WIDTH
  pts=[(y,5),(y+1.15,3.85),(y+a,3.85),(y+a+7.5,21.85),(y+a+6.35,23),(y+7.5,23)]
  holes.extend(both(side(pts,-10,0)))
 # Flanked airbanks, angular waist relief and two short silver-line recesses
 for p in [[(3,2),(4,1),(69.4,1),(78.5,22.9),(76.6,25),(11.3,25),(3,5.1)]]:
  holes.extend(both(side(p,EDGE-.2,EDGE+1.65)))
 for y in [0,2.5,5]:
  holes.extend(both(side([(y+1,14),(y+2.3,14),(y+6.4,23.5),(y+5.1,23.5)],EDGE-.1,EDGE+.9)))
 holes.append(cyl(C,40,26,32,23.45))
 for x,y in FAN:holes.append(cyl(x,y,26,32,THRU/2))
 # Directional pairs of brow vents and narrow engraved racing lines
 for i in range(3):
  y=1+i*3.9
  for sign in (-1,1):
   points=[(C+sign*x,y+d) for x,d in [(1,3.8),(15,0),(15,2.15),(1,5.95)]]
   holes.extend(both(poly(points,26,32)))
 for x in [EDGE+1.8,EDGE+4.1]:
  holes.extend(both(poly([(x,9),(x+1.1,10.1),(x+1.1,71),(x,69.9)],TOP-.65,32)))
 return validate(cut(s,holes),'Shell')
