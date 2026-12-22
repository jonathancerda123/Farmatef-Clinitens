const test = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
function formulario(perfilInicial, areaInicial='') {
 const perfil={value:perfilInicial, addEventListener:(_,fn)=>perfil.cambiar=fn};
 const ambos={value:'AMBOS',hidden:false,disabled:false};
 const area={value:areaInicial, disabled:false,options:[{value:''},{value:'FARMACIA'},{value:'ENFERMERIA'},ambos]};
 vm.runInNewContext(fs.readFileSync('static/js/filtros-usuarios.js','utf8'),{document:{getElementById:()=>({elements:{namedItem:n=>n==='perfil'?perfil:area}})}});
 return {perfil,area,ambos};
}
test('Alumno puede elegir carrera; no permite Ambos y al volver a Docente recupera la opción',()=>{
 const {perfil,area,ambos}=formulario('RESTRICTED','AMBOS');
 assert.equal(area.disabled,false);assert.equal(area.value,'');assert.equal(ambos.disabled,true);
 perfil.value='MANAGER';perfil.cambiar();assert.equal(ambos.hidden,false);assert.equal(ambos.disabled,false);
});
test('Administrador limpia y deshabilita el área; todos los perfiles vuelve a habilitarla',()=>{
 const {perfil,area}=formulario('ADMIN','FARMACIA');assert.equal(area.disabled,true);assert.equal(area.value,'');
 perfil.value='';perfil.cambiar();assert.equal(area.disabled,false);
});
test('No falla en páginas sin el formulario',()=>{
 vm.runInNewContext(fs.readFileSync('static/js/filtros-usuarios.js','utf8'),{document:{getElementById:()=>null}});
});
