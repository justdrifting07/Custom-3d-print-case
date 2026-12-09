import cadquery as cq, math, pathlib, json
from cadquery import exporters
P=pathlib.Path(__file__).parent
parts={}
def box(w,d,h,x=0,y=0,z=0): return cq.Workplane('XY').box(w,d,h,centered=(True,True,False)).translate((x,y,z))
def save(n,s):
 s=s.val() if isinstance(s,cq.Workplane) else s
 assert s.isValid(),n
 exporters.export(s,str(P/(n+'.step'))); exporters.export(s,str(P/(n+'.stl')),tolerance=.12,angularTolerance=.15);parts[n]=s
# old ATX drawing candidate pattern, board rear edge y=-121.92. not actual motherboard verified.
holes=[(-152.4+(.65+x)*25.4,-121.92+(.4+y)*25.4) for x,y in [(0,0),(3.1,0),(4.9,0),(11.1,.9),(0,6.1),(4.9,6.1),(11.1,6.1),(0,8.95),(4.9,8.95),(11.1,8.95)]]
# skeletal flat fit gauge; rails cover all hole points
s=box(305,244,2).cut(box(277,216,3,z=-.5))
for x in [-135.89,-57.15,-11.43,146.56]: s=s.union(box(12,244,2,x))
for y in [-111.76,-88.9,43.18,115.57]: s=s.union(box(305,12,2,y=y))
for x,y in holes: s=s.cut(cq.Workplane('XY').center(x,y).circle(2.1).extrude(2))
save('01_ATX_candidate_fit_gauge',s)
# coupon with captive nut cavities from underside, washer and head recess on top
s=box(90,40,12)
for i,(dia,head,af) in enumerate([(3.4,6.0,5.8),(4.5,7.6,7.3),(5.5,9.0,8.3),(4.7,7.9,7.6)]):
 x=-33+22*i
 s=s.cut(cq.Workplane('XY').center(x,0).circle(dia/2).extrude(12))
 s=s.cut(cq.Workplane('XY').workplane(offset=8).center(x,0).circle(head/2).extrude(4))
 s=s.cut(cq.Workplane('XY').center(x,0).polygon(6,af/math.cos(math.pi/6)).extrude(4))
save('02_fastener_coupon',s)
# reinforced tray blank: 16mm plate, ribs 24mm. no motherboard holes pending gauge
s=box(320,280,16,z=-16).edges('|Z').fillet(16)
for x in [-100,100]: s=s.union(box(26,246,24,x,z=-40).edges('|Z').fillet(5))
for y in [-105,105]: s=s.union(box(226,24,24,y=y,z=-40).edges('|Z').fillet(5))
save('03_tray_blank_NOT_RELEASED',s)
# corner support geometry, 151.2 cavity, open fan; four corners with 6mm lip only
s=None
for x in [-1,1]:
 for y in [-1,1]:
  c=box(24,24,8,x*75,y*75).union(box(6,24,24,x*78.6,y*75,z=8)).union(box(24,6,24,x*75,y*78.6,z=8))
  s=c if s is None else s.union(c)
for x in [-1,1]: s=s.union(box(8,150,8,x*78.6))
for y in [-1,1]: s=s.union(box(150,8,8,y=y*78.6))
# use bottom perimeter rails outside fan envelope
save('04_PSU_corner_cradle_NOT_RELEASED',s)
# assembly envelopes, rotated tray, motherboard etc. coordinate front +Y; tray plane top z=0.
def tilt(o): return o.rotate((0,0,0),(1,0,0),-15)
# handle as swept circular-ish rectangular profile using sampled path, use union cylinders? create 2D rounded path via wire sweep
# continuous rear spine + crossbar using 2D path in XZ then rotate forward about X; geometry envelope only
# construct path with tangent arcs using workplane XZ, sweep rectangular profile along path
# side braces via polygon extrusion (x thickness)
for sign in [-1,1]:
 yz=[(122,-3),( -72,110),(-66,122),(128,9)]
 arm=cq.Workplane('YZ').polyline(yz).close().extrude(14).translate((sign*162-7,0,0))
 save('05_front_arm_'+str(sign)+'_NOT_RELEASED',arm)
