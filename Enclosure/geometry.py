"""Felix enclosure. Millimetres; front is -Y, PCB underside Z=0."""
import FreeCAD as App, Part, os, math
from math import sin,cos,pi
V=App.Vector
W,L=50.5,80.
C=W/2
HOLES=[(x,y) for x in (3.,W-3) for y in (3.,L-3)]
FAN_PITCH=40.
FAN=[(C+x,40+y) for x in (-FAN_PITCH/2,FAN_PITCH/2) for y in (-FAN_PITCH/2,FAN_PITCH/2)]
PILOT=3.10 # M2.5 heat set insert, 3.5 OD x 4 long
THRU=3.0
CONTACT=1.80 # includes soft shim
ROOF=28.
TOP=31.
Z0=-8.
SEAM=-1.
EDGE=-7.75
END=-5.5
SLOT=.30
PANEL_T=2.4
PANEL_IN=.8
PX=-4.25
PZ=-4.
GRAPHITE=(.115,.145,.19)
SLATE=(.225,.275,.34)
INK=(.065,.08,.105)
FIRE=(1.,.32,.055)
ICE=(.94,.965,.99)
STEEL=(.52,.59,.65)
def box(x,X,y,Y,z,Z):
 return Part.makeBox(X-x,Y-y,Z-z,V(x,y,z))
def cyl(x,y,z,Z,r):
 return Part.makeCylinder(r,Z-z,V(x,y,z))
def tube(x,y,z,Z,r,t):
 return cyl(x,y,z,Z,r).cut(cyl(x,y,z-.1,Z+.1,t))
def wire(pts):
 v=[V(*p) for p in pts]
 return Part.makePolygon(v+[v[0]])
def poly(pts,z,Z):
 return Part.Face(wire([(x,y,z) for x,y in pts])).extrude(V(0,0,Z-z))
def side(pts,x,X):
 return Part.Face(wire([(x,y,z) for y,z in pts])).extrude(V(X-x,0,0))
def octagon(x,X,y,Y,c):
 return [(x+c,y),(X-c,y),(X,y+c),(X,Y-c),(X-c,Y),(x+c,Y),(x,Y-c),(x,y+c)]
def hull(z,Z,bevel=0):
 def section(d,h):
  return wire([(x,y,h) for x,y in octagon(EDGE+d,W-EDGE-d,END+d,L-END-d,4.4-.58*d)])
 if not bevel:return poly(octagon(EDGE,W-EDGE,END,L-END,4.4),z,Z)
 return Part.makeLoft([section(bevel,z),section(0,z+bevel),section(0,Z)],True,True)
def other(s):
 t=s.copy();t.rotate(V(C,40,0),V(0,0,1),180);return t
def both(s):
 return [s,other(s)]
def join(s,items):
 return s.multiFuse(items).removeSplitter() if items else s
def cut(s,items):
 return s.cut(items).removeSplitter() if items else s
def glyphs(s,x,y,h,mw,z,Z,italic=False):
 font='DejaVuSans-Bold'+('Oblique' if italic else '')+'.ttf'
 path=os.environ.get('FELIX_FONT_DIR',os.path.join(os.path.dirname(__file__),'fonts')+os.sep)
 groups=Part.makeWireString(s,path,font,h,.14)
 faces=[Part.makeFace(g,'Part::FaceMakerBullseye') for g in groups if g]
 b=Part.makeCompound(faces).BoundBox
 scale=min(mw/b.XLength,h/b.YLength)
 out=[]
 for face in faces:
  face.scale(scale)
  face.translate(V(x-b.Center.x*scale,y-b.Center.y*scale,z))
  out.append(face.extrude(V(0,0,Z-z)))
 return out
def validate(s,name):
 if not s.isValid() or len(s.Solids)!=1 or s.Volume<1:raise ValueError((name,s.isValid(),len(s.Solids),s.Volume))
 return s.Solids[0]
