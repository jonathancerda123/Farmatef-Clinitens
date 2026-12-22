const normalizar = valor => String(valor ?? '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('es');
export function filtrarMedicamentos(productos, texto = '', mueble = '') {
 const terminos = normalizar(texto).trim().split(/\s+/).filter(Boolean);
 return productos.filter(p => {
  const coincide = !mueble || (mueble === 'pendiente' ? !p.mueble_id : String(p.mueble_id) === mueble);
  const contenido = normalizar([p.nombre, p.concentracion, p.forma].join(' '));
  return coincide && terminos.every(t => contenido.includes(t));
 }).sort((a,b) => a.nombre.localeCompare(b.nombre,'es',{sensitivity:'base',numeric:true}) || a.id-b.id);
}