# handle using smooth planar rounded U path, rear lean included via transform shear of sampled ring loft using ruled sections
pts=[]; X=162; Y=194; r=38
for i in range(12): pts.append((-X,-117+.4*(156*i/11),156*i/11))
for i in range(1,19):
 a=math.pi-math.pi/2*i/18; h=156+r*math.sin(a);pts.append((-X+r+r*math.cos(a),-117+.4*h,h))
for i in range(1,3): pts.append((-124+248*i/2,-117+.4*194,194))
for i in range(1,19):
 a=math.pi/2-math.pi/2*i/18;h=156+r*math.sin(a);pts.append((X-r+r*math.cos(a),-117+.4*h,h))
for i in range(1,12):
 h=156*(1-i/11);pts.append((X,-117+.4*h,h))
# use lofted wires oriented perpendicular to path, with constant section
import numpy as np
wires=[]
for i,p in enumerate(pts):
 p=np.array(p);d=np.array(pts[min(i+1,len(pts)-1)])-np.array(pts[max(i-1,0)]);d=d/np.linalg.norm(d);u=np.cross(d,[0,1,0]);u=u/np.linalg.norm(u);v=np.cross(d,u)
 # rounded rectangle sampled
 coords=[]
 for cx,cy,a in [(4.5,10,0),(-4.5,10,90),(-4.5,-10,180),(4.5,-10,270)]:
  for j in range(5):
   q=math.radians(a+90*j/4);coords.append(cq.Vector(*(p+u*(cx+2.5*math.cos(q))+v*(cy+2.5*math.sin(q)))))
 wires.append(cq.Wire.makePolygon(coords,close=True))
handle=cq.Solid.makeLoft(wires,True)
save('06_handle_envelope_NOT_RELEASED',handle)
# assembly envelope with estimated locations, not production
asm=cq.Assembly();asm.add(tilt(cq.Workplane(obj=parts['03_tray_blank_NOT_RELEASED'])),name='tray',color=cq.Color(.75,.77,.8))
for n in ['05_front_arm_-1_NOT_RELEASED','05_front_arm_1_NOT_RELEASED','06_handle_envelope_NOT_RELEASED']: asm.add(tilt(cq.Workplane(obj=parts[n])),name=n,color=cq.Color(.75,.77,.8))
for n,w,d,h,x,y,z in [('motherboard',304.8,243.84,1.6,0,0,10),('cooler',127,114,159,-51,-28,11.6),('GPU',285,40,112,0,88,12)]: asm.add(tilt(box(w,d,h,x,y,z)),name=n,color=cq.Color(.2,.24,.28))
asm.add(box(150,150,86,0,-153,-123),name='PSU_envelope',color=cq.Color(.15,.15,.17))
asm.add(cq.Workplane(obj=parts['04_PSU_corner_cradle_NOT_RELEASED']).translate((0,-153,-131)),name='cradle',color=cq.Color(.75,.77,.8))
asm.add(box(106,98,12,z=-72),name='dock_envelope',color=cq.Color(.5,.5,.5))
asm.save(str(P/'07_assembly_envelopes.step'))
# mass moment estimates and checks
m=[('tray_frame',2.5,0,0,0),('board',1.5,0,0,12),('cooler',1.35,-51,-28,91),('GPU',1.5,0,88,68),('PSU',1.8,0,-153,-80),('cables',.5,0,-70,-15)]
M=sum(q[1] for q in m);cg=[sum(q[1]*q[i] for q in m)/M for i in [2,3,4]]
report={'mass_kg':M,'approx_cg_mm_unrotated_assumption':cg,'dock_rear_clearance_to_PSU_mm':78-49,'PSU_rear_overhang_mm':228-140,'tray_nozzle_left_nominal_margin_mm':5,'candidate_holes_mm':holes,'parts':{n:{'valid':s.isValid(),'volume_mm3':s.Volume(),'bounds_mm':[s.BoundingBox().xlen,s.BoundingBox().ylen,s.BoundingBox().zlen]} for n,s in parts.items()}}
(P/'checks.json').write_text(json.dumps(report,indent=2))
print(report)
