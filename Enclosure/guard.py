from geometry import *
HEIGHT=5.8
def ring(r,w,h):
 return tube(C,40,0,h,r,r-w)
def build():
 # Ø46.9 air port. Stiffened swept-spoke guard and four independent sockets.
 s=ring(26.0,2.55,2.45)
 parts=[];holes=[]
 for x,y in FAN:
  u=(x-C)/20;v=(y-40)/20
  pts=[(C+u*a,40+v*b) for a,b in [(11,21.5),(15.5,23.9),(21.7,23.9),(23.9,21.7),(23.9,15.5),(21.5,11)]]
  parts.append(poly(pts,0,2.45).fuse(cyl(x,y,0,HEIGHT,3.8)))
  holes.append(cyl(x,y,-.1,5.15,PILOT/2).fuse(Part.makeCone(1.86,PILOT/2,.32,V(x,y,0))))
 for i in range(8):
  a=i*pi/4
  parts.append(poly([(C+r*cos(a+t),40+r*sin(a+t)) for r,t in [(7,-.15),(15,.02),(24.5,.32),(24.5,.415),(15,.16),(7,.13)]],0,2.15))
 parts.extend([ring(14.55,1.35,2.0),ring(20.05,1.35,2.0),cyl(C,40,0,2.75,8)])
 s=cut(join(s,parts),holes)
 # Recessed delta mark.
 mark=[(C+x,40+y) for x,y in [(-5.65,-4),(-.75,5.25),(1.2,5.25),(5.65,-4),(2.8,-4),(.1,2.12),(-2.85,-4)]]
 s=cut(s,[poly(mark,2,3),poly([(C-1.6,36),(C,39.6),(C+1.6,36)],2,3)])
 s.translate(V(0,0,TOP))
 return validate(s,'Guard')
