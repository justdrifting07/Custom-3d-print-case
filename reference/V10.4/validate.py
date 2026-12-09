import cadquery as cq, trimesh, pathlib, json, math
p=pathlib.Path(__file__).parent
r=json.loads((p/'checks.json').read_text()); meshes={}
for f in p.glob('*.stl'):
 m=trimesh.load(f,force='mesh');meshes[f.name]={'watertight':bool(m.is_watertight),'volume_mm3':float(m.volume)}
r['mesh_checks']=meshes
# CAD boolean intersection on local coordinate envelopes
load=lambda n:cq.importers.importStep(str(p/(n+'.step'))).val()
box=lambda w,d,h,x,y,z:cq.Workplane('XY').box(w,d,h,centered=(True,True,False)).translate((x,y,z)).val()
components={'board':box(304.8,243.84,1.6,0,0,10),'cooler':box(127,114,159,-51,-28,11.6),'GPU':box(285,40,112,0,88,12)}
checks={}
for n in ['05_front_arm_-1_NOT_RELEASED','05_front_arm_1_NOT_RELEASED','06_handle_envelope_NOT_RELEASED']:
 s=load(n)
 for k,v in components.items(): checks[n+' vs '+k]=round(s.intersect(v).Volume(),3)
r['envelope_intersections_mm3']=checks
# CG transform hardware on tray, PSU remains horizontal; assumed frame center unrotated
m=[(2.5,0,0,0,True),(1.5,0,0,12,True),(1.35,-51,-28,91,True),(1.5,0,88,68,True),(1.8,0,-153,-80,False),(.5,0,-70,-15,False)]
t=math.radians(15); M=sum(a[0] for a in m); cg=[sum(w*x for w,x,y,z,q in m)/M,sum(w*(y*math.cos(t)+z*math.sin(t) if q else y) for w,x,y,z,q in m)/M,sum(w*(-y*math.sin(t)+z*math.cos(t) if q else z) for w,x,y,z,q in m)/M];r['cg_world_estimate_mm']=cg
r['nominal_static_moment_about_dock_Nm']=M*9.81*math.hypot(*cg[:2])/1000
(p/'checks.json').write_text(json.dumps(r,indent=2));print(meshes);print(checks);print(cg)
