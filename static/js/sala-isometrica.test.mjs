import test from 'node:test';
import assert from 'node:assert/strict';
import {tipos} from './sala-modelo.js';
import {puntoSala, planoIsometrico} from './sala-isometrica.js';

const muebles = Object.entries(tipos).map(([tipo,[nombre,ancho_cm,alto_cm,fondo_cm,filas,columnas]],i) => ({
  id:i+1, tipo,nombre,ancho_cm,alto_cm,fondo_cm,filas,columnas,orientacion:0,x_cm:i*170,y_cm:60
}));
test('gira una mesa sobre el centro de su huella con espacio para las sillas', () => {
  const mesa = {...muebles.find(m=>m.tipo==='studentTable'), x_cm:10,y_cm:20,fondo_cm:100};
  for (const [angle,expected] of [[0,[10,65,75]],[90,[155,20,75]],[180,[190,165,75]],[270,[55,200,75]]]) {
    assert.deepEqual(puntoSala({...mesa,orientacion:angle},0,0,75),expected);
  }
});
test('genera una sala vacía o con los siete tipos, nombres escapados y una selección', () => {
  const sala = {ancho_cm:1800,largo_cm:900,muebles:[]};
  assert.match(planoIsometrico(sala,null),/iso-floor/);
  for (const angle of [0,90,180,270]) {
    sala.muebles = muebles.map(m=>({...m,nombre:'<x>',orientacion:angle}));
    const svg = planoIsometrico(sala,3);
    assert.equal((svg.match(/data-iso-id=/g)||[]).length,7);
    assert.equal((svg.match(/aria-current="true"/g)||[]).length,1);
    assert.match(svg,/&lt;x>/);
    assert.doesNotMatch(svg,/NaN|Infinity|<x>/);
  }
});
