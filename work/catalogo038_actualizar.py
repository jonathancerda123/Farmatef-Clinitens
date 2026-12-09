"""Reemplazo local solicitado el 2026-12-09; catálogo oficial y existencias SIM."""
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import unicodedata
from datetime import datetime, timezone, timedelta

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
DATA = ROOT / 'FarmaTEFApp' / 'data'
SOURCE = ROOT / 'db.sqlite3'
FUENTE = 'Arsenal Farmacoterapéutico APS 2024–2026'
NOTE = 'SIMULACIÓN: precio y stock ficticios. '


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)


def integrity(path):
    with readonly(path) as db:
        if db.execute('PRAGMA quick_check').fetchall() != [('ok',)]:
            raise RuntimeError('Integridad SQLite incorrecta')


def copy_database(source, destination):
    with readonly(source) as origin, sqlite3.connect(destination) as target:
        origin.backup(target)
    integrity(destination)


def alphabetical(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text.casefold()) if not unicodedata.combining(c))


def replace_catalogue():
    import django
    django.setup()
    from django.conf import settings
    from django.contrib.auth import get_user_model
    from django.db import transaction
    from django.utils import timezone as tz
    from FarmaTEFApp.models import Medicamento, LoteInventario, MovimientoInventario, RecetaLinea
    from FarmaTEFApp.models_sala import SalaFarmacia, UbicacionMedicamento
    from FarmaTEFApp.geometria_sala import compartimentos
    from FarmaTEFApp.management.commands.reemplazar_arsenal_aps import presentation_name
    from FarmaTEFApp.movimientos import registrar_alta
    from FarmaTEFApp.sala import asignar_ubicacion

    target = Path(settings.DATABASES['default']['NAME']).resolve()
    if target != SOURCE and (target.parent != ROOT / '.test-artifacts' or not target.name.startswith('catalogo038-ensayo-')):
        raise RuntimeError('Destino fuera del alcance')
    records = json.loads((DATA / 'arsenal_aps_2024_2026.json').read_text(encoding='utf-8'))
    legacy = set(json.loads((DATA / 'vademecum_2023_nombres.json').read_text(encoding='utf-8')))
    records.sort(key=lambda item: alphabetical(presentation_name(item)))
    assert len(records) == 363 and len({presentation_name(r) for r in records}) == 363
    today = tz.localdate()
    with transaction.atomic():
        owner = get_user_model().objects.get(username='valita', is_active=True)
        current = Medicamento.objects.select_for_update().filter(creado_por=owner)
        old_ids = list(current.values_list('pk', flat=True))
        if len(old_ids) != 109 or set(current.values_list('nombre', flat=True)) != legacy:
            raise RuntimeError('El catálogo cambió o ya se aplicó; se aborta sin duplicar')
        if LoteInventario.objects.filter(medicamento_id__in=old_ids).exists() or RecetaLinea.objects.filter(medicamento_id__in=old_ids).exists():
            raise RuntimeError('El catálogo anterior tiene historia; no eliminar')
        if UbicacionMedicamento.objects.filter(medicamento_id__in=old_ids).exists():
            raise RuntimeError('El catálogo anterior tiene ubicaciones; revisar antes de reemplazar')
        room = SalaFarmacia.objects.select_for_update().get(propietario=owner)
        furniture_before = list(room.muebles.order_by('pk').values())
        shelves = list(room.muebles.filter(tipo='sliding').order_by('pk'))
        if len(shelves) != 4 or any(len(compartimentos(s)) != 35 for s in shelves):
            raise RuntimeError('La configuración de estantes cambió')
        # ProtectedError de cualquier otra relación cancela toda la transacción.
        deleted, _ = Medicamento.objects.filter(pk__in=old_ids, creado_por=owner).delete()
        if deleted != 109:
            raise RuntimeError('La eliminación afectó relaciones inesperadas')
        result = []
        for index, record in enumerate(records):
            name = presentation_name(record)
            token = int(hashlib.sha256(name.encode('utf-8')).hexdigest()[:8], 16)
            form = alphabetical(record['forma'])
            price = 100 + token % 29 * 50 if any(x in form for x in ('comprimido', 'capsula', 'gragea')) else 1000 + token % 77 * 250
            medicine = Medicamento(
                creado_por=owner, nombre=name, principio_activo=record['nombre'],
                forma_farmaceutica=record['forma'], concentracion=record['concentracion'],
                clasificacion=record['clasificacion'], observaciones=NOTE + record['observaciones'],
                fuente_documental=FUENTE, precio=price, stock_minimo=30, activo=True,
            )
            medicine.full_clean()
            medicine.save()
            units = 20 + ((index * 17) % 45) * 5
            lot = registrar_alta(LoteInventario(
                medicamento=medicine, numero_lote=f'SIM-APS-038-{index+1:03d}',
                vence_el=today + timedelta(days=180 + (index * 97) % 720),
                unidades=units, es_simulado=True, registrado_por=owner,
            ), owner)
            shelf_index = min(index // 91, 3)
            local_index = index - shelf_index * 91
            group_size = 91 if shelf_index < 3 else 90
            shelf = shelves[shelf_index]
            slot = compartimentos(shelf)[local_index * 35 // group_size]
            room.refresh_from_db()
            asignar_ubicacion(owner, owner, medicine.pk, shelf.pk, slot, room.version)
            result.append({'nombre': name, 'precio_clp_ficticio': price, 'stock_ficticio': units,
                           'lote_simulado': lot.numero_lote, 'vence_el_simulado': str(lot.vence_el),
                           'estante': shelf.nombre, 'compartimento': slot, 'pagina_pdf': record['pagina']})
        actual = Medicamento.objects.filter(creado_por=owner)
        assert actual.count() == actual.filter(activo=True).count() == 363
        assert set(actual.values_list('nombre', flat=True)) == {presentation_name(r) for r in records}
        for record, expected in zip(records, result):
            med = actual.get(nombre=expected['nombre'])
            assert (med.principio_activo, med.concentracion, med.forma_farmaceutica, med.clasificacion, med.observaciones, med.precio) == (
                record['nombre'], record['concentracion'], record['forma'], record['clasificacion'], NOTE + record['observaciones'], expected['precio_clp_ficticio'])
            lot = med.lotes.get()
            assert lot.unidades == expected['stock_ficticio'] and lot.es_simulado and lot.vence_el > today
            movement = MovimientoInventario.objects.get(lote=lot)
            assert movement.sentido == 'entrada' and movement.cantidad == movement.saldo_posterior == lot.unidades and movement.saldo_anterior == 0
            location = med.ubicacion_farmacia
            location.full_clean()
            assert location.mueble.sala_id == room.pk and location.mueble.tipo == 'sliding'
            assert location.compartimento == expected['compartimento']
        assert list(room.muebles.order_by('pk').values()) == furniture_before
    from django.core.management import call_command
    call_command('check', verbosity=0)
    output = Path(sys.argv[sys.argv.index('--output') + 1])
    summary = {'propietario': 'valita', 'eliminados_sin_historia': 109, 'medicamentos': 363,
               'lotes_simulados': 363, 'movimientos_entrada': 363, 'ubicaciones_validas': 363,
               'muebles_sin_cambios': True, 'unidades_ficticias': sum(r['stock_ficticio'] for r in result),
               'precio_min_clp': min(r['precio_clp_ficticio'] for r in result),
               'precio_max_clp': max(r['precio_clp_ficticio'] for r in result),
               'por_estante': {s.nombre: sum(r['estante'] == s.nombre for r in result) for s in shelves}}
    output.write_text(json.dumps({'resumen': summary, 'catalogo': result}, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=True), flush=True)


if '--worker' in sys.argv:
    replace_catalogue()
else:
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    directory = ROOT / '.test-artifacts' / 'catalogo038' / stamp
    directory.mkdir(parents=True, exist_ok=False)
    backup = directory / 'db.sqlite3.before'
    rehearsal = ROOT / '.test-artifacts' / f'catalogo038-ensayo-{stamp}.sqlite3'
    integrity(SOURCE)
    copy_database(SOURCE, backup)
    source_hash = digest(SOURCE)
    copy_database(backup, rehearsal)
    metadata = {'autorizacion': 'Solicitud explícita de reemplazo local, 2026-12-09',
                'respaldo': str(backup), 'sha256': digest(backup), 'bytes': backup.stat().st_size,
                'quick_check': 'ok', 'aplicado': False}
    manifest = directory / 'respaldo.json'
    manifest.write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    environment = os.environ.copy()
    environment['CLINITENS_READ_ENV'] = '0'
    environment['DJANGO_SETTINGS_MODULE'] = 'core.test_settings'
    environment['CLINITENS_TEST_DATABASE'] = str(rehearsal)
    subprocess.run([sys.executable, __file__, '--worker', '--output', str(directory / 'ensayo.json')],
                   cwd=ROOT, env=environment, check=True)
    integrity(rehearsal)
    if digest(SOURCE) != source_hash or digest(backup) != metadata['sha256']:
        raise RuntimeError('Origen/respaldo cambiaron durante el ensayo; no aplicar')
    environment['DJANGO_SETTINGS_MODULE'] = 'core.local_runtime'
    environment.pop('CLINITENS_TEST_DATABASE', None)
    subprocess.run([sys.executable, __file__, '--worker', '--output', str(directory / 'resultado.json')],
                   cwd=ROOT, env=environment, check=True)
    integrity(SOURCE)
    trial = json.loads((directory / 'ensayo.json').read_text(encoding='utf-8'))
    final = json.loads((directory / 'resultado.json').read_text(encoding='utf-8'))
    assert trial == final, 'El resultado difiere del ensayo'
    metadata.update(aplicado=True, ensayo=str(rehearsal), quick_check_posterior='ok', resumen=final['resumen'])
    manifest.write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    print(json.dumps(metadata, indent=2), flush=True)
