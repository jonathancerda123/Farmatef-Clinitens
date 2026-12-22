import test from 'node:test';
import assert from 'node:assert/strict';
import {filtrarMedicamentos} from './sala-filtros.js';
const productos=[{id:1,nombre:'Ácido fólico',concentracion:'5 mg',forma:'Comprimido',mueble_id:4},{id:2,nombre:'Hierro',concentracion:'100 mg',forma:'Jarabe',mueble_id:8},{id:3,nombre:'Ácido acetilsalicílico',concentracion:'100 mg',forma:'Comprimido',mueble_id:null}];
test('búsqueda ignora tildes y combina palabras de nombre y presentación',()=>{assert.deepEqual(filtrarMedicamentos(productos,'ACIDO 100 comprimido').map(p=>p.id),[3]);assert.equal(filtrarMedicamentos(productos,'jarabe')[0].id,2)});
test('combina estante y texto, distingue sin ubicación',()=>{assert.deepEqual(filtrarMedicamentos(productos,'acido','4').map(p=>p.id),[1]);assert.deepEqual(filtrarMedicamentos(productos,'','pendiente').map(p=>p.id),[3]);assert.deepEqual(filtrarMedicamentos(productos,'hierro','4'),[])});
test('vacío, limpieza y orden no modifican catálogo ni amplían subconjunto autorizado',()=>{const before=JSON.stringify(productos);assert.deepEqual(filtrarMedicamentos(productos).map(p=>p.id),[3,1,2]);assert.deepEqual(filtrarMedicamentos([],'acido'),[]);assert.deepEqual(filtrarMedicamentos([productos[1]],'acido'),[]);assert.equal(JSON.stringify(productos),before)});
