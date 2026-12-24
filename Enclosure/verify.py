"""Read back the delivered assembly and test the three straight removal paths."""
import os,sys,math,Mesh
sys.path.insert(0,os.getcwd())
from geometry import *
D=App.openDocument(os.path.abspath('Felix.FCStd'))
def get(n):
 return D.getObjectsByLabel(n)[0].Shape
def audit(a,b,name):
 if a.BoundBox.intersect(b.BoundBox):
  v=a.common(b).Volume
  assert abs(v)<0.0001,(name,v)
parts=['Base','Shell','Front','Rear','Guard']
for j,n in enumerate(parts):
 a=validate(get(n),n)
 p=App.openDocument(os.path.abspath('Print/'+n+'.FCStd'))
 b=validate(p.Objects[0].Shape,n)
 assert abs(a.Volume-b.Volume)<.001
 m=Mesh.Mesh(os.path.abspath('Print/'+n+'.stl'))
 assert m.isSolid() and abs(m.BoundBox.ZMin)<.002 and abs(abs(m.Volume)/a.Volume-1)<.01,(n,m.BoundBox,m.Volume)
 print(n,'volume %.2f mm3'%a.Volume,'STL closed and oriented',m.CountFacets,flush=True)
 for k in parts[:j]:audit(a,get(k),n+' '+k)
pcb=get('Astra918 PCB')
cc=[s for o in D.getObjectsByLabel('PCB  /  fit reference only')[0].Group for s in o.Shape.Solids]
print('Board',len(cc),'solids including envelopes',pcb.BoundBox,flush=True)
assert len(cc)==216
# Check both lenses in the saved document and the exported STEP. A shell
# without a solid can look present in the model report but disappear on import.
step=Part.read(os.path.abspath('Felix.step'))
for name,z,tip in [('D1 Red PTT LED',7.595,-2.4),('D8 Green LED',3.595,-3.02)]:
 led=validate(get(name),name)
 probe=V(21.73,tip+.1,z)
 assert led.isInside(probe,.0001,True),name
 match,=[s for s in step.Solids if s.BoundBox.isInside(probe) and s.isInside(probe,.0001,True)]
 assert match.isValid() and abs(match.Volume-led.Volume)<.001,name
 audit(led,get('Front'),name+' front clearance')
 print(name,'lens verified in FCStd and STEP',flush=True)
for x,y in HOLES:
 assert any(hasattr(e.Curve,'Radius') and abs(e.Curve.Radius-1.35)<.0001 and (e.Curve.Location-V(x,y,0)).Length<.001 for e in pcb.Edges)
 for n in ('Base','Shell'):
  audit(cyl(x,y,-4,33,1.25),get(n),'screw '+n)
for x,y in FAN:
 for n in ('Guard','Shell','5010 fan (envelope)'):
  audit(cyl(x,y,17,35.5,1.25),get(n),'fan screw '+n)
# Sweep panel apertures along Y using rectangular guaranteed-clear subregions.
# Each profile is a subset of its real opening, extended past the connector tip.
front=box(5.95,19.4,-12,-.79,.93,12.75).fuse(box(18.9,45.55,-12,-.79,1,10.89))
rear=box(5.05,20.95,80.79,99,.3,14.4).fuse(box(23.7,34.3,80.79,99,1.,12.8)).fuse(Part.makeCylinder(4.95,19,V(40,80.79,7.99),V(0,1,0)))
for cutout,n in [(front,'Front'),(rear,'Rear')]:
 audit(cutout,get(n),n+' aperture')
# Clearance envelopes for the moving hood. Above the posts the nearest metal is
# a fan screw at 15.1. Side walls lie outside X = [-2,52.5].
for i,s in enumerate(cc):
 b=s.optimalBoundingBox(False)
 assert b.XMin>-2 and b.XMax<52.5 and b.ZMax<15.1 and b.ZMin>-5.4,(i,b)
 if b.YMin<-.79 or b.YMax>80.79:
  tool=front if b.YMin<-.79 else rear
  block=box(-3,54,-13,-.79,-6,25) if b.YMin<-.79 else box(-3,54,80.79,100,-6,25)
  audit(s,block.cut(tool),'bezel slide '+str(i))
 # The two raised base lips are entirely below all projecting bodies and pins.
 assert b.ZMin>=-4
 for x,y in HOLES:
  dist=math.hypot(max(0,b.XMin-x,x-b.XMax),max(0,b.YMin-y,y-b.YMax))
  if dist>3.6:continue
  if b.ZMax>CONTACT:
   # Extend the constant lower post cross-section to 12.2. Any upper step starts
   # above nearby parts and rises away. No lateral movement required.
   if b.ZMax>12.2:assert b.ZMax<12.5 and not (x>C and y<40),(i,b)
   envelope=cyl(x,y,CONTACT,12.5,2.60)
   if x>C and y<40:envelope=envelope.cut(box(40,45.77,-1,7,0,13))
   audit(s,envelope,'post lift '+str(i))
  if b.ZMin<-.00001:
   # Boss cross section increases monotonically downward.
   audit(s,get('Base'),'base lift '+str(i))
print('Clear connector exit prisms, vertical hood lift and board lift. Four Ø2.7 holes verified.',flush=True)
for k in ('Shell','Base','Guard'):
 for n in ('M2.5 fasteners','5010 fan (envelope)','Washers','Heat inserts'):
  audit(get(k),get(n),k+' '+n)
print('Fasteners, fan and insert proxies clear. PASS',flush=True)
