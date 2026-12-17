import {boxCorners, depthOf, fitProjection, iso, pathOf} from '../vendor/anatomy/iso-kit.js';
import {escapeHTML, huella} from './sala-modelo.js';

// Coordenadas locales del mueble. La planta y la perspectiva giran sobre el mismo centro.
export function puntoSala(m, x, y, z) {
  const [width, depth] = huella(m);
  const u = x - m.ancho_cm / 2, v = y - m.fondo_cm / 2;
  const [dx, dy] = [[u, v], [-v, u], [-u, -v], [v, -u]][m.orientacion / 90];
  return [m.x_cm + width / 2 + dx, m.y_cm + depth / 2 + dy, z];
}

function drawFurniture(m, projection, selected) {
  const {ancho_cm:w, fondo_cm:d, alto_cm:h} = m;
  const point = (x,y,z) => iso(puntoSala(m,x,y,z), projection);
  const path = (points, tone) => '<path class="iso-' + tone + '" d="' + pathOf(points, true) + '"/>';
  function block(x,y,z,width,depth,height,material='frame') {
    const ring = [[x,y],[x+width,y],[x+width,y+depth],[x,y+depth]];
    const top = ring.map(([a,b]) => point(a,b,z+height));
    const bottom = ring.map(([a,b]) => point(a,b,z));
    let faces = '';
    for (let i=0;i<4;i++) {
      const j=(i+1)%4;
      if (top[j][0] < top[i][0]) {
        faces += path([top[i],top[j],bottom[j],bottom[i]], top[j][1]>top[i][1]?'side':'front');
      }
    }
    return '<g class="iso-material-' + material + '">' + faces + path(top,'lid') + '</g>';
  }
  const parts = [];
  function part(x,y,svg) {
    parts.push({depth:depthOf(puntoSala(m,x,y,0), projection), svg});
  }
  if (m.tipo === 'entrance') {
    part(w/2,d/2,block(0,0,0,w,d,1,'entry'));
  } else if (m.tipo === 'table' || m.tipo === 'studentTable') {
    let legs = '';
    for (const x of [3,w-8]) for (const y of [3,d-8]) legs += block(x,y,0,5,5,h-5);
    part(w/2,d/2, legs + block(0,0,h-5,w,d,5,'bench'));
    if (m.tipo === 'studentTable') {
      for (let i=0;i<3;i++) for (const y of [-45,d+7]) {
        const x=(i+.5)*w/3-19, back=y<0?y:y+34;
        let chair = '';
        for (const a of [x+2,x+32]) for (const b of [y+2,y+32]) chair += block(a,b,0,4,4,40);
        chair += block(x,y,40,38,38,4,'seat') + block(x,back,44,38,4,29,'seat');
        part(x+19,y+19,chair);
      }
    }
  } else {
    let body = block(0,0,0,w,d,h,m.tipo==='board'?'board':'frame');
    // Solo se dibuja el frente si queda del lado visible de la pieza.
    const frontVisible = point(w,d,h)[0] > point(0,d,h)[0];
    if (frontVisible && ['sliding','drawers','counter'].includes(m.tipo)) {
      const cols = m.tipo==='counter'?4:m.columnas;
      const rows = m.tipo==='counter'?1:m.filas;
      for (let col=0;col<cols;col++) for (let row=0;row<rows;row++) {
        const x=col*w/cols, z=row*h/rows;
        const panel = (left,low,right,high,tone) => path([
          point(left,d,low),point(right,d,low),point(right,d,high),point(left,d,high)
        ],tone);
        body += panel(x+2,z+3,x+w/cols-2,z+h/rows-2,
          m.tipo==='sliding'?(col===1?'recess':'shelf'):'drawer');
        if (m.tipo!=='sliding') body += panel(x+w/cols*.35,z+h/rows*.72,x+w/cols*.65,z+h/rows*.77,'grip');
      }
    }
    if (m.tipo==='counter') {
      body += block(w*.16,d*.3,h,38,12,3,'board') + block(w*.16+14,d*.3+3,h+3,8,5,8)
        + block(w*.16-4,d*.3+3,h+11,46,4,26,'board') + block(w*.16,d*.68,h,42,10,2,'seat')
        + block(w*.53,d*.47,h,14,12,10,'seat') + block(w*.73,d*.4,h,26,22,16);
    }
    part(w/2,d/2,body);
  }
  const name = escapeHTML(m.nombre);
  return '<a href="#sala-plano-titulo" data-iso-id="' + m.id + '" aria-label="' + name
    + '" aria-current="' + (selected===m.id) + '"><title>' + name + '</title>'
    + parts.sort((a,b)=>a.depth-b.depth).map(p=>p.svg).join('') + '</a>';
}

export function planoIsometrico(sala, selected, {azimuth=45, elevation=34}={}) {
  const {ancho_cm:w, largo_cm:d, muebles} = sala;
  const bounds = boxCorners({x:0,y:0,w,d},-8,0);
  const objects = muebles.map(m => {
    const [width,depth] = huella(m);
    const height = m.tipo==='entrance'?1:m.alto_cm+(m.tipo==='counter'?40:0);
    bounds.push(...boxCorners({x:m.x_cm,y:m.y_cm,w:width,d:depth},0,Math.max(height,m.tipo==='studentTable'?73:0)));
    return {m, center:[m.x_cm+width/2,m.y_cm+depth/2,0]};
  });
  const projection = fitProjection(bounds,800,560,{pad:22,azimuth,elevation:Math.max(15,Math.min(75,elevation))});
  const project = (x,y,z=0) => iso([x,y,z],projection);
  const floor = [[0,0],[w,0],[w,d],[0,d]].map(([x,y])=>project(x,y));
  const edge = [[0,0],[w,0],[w,d],[0,d]].map(([x,y])=>project(x,y,-8));
  let grid = '';
  for (let x=100;x<w;x+=100) grid += pathOf([project(x,0),project(x,d)]);
  for (let y=100;y<d;y+=100) grid += pathOf([project(0,y),project(w,y)]);
  const scene = objects.sort((a,b)=>depthOf(a.center,projection)-depthOf(b.center,projection))
    .map(({m})=>drawFurniture(m,projection,selected)).join('');
  return '<svg class="sala-iso" viewBox="0 0 800 560" role="group" aria-label="Sala de farmacia en 3D">'
    + '<path class="iso-base" d="'+pathOf(edge,true)+'"/><path class="iso-floor" d="'+pathOf(floor,true)+'"/>'
    + '<path class="iso-tile" d="'+grid+'"/>'+scene+'</svg>';
}
