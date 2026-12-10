// Appearance dimensions in mm, in the local frame of the tilted motherboard tray.
import * as THREE from './lib/three.module.min.js';

export function aFrameTray(material, rolled=false) {
  // Each side is a single profile bounded by the same outer plane as the deck.
  // Rounded unions soften the three-way junctions without adding mounting pads.
  function blend(a,b,r) {
    const h=Math.max(r-Math.abs(a-b),0);
    return Math.min(a,b)-h*h/(4*r);
  }
  function segment(y,z,y0,z0,y1,z1) {
    const dy=y1-y0,dz=z1-z0;
    const t=Math.max(0,Math.min(1,((y-y0)*dy+(z-z0)*dz)/(dy*dy+dz*dz)));
    return Math.hypot(y-y0-t*dy,z-z0-t*dz);
  }
  function roundedBox(a,b,r) {
    return Math.hypot(Math.max(a,0),Math.max(b,0))+Math.min(Math.max(a,b),0)-r;
  }
  function broadLip(x,y,z) {
    const ax=Math.abs(x);
    const deck=roundedBox(Math.abs(y)-137,Math.abs(z+8)-5,3);
    const lip=roundedBox(Math.abs(y+48)-24,Math.abs(z-192)-4,3);
    const rear=segment(y,z,-129,-5,-55,189)-9;
    const front=segment(y,z,130,-5,-35,189)-8;
    const side=blend(rear,front,12);
    const struts=roundedBox(155-ax,side+2,2);
    const profile=blend(blend(deck,struts,15),lip,14);
    return roundedBox(ax-167,profile+3,3);
  }

  // The crown midpoint projects onto the pivot after the tray rotates -15 degrees.
  // Width, span, bend radius and grip height are appearance-study dimensions.
  const crown=219, bendRadius=42, midY=-crown*Math.tan(Math.PI/12);
  function rolledRibbon(x,y,z) {
    const ax=Math.abs(x), uprightX=165, cornerX=uprightX-bendRadius;
    const cornerZ=crown-bendRadius;
    const u=ax-cornerX, v=z-cornerZ;
    const across=Math.hypot(Math.max(u,0),Math.max(v,0))+Math.min(Math.max(u,v),0)-bendRadius;
    const fraction=THREE.MathUtils.clamp(z/crown,0,1);
    const centerY=-114+(midY+114)*fraction;
    // Join the two outlines in side elevation before giving the ribbon thickness.
    // This makes the exterior face continuous at the brace junction.
    const web=Math.abs(y-centerY)-(15+9*(1-fraction)**2);
    const diagonal=segment(y,z,131,-6,-85,107)-8;
    const outline=blend(web,diagonal,7);
    const side=roundedBox(Math.abs(across)-3,outline,2);
    const deck=roundedBox(ax-167,roundedBox(Math.abs(y)-137,Math.abs(z+8)-5,3)+3,3);
    return Math.max(ax-170,blend(deck,Math.max(-12-z,side),4));
  }
  const field=rolled?rolledRibbon:broadLip;
  // Sample one implicit surface so the front roots, deck and lip share their skin.
  const step=3, nx=119, ny=101, nz=rolled?85:77;
  const count=nx*ny*nz, values=new Float32Array(count);
  const point=i=>[i%nx*step-177,Math.floor(i/nx)%ny*step-150,Math.floor(i/(nx*ny))*step-22];
  for(let i=0;i<count;i++) values[i]=field(...point(i));
  const positions=[], normals=[], indices=[], vertices=new Map();
  function crossing(i,j) {
    const key=Math.min(i,j)*count+Math.max(i,j);
    if(vertices.has(key)) return vertices.get(key);
    const p=point(i), q=point(j), t=values[i]/(values[i]-values[j]);
    const [x,y,z]=p.map((a,k)=>a+(q[k]-a)*t);
    const n=new THREE.Vector3(field(x+.2,y,z)-field(x-.2,y,z),
      field(x,y+.2,z)-field(x,y-.2,z),field(x,y,z+.2)-field(x,y,z-.2)).normalize();
    const id=positions.length/3;
    positions.push(x,y,z); normals.push(n.x,n.y,n.z); vertices.set(key,id); return id;
  }
  const a=new THREE.Vector3(),b=new THREE.Vector3(),c=new THREE.Vector3();
  function tri(i,j,k) {
    a.fromArray(positions,3*i); b.fromArray(positions,3*j).sub(a); c.fromArray(positions,3*k).sub(a);
    if(b.cross(c).dot(a.fromArray(normals,3*i))<0) indices.push(i,k,j);
    else indices.push(i,j,k);
  }
  const dz=nx*ny, offsets=[0,1,nx,nx+1,dz,dz+1,dz+nx,dz+nx+1];
  const tets=[[0,1,3,7],[0,3,2,7],[0,2,6,7],[0,6,4,7],[0,4,5,7],[0,5,1,7]];
  for(let z=0;z<nz-1;z++) for(let y=0;y<ny-1;y++) for(let x=0;x<nx-1;x++){
    const base=x+nx*y+dz*z, inside=values[base]<0;
    if(offsets.every(o=>(values[base+o]<0)===inside)) continue;
    for(const tet of tets){
      const neg=[], pos=[];
      for(const k of tet){const i=base+offsets[k]; (values[i]<0?neg:pos).push(i);}
      if(!neg.length||!pos.length) continue;
      if(neg.length===2){
        const [i,j,k,l]=[crossing(neg[0],pos[0]),crossing(neg[0],pos[1]),crossing(neg[1],pos[0]),crossing(neg[1],pos[1])];
        tri(i,j,l);tri(i,l,k);
      } else {
        const [single,many]=neg.length===1?[neg,pos]:[pos,neg];
        tri(...many.map(i=>crossing(single[0],i)));
      }
    }
  }
  const mesh=new THREE.BufferGeometry();
  mesh.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
  mesh.setAttribute('normal',new THREE.Float32BufferAttribute(normals,3));
  mesh.setIndex(indices);
  return new THREE.Mesh(mesh,material);
}
