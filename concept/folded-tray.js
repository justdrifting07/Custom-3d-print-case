// Appearance study in tray coordinates. All radii and opening dimensions are assumed.
import * as THREE from './lib/three.module.min.js';

export function foldedTray(material) {
  // s is distance along the sheet, measured from the front lip.
  const bendStart = 260, radius = 22, angle = Math.PI / 2 + Math.atan(.4);
  const bendEnd = bendStart + radius * angle;
  const length = bendEnd + (196 + 8 - radius * (1 - Math.cos(angle))) / Math.sin(angle);
  const positions = [], indices = [];

  // Equally corresponding samples on the outside and on the hand opening.
  function outline(width, start, end, r) {
    const points = [];
    const corners = [[width-r,end-r],[-width+r,end-r],[-width+r,start+r],[width-r,start+r]];
    corners.forEach(([cx,cy], i) => {
      const a = i * Math.PI / 2;
      for (let k=0; k<=20; k++) {
        const t = a + Math.PI * k / 40;
        points.push([cx+r*Math.cos(t), cy+r*Math.sin(t)]);
      }
      const [nx,ny] = corners[(i+1)%4];
      for (let k=1; k<96; k++) {
        points.push([cx+(nx-cx)*k/96+r*Math.cos(a+Math.PI/2),
                     cy+(ny-cy)*k/96+r*Math.sin(a+Math.PI/2)]);
      }
    });
    return points;
  }
  function ring(points, offset) {
    const base = positions.length / 3;
    for (const [x,s] of points) {
      const t = THREE.MathUtils.clamp((s-bendStart)/radius,0,angle);
      const tail = Math.max(0,s-bendEnd);
      positions.push(x,145-Math.min(s,bendStart)-(radius-offset)*Math.sin(t)-tail*Math.cos(t),
        -8+radius-(radius-offset)*Math.cos(t)+tail*Math.sin(t));
    }
    return base;
  }
  const outer = d => outline(170-d,d,length-d,34-d);
  const inner = d => outline(151+d,257-d,length-23+d,32+d);
  const edge = 3, count = outer(0).length;
  let previous;
  function connect(next) {
    if (previous !== undefined) for (let i=0; i<count; i++) {
      const j=(i+1)%count;
      indices.push(previous+i,next+i,previous+j,previous+j,next+i,next+j);
    }
    previous=next;
  }
  function face(z,reverse) {
    const a=outer(edge), b=inner(edge);
    for(let k=0;k<=32;k++) {
      const f=reverse ? 1-k/32 : k/32;
      connect(ring(a.map(([x,s],i)=>[x+(b[i][0]-x)*f,s+(b[i][1]-s)*f]),z));
    }
  }
  function rim(profile,sign) {
    for (const side of [1,-1]) for(let k=0;k<=10;k++) {
      if ((side===1 && k===0) || (side===-1 && k===10)) continue;
      const t=(side===1?k:10-k)*Math.PI/20;
      connect(ring(profile(edge*(1-Math.sin(t))),sign*side*(5+edge*Math.cos(t))));
    }
  }
  face(8,false);
  rim(inner,1);
  face(-8,true);
  rim(outer,-1);
  connect(0);
  const geometry=new THREE.BufferGeometry();
  geometry.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
  geometry.setIndex(indices);
  geometry.computeVertexNormals();
  return new THREE.Mesh(geometry,material);
}
