import {filtrarMedicamentos} from './sala-filtros.js';
import {tipos,escapeHTML as esc,huella,dentro,superpuestos,claves,nombreClave,validarMueble,montarMueble} from './sala-modelo.js';

const root=document.getElementById('sala-farmacia');
if(root){
 const q=id=>root.querySelector('#'+id),data=JSON.parse(q('sala-datos').textContent),teacher=data.docente;
 let selected=null,active=null,dispose=()=>{},dirty=false,temporary=-1;
 const savedFurniture=structuredClone(data.muebles),fields=['ancho_cm','alto_cm','fondo_cm','x_cm','y_cm','orientacion','filas','columnas'];
 const current=()=>data.muebles.find(m=>m.id===selected);
 function status(text,error=false){q('sala-status').textContent=text;q('sala-status').classList.toggle('sala-error',error)}
 function changed(){dirty=true;q('sala-cambios').textContent='Cambios pendientes: guarda la distribución.';q('sala-asignar-form').querySelectorAll('input,select,button').forEach(e=>{if(e.type!=='hidden')e.disabled=true})}
 function contents(key){const m=current();q('sala-contenido-titulo').textContent=key?m.nombre+' · '+nombreClave(key):claves(m).length?'Selecciona un compartimento':m.nombre;q('sala-contenido').replaceChildren();if(!key){if(!claves(m).length){const li=document.createElement('li');li.textContent=m.tipo==='studentTable'?'Mesa con tres sillas a cada lado largo.':m.tipo==='counter'?'Mesón con computador, lector y mini impresora de referencia.':m.tipo==='board'?'Pizarra de referencia, sin escritura.':'Superficie de apoyo sin almacenamiento.';q('sala-contenido').append(li)}return}
  const products=data.productos.filter(p=>p.mueble_id===m.id&&p.compartimento===key);for(const p of products){const li=document.createElement('li'),description=document.createElement('div'),name=document.createElement('strong'),form=document.createElement('small'),stock=document.createElement('span');name.textContent=p.nombre;form.textContent=p.concentracion+' '+p.forma+(p.activo?'':' · Inactivo');stock.textContent=p.stock?p.stock+' u.':'Sin stock';description.append(name,form);li.append(description,stock);q('sala-contenido').append(li)}if(!products.length){const li=document.createElement('li');li.textContent='Sin medicamentos asignados.';q('sala-contenido').append(li)}
 }
 function front(key){dispose();dispose=()=>{};const m=current();q('sala-frontal').hidden=!m||m.tipo==='entrance';if(!m||m.tipo==='entrance'){q('sala-modelo').replaceChildren();return}q('sala-frontal-titulo').textContent=m.nombre;q('sala-modelo-hint').textContent=m.tipo==='sliding'?'Mueve A y B para descubrir el fondo. Selecciona directamente un compartimento.':claves(m).length?'Selecciona un cajón para consultar su contenido.':`${m.ancho_cm} × ${m.alto_cm} × ${m.fondo_cm} cm`;dispose=montarMueble(q('sala-modelo'),m,key,contents);contents(key)}
 function properties(){const m=current();if(!teacher)return;q('sala-propiedades').hidden=!m;if(!m)return;q('sala-mueble-nombre').textContent=m.nombre;q('mueble-nombre').value=m.nombre;for(const k of fields)q('mueble-'+k).value=m[k];const storage=claves(m).length>0,entry=m.tipo==='entrance';q('mueble-filas').disabled=!storage;q('mueble-columnas').disabled=m.tipo!=='drawers';for(const field of ['alto_cm','filas','columnas'])q('mueble-'+field).closest('label').hidden=entry;q('mueble-retirar').textContent=entry?'Retirar zona':'Retirar mueble';q('mueble-aplicar').textContent=entry?'Aplicar a la zona':'Aplicar al mueble'}
 function choose(id,key){selected=id;renderMap();properties();front(key)}
 function locate(id){const product=data.productos.find(p=>p.id===Number(id));active=product?.id;if(!product){selected=null;renderMap();dispose();q('sala-frontal').hidden=true;q('sala-ubicacion').textContent='No hay medicamentos activos para localizar.';q('sala-stock').textContent='';return}q('sala-ubicacion').textContent=product.ubicacion;q('sala-stock').textContent=product.stock?product.stock+' u. disponibles ahora.':'Sin stock. La ubicación se conserva como referencia.';const m=data.muebles.find(m=>m.id===product.mueble_id);if(!m||!claves(m).includes(product.compartimento)){selected=null;renderMap();dispose();q('sala-frontal').hidden=true;status(data.configurada?'El docente debe asignar una ubicación a este medicamento.':'El docente aún no ha configurado esta sala.');return}choose(m.id,product.compartimento);status('Ubicación de '+product.nombre+'.')}
 function shape(m){let out=`<rect class="sala-body${m.tipo==='entrance'?' sala-entry-zone':''}" x="0" y="0" width="${m.ancho_cm}" height="${m.fondo_cm}" rx="2"/>`;if(m.tipo==='studentTable')for(let i=0;i<3;i++)for(const y of [-45,m.fondo_cm+7])out+=`<rect class="sala-seat" x="${(i+.5)*m.ancho_cm/3-19}" y="${y}" width="38" height="38" rx="3"/>`;out+=`<line class="sala-front" x1="0" y1="${m.fondo_cm}" x2="${m.ancho_cm}" y2="${m.fondo_cm}"/>`;if(m.tipo==='studentTable')out+=`<line class="sala-front" x1="0" y1="0" x2="${m.ancho_cm}" y2="0"/>`;return out}
 function transform(m){const [w,d]=huella(m);return `translate(${m.x_cm+w/2} ${m.y_cm+d/2}) rotate(${m.orientacion}) translate(${-m.ancho_cm/2} ${-m.fondo_cm/2})`}
 const map = q('sala-plano'), views = q('sala-vistas');
 const cameraControls = q('sala-camara');
 const camera = {azimuth:45, elevation:34};
 let cameraFrame = 0;
 let cameraDrag;
 let movedCamera = false;
 cameraControls?.addEventListener('input', event => {
   camera[event.target.name] = Number(event.target.value);
   scheduleCameraRender();
 });
 function scheduleCameraRender() {
   if (cameraFrame) return;
   cameraFrame = requestAnimationFrame(() => {
     cameraFrame = 0;
     if (mode === '3D') renderMap();
   });
 }
 map.addEventListener('pointerdown', event => {
   if (!map.classList.contains('is-isometric') || !event.isPrimary || event.button !== 0) return;
   movedCamera = false;
   cameraDrag = {id:event.pointerId, x:event.clientX, y:event.clientY, ...camera};
 });
 map.addEventListener('pointermove', event => {
   if (cameraDrag?.id !== event.pointerId || !(event.buttons & 1)) return;
   const dx = event.clientX - cameraDrag.x, dy = event.clientY - cameraDrag.y;
   if (!movedCamera && Math.hypot(dx,dy) < 5) return;
   if (!movedCamera) {
     movedCamera = true;
     map.setPointerCapture(event.pointerId);
   }
   camera.azimuth = ((cameraDrag.azimuth + dx * .5) % 360 + 360) % 360;
   camera.elevation = Math.max(15, Math.min(75, cameraDrag.elevation + dy * .35));
   for (const control of cameraControls.querySelectorAll('input')) control.value = camera[control.name];
   scheduleCameraRender();
 });
 for (const type of ['pointerup','pointercancel','lostpointercapture']) {
   map.addEventListener(type, event => {
     if (cameraDrag?.id === event.pointerId) cameraDrag = null;
   });
 }
 map.addEventListener('dragstart', event => {
   if (map.classList.contains('is-isometric')) event.preventDefault();
 });
 let mode = '2D', drawIsometric;
 for (const button of views.querySelectorAll('button')) button.disabled = false;
 views.addEventListener('click', async event => {
   const next = event.target.closest('[data-vista]')?.dataset.vista;
   if (!next || next === mode) return;
   mode = next;
   for (const button of views.querySelectorAll('button')) button.setAttribute('aria-pressed', String(button.dataset.vista === mode));
   if (next === '3D' && !drawIsometric) {
     try {
       ({planoIsometrico:drawIsometric} = await import('./sala-isometrica.js?v=052-2'));
     } catch {
       if (mode === '3D') {
         views.querySelector('[data-vista="2D"]').click();
         status('No se pudo cargar la vista 3D. Puedes volver a intentarlo.',true);
       }
       return;
     }
   }
   if (mode !== next) return;
   map.classList.toggle('is-isometric', mode === '3D');
   if (cameraControls) cameraControls.hidden = mode !== '3D';
   q('sala-leyenda').textContent = mode === '3D' ? 'Selecciona un elemento para consultarlo.' : 'Línea jade: frente o lado de uso.';
   const hint = q('sala-ayuda-edicion');
   if (hint) hint.textContent = mode === '3D' ? 'Para arrastrar los muebles, vuelve a 2D.' : 'Selecciona y arrastra un mueble o usa sus campos de posición. Las flechas mueven 10 cm; Mayús mueve 50 cm.';
   renderMap();
 });
 map.addEventListener('click', event => {
   if (mode === '3D' && movedCamera && event.detail) {
     event.preventDefault();
     return;
   }
   const item = event.target.closest('[data-iso-id]');
   if (!item) return;
   event.preventDefault();
   choose(Number(item.dataset.isoId));
   map.querySelector('[data-iso-id="' + selected + '"]')?.focus({preventScroll:true});
   status(current().nombre);
 });
 function renderMap(){
  if (mode === '3D' && drawIsometric) {
    map.innerHTML = drawIsometric(data, selected, camera);
    q('sala-medidas').textContent = data.ancho_cm/100 + ' × ' + data.largo_cm/100 + ' m.';
    return;
  }
  const w=data.ancho_cm,d=data.largo_cm,pixels=q('sala-plano').clientWidth||700,size=Math.max(18,(w+50)/pixels*12);let grid='';for(let x=100;x<w;x+=100)grid+=`M${x},0L${x},${d}`;for(let y=100;y<d;y+=100)grid+=`M0,${y}L${w},${y}`;let body=`<rect class="sala-wall" x="0" y="0" width="${w}" height="${d}"/><path class="sala-grid" d="${grid}"/>`;
  const counts={};for(const m of data.muebles){
   const [ww,dd]=huella(m),cx=m.x_cm+ww/2,cy=m.y_cm+dd/2,entry=m.tipo==='entrance';
   const code=entry?'Entrada':({sliding:'E',drawers:'C',table:'M',board:'P',counter:'MN',studentTable:'T'})[m.tipo]+(counts[m.tipo]=(counts[m.tipo]||0)+1);
   const hit=44*(w+50)/pixels,labelX=entry?Math.max(size*2,Math.min(cx,w-size*2)):cx;
   body+=`<a href="#${entry?'sala-plano-titulo':'sala-frontal-titulo'}" data-object="${m.id}" class="sala-object${m.id===selected?' sala-active':''}" aria-label="${esc(m.nombre)}, frente a ${m.orientacion} grados">${m.tipo==='board'?`<rect fill="transparent" x="${cx-Math.max(ww,hit)/2}" y="${cy-Math.max(dd,hit)/2}" width="${Math.max(ww,hit)}" height="${Math.max(dd,hit)}"/>`:''}<g transform="${transform(m)}">${shape(m)}</g>${m.tipo==='board'?'':`<text class="sala-label" x="${labelX}" y="${cy}" style="font-size:${size}px">${code}</text>`}</a>`;
  }
  q('sala-plano').innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-25 -25 ${w+50} ${d+50}" role="group" aria-label="Plano de sala, ${w/100} por ${d/100} metros">${body}</svg>`;q('sala-medidas').textContent=`${w/100} × ${d/100} m.`;
  root.querySelectorAll('[data-object]').forEach(node=>{const m=data.muebles.find(m=>m.id===Number(node.dataset.object));let drag=null,moved=false;
   node.addEventListener('click',e=>{e.preventDefault();if(moved){moved=false;return}choose(m.id);status(m.tipo==='entrance'?m.nombre+' · zona de acceso a la sala.':m.nombre+' · consulta directa del mueble.')});
   node.addEventListener('keydown',e=>{if(!teacher||data.plano_bloqueado||!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key))return;e.preventDefault();const step=e.shiftKey?50:10,candidate={...m,x_cm:m.x_cm+(e.key==='ArrowRight'?step:e.key==='ArrowLeft'?-step:0),y_cm:m.y_cm+(e.key==='ArrowDown'?step:e.key==='ArrowUp'?-step:0)};if(!dentro(candidate,data)){status('El mueble debe quedar dentro de la sala.',true);return}Object.assign(m,candidate);selected=m.id;renderMap();properties();q('sala-plano').querySelector(`[data-object="${m.id}"]`)?.focus();changed()});
   node.addEventListener('pointerdown',e=>{if(!teacher||data.plano_bloqueado||e.button!==0)return;drag={x:e.clientX,y:e.clientY,ox:m.x_cm,oy:m.y_cm,scale:(w+50)/node.ownerSVGElement.getBoundingClientRect().width};moved=false;node.setPointerCapture(e.pointerId)});
   node.addEventListener('pointermove',e=>{if(!drag)return;const dx=(e.clientX-drag.x)*drag.scale,dy=(e.clientY-drag.y)*drag.scale;if(Math.abs(dx)+Math.abs(dy)>5)moved=true;const candidate={...m,x_cm:Math.round((drag.ox+dx)/10)*10,y_cm:Math.round((drag.oy+dy)/10)*10};if(!dentro(candidate,data))return;Object.assign(m,candidate);node.querySelector('g').setAttribute('transform',transform(m));const label=node.querySelector('text'),[ww,dd]=huella(m);label?.setAttribute('x',m.x_cm+ww/2);label?.setAttribute('y',m.y_cm+dd/2)});
   const end=cancel=>{if(!drag)return;if(cancel){m.x_cm=drag.ox;m.y_cm=drag.oy}drag=null;choose(m.id);if(moved)changed()};node.addEventListener('pointerup',()=>end(false));node.addEventListener('pointercancel',()=>end(true));
  });
 }
 async function submitForm(form){const button=form.querySelector('[type=submit]');button.disabled=true;status('Guardando…');try{const response=await fetch(form.action,{method:'POST',body:new FormData(form),credentials:'same-origin',headers:{'X-Requested-With':'XMLHttpRequest'}});const result=await response.json();if(!response.ok){status(result.error||'No se pudo guardar. Conservamos los cambios en pantalla.',true);return}dirty=false;window.location.assign(result.url)}catch{status('No se pudo confirmar el guardado. Revisa la conexión y recarga antes de reenviar.',true)}finally{button.disabled=false}}
 if(teacher){q('sala-ancho').value=data.ancho_cm/100;q('sala-largo').value=data.largo_cm/100;
  q('sala-medidas-aplicar').addEventListener('click',()=>{const candidate={...data,ancho_cm:Math.round(Number(q('sala-ancho').value)*100),largo_cm:Math.round(Number(q('sala-largo').value)*100)};if(![candidate.ancho_cm,candidate.largo_cm].every(v=>Number.isInteger(v)&&v>=200&&v<=3000)||data.muebles.some(m=>!dentro(m,candidate))){status('Usa medidas de 2 a 30 m y conserva todos los muebles dentro de la sala.',true);return}Object.assign(data,{ancho_cm:candidate.ancho_cm,largo_cm:candidate.largo_cm});renderMap();changed()});
  q('sala-anadir').addEventListener('click',()=>{if(data.muebles.length>=30){status('La sala admite hasta 30 elementos.',true);return}const type=q('sala-tipo').value;if(type==='entrance'&&data.muebles.some(m=>m.tipo==='entrance')){status('La sala ya tiene una entrada. Selecciónala para cambiarla de lugar.',true);return}const [nombre,w,h,d,rows,cols]=tipos[type],m={id:temporary--,nombre,tipo:type,ancho_cm:w,alto_cm:h,fondo_cm:d,filas:rows,columnas:cols,x_cm:0,y_cm:0,orientacion:0};let found=false;if(type==='entrance'){m.x_cm=Math.round((data.ancho_cm-w)/2);m.y_cm=data.largo_cm-d;found=dentro(m,data)&&!data.muebles.some(o=>superpuestos(o,m))}for(let y=10;y<data.largo_cm&&!found;y+=20)for(let x=10;x<data.ancho_cm&&!found;x+=20){m.x_cm=x;m.y_cm=y;if(dentro(m,data)&&!data.muebles.some(o=>superpuestos(o,m)))found=true}if(!found){status('No hay espacio libre para ese tamaño. Revisa la distribución.',true);return}m.nombre=type==='entrance'?nombre:nombre+' '+(data.muebles.filter(o=>o.tipo===type).length+1);data.muebles.push(m);choose(m.id);changed()});
  q('mueble-aplicar').addEventListener('click',()=>{if(!current())return;const m={...current(),nombre:q('mueble-nombre').value.trim()};for(const k of fields)m[k]=Number(q('mueble-'+k).value);if(!validarMueble(m,data)){status('Revisa las medidas, filas, columnas y la posición dentro de la sala.',true);return}if(data.productos.some(p=>p.mueble_id===m.id&&!claves(m).includes(p.compartimento))){status('Reubica los medicamentos antes de retirar sus compartimentos.',true);return}Object.assign(current(),m);choose(m.id);changed();if(data.muebles.some(o=>o.id!==m.id&&superpuestos(o,m)))status('Hay superposición con otro mueble. Revisa la posición.',true)});
  q('mueble-retirar').addEventListener('click',()=>{const m=current();if(!m)return;if(data.productos.some(p=>p.mueble_id===m.id)){status('Reubica sus medicamentos antes de retirar el mueble.',true);return}data.muebles=data.muebles.filter(o=>o.id!==m.id);selected=data.muebles[0]?.id;renderMap();properties();front();changed()});
  q('sala-config-form').addEventListener('submit',e=>{e.preventDefault();if(data.plano_bloqueado)return;q('sala-configuracion').value=JSON.stringify({ancho_cm:data.ancho_cm,largo_cm:data.largo_cm,muebles:data.muebles.map(m=>Object.fromEntries(['id','nombre','tipo',...fields].map(k=>[k,m[k]])))});submitForm(e.currentTarget)});
  function slotList(){const m=savedFurniture.find(m=>m.id===Number(q('sala-mueble-asignar').value));q('sala-compartimentos').replaceChildren();for(const key of m?claves(m):[]){const option=document.createElement('option');option.value=key;option.label=nombreClave(key);q('sala-compartimentos').append(option)}}
  function assignment(){const p=data.productos.find(p=>p.id===Number(q('sala-medicamento').value));q('sala-mueble-asignar').value=p?.mueble_id||'';slotList();q('sala-compartimento').value=p?.compartimento||''}
  q('sala-medicamento').addEventListener('change',assignment);q('sala-mueble-asignar').addEventListener('change',()=>{slotList();q('sala-compartimento').value=''});q('sala-asignar-form').addEventListener('submit',e=>{e.preventDefault();if(dirty){status('Guarda la distribución antes de asignar medicamentos.',true);return}submitForm(e.currentTarget)});assignment();selected=data.muebles[0]?.id;renderMap();properties();front();if(!data.configurada)status('Sala sin configurar. Añade los muebles y guarda la distribución.');
 }else{
  const products=data.objetivos?.length?data.productos.filter(p=>data.objetivos.includes(p.id)):data.productos;
  const select=q('sala-buscar-producto'), search=q('sala-buscar-texto'), shelf=q('sala-filtrar-mueble');
  for(const m of data.muebles.filter(m=>m.compartimentos.length)){
   const option=document.createElement('option');option.value=m.id;option.textContent=m.nombre;shelf.append(option);
  }
  function filterProducts(){
   const previous=Number(select.value)||data.localizar||active;
   const matches=filtrarMedicamentos(products,search.value,shelf.value);
   select.replaceChildren();select.disabled=!matches.length;
   for(const p of matches){const option=document.createElement('option');option.value=p.id;option.textContent=p.nombre+' · '+p.concentracion+' '+p.forma;select.append(option)}
   const chosen=matches.find(p=>p.id===previous)||matches[0];
   if(chosen)select.value=chosen.id;
   q('sala-resultados-filtro').textContent=matches.length+' de '+products.length+' medicamentos';
   locate(chosen?.id);
   if(!matches.length){status(products.length?'No hay coincidencias. Cambia la búsqueda o limpia los filtros.':'No hay medicamentos activos para consultar.');q('sala-ubicacion').textContent=products.length?'Sin coincidencias para estos filtros.':'No hay medicamentos activos para localizar.'}
  }
  search.addEventListener('input',filterProducts);shelf.addEventListener('change',filterProducts);
  q('sala-limpiar-filtros').addEventListener('click',()=>{search.value='';shelf.value='';filterProducts();search.focus()});
  select.addEventListener('change',e=>locate(e.target.value));filterProducts();
 }
 if (data.localizar) {
   locate(data.localizar);
   views.querySelector('[data-vista="3D"]').click();
 }
 q('sala-curso')?.addEventListener('change',()=>{if(q('sala-docente'))q('sala-docente').disabled=true;q('sala-ambito').requestSubmit()});
 if(typeof ResizeObserver!=='undefined')new ResizeObserver(()=>{if(mode==='2D')renderMap()}).observe(q('sala-plano'));
}
