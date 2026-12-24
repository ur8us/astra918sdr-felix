from geometry import *
def fan():
 # Indicative 5010 rotor and frame for clearance and orientation only.
 frame=poly(octagon(C-25,C+25,15,65,2.4),18,28)
 frame=cut(frame,[cyl(C,40,17,29,23.7)]+[cyl(x,y,17,29,2.1) for x,y in FAN])
 rotor=[cyl(C,40,18.3,27.6,10.7)]
 for i in range(7):
  b=poly([(C+u,40+v) for u,v in [(8,-3),(15,-4.5),(21,-6),(22.55,-4),(22.5,2),(20.5,7.5),(14,4.4),(9,4)]],20.5,24)
  b.rotate(V(C,40,0),V(0,0,1),i*360/7)
  rotor.append(b)
 return Part.makeCompound([frame,join(rotor[0],rotor[1:])])
def screw(x,y,z,length,up=False):
 # 0.5 washer below head and hex socket
 p=cyl(0,0,-length,.05,1.25).fuse(cyl(0,0,0,2.4,2.25))
 p=p.cut(poly([(1.16*cos(i*pi/3),1.16*sin(i*pi/3)) for i in range(6)],1.2,3))
 if up:p.rotate(V(),V(1,0,0),180)
 p.translate(V(x,y,z))
 return p
def hardware():
 screws=[screw(x,y,31.5,35) for x,y in HOLES]+[screw(x,y,17.5,18,True) for x,y in FAN]
 washers=[tube(x,y,31,31.5,2.85,1.35) for x,y in HOLES]+[tube(x,y,17.5,18,3.,1.35) for x,y in FAN]
 # Insert proxies at the pilot diameter (knurl displaces plastic).
 inserts=[tube(x,y,-4.08,-.08,1.55,1.25) for x,y in HOLES]+[tube(x,y,31.05,35.05,1.55,1.25) for x,y in FAN]
 return [('5010 fan (envelope)',fan(),(.095,.106,.125)),('M2.5 fasteners',Part.makeCompound(screws),(.29,.32,.355)),('Washers',Part.makeCompound(washers),STEEL),('Heat inserts',Part.makeCompound(inserts),(.82,.56,.18))]
