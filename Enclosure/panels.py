from geometry import *
# Design in panel-local XY with the inside against the build plate.
def build(rear):
 s=box(PX,W-PX,PZ,27.65,0,PANEL_T)
 z=PANEL_T-.08;Z=PANEL_T+.6
 def hole(x,X,y,Y,c=.5):
  return poly(octagon(x,X,y,Y,c),-1,4)
 white=[];orange=[]
 if rear:
  # Viewed from the rear: SMA, DC, BNC. X increases to viewer's right.
  s=cut(s,[cyl(W-40,7.99,-1,4,5.05),hole(W-34.4,W-23.6,.6,13.2,.36),hole(W-21.15,W-4.85,-.95,15.65,1.35)])
  for name,x,w,h in [('RX IN',10,11.8,16.9),('DC IN',22.4,11.6,16.9),('HF TX/RX',38.6,19.5,18.55)]:
   white+=glyphs(name,x,h,2.65,w,z,Z)
  for x,X,h in [(4.8,15.2,14.4),(17.4,27.4,14.4),(31,46.2,16.45)]:
   orange.append(poly([(x,h),(X-.8,h),(X,h+.64),(x+.8,h+.64)],z,Z))
  orange+=glyphs('FELIX',C,22.25,2.55,13,z,Z,True)
  for x,X in [(1,16),(34.5,49.5)]:
   orange.append(poly([(x,21.7),(X,21.7),(X-1,22.8),(x+1,22.8)],z,Z))
 else:
  # One stepped opening avoids fragile slivers between USB, LEDs and IDC.
  s=cut(s,[poly([(5.8,1),(6.4,.4),(45.35,.4),(46,1.05),(46,10.95),(45.4,11.55),(24,11.55),(23.4,10.95),(20.2,10.95),(19.55,11.6),(19.55,12.65),(19,13.2),(6.4,13.2),(5.8,12.6)],-1,4)])
  white+=glyphs('USB',12.7,16.1,2.8,12,z,Z)
  white+=glyphs('AUX',35,16.1,2.8,12,z,Z)
  orange+=glyphs('ASTRA 918',C,21.35,3.95,32,z,Z,True)
  for d in [0,2.5,5]:
   for k in (1,-1):
    orange.append(poly([(C+k*(u+d),v) for u,v in [(17.2,19.5),(18.65,19.5),(20.3,23.2),(18.85,23.2)]],z,Z))
  for x in (12.7,35):
   orange.append(poly([(x-4,13.7),(x+4,13.7),(x+3.3,14.33),(x-3.3,14.33)],z,Z))
 for d in [0,2.5,5]:
  for k in (1,-1):
   orange.append(poly([(C+k*(u+d),v) for u,v in [(17,-2.85),(18.45,-2.85),(19.35,-1.5),(17.9,-1.5)]],z,Z))
 s=validate(join(s,white+orange),'Panel')
 s.rotate(V(),V(1,0,0),90);s.translate(V(0,-PANEL_IN,0))
 return other(s) if rear else s
