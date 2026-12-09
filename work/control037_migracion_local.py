"""Activación local autorizada el 2026-12-09; no inspecciona filas."""
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
SOURCE = ROOT / 'db.sqlite3'
STAMP = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
DIRECTORY = ROOT / '.test-artifacts' / 'activacion037' / STAMP
TARGET = ('FarmaTEFApp', '0013_movimientoinventario_medicamento_precio_and_more')
ALLOWED = [('FarmaTEFApp', '0012_zona_entrada', False), (*TARGET, False)]


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)


def verify(path, schema=False):
    with readonly(path) as db:
        if db.execute('PRAGMA quick_check').fetchall() != [('ok',)]:
            raise RuntimeError('Integridad SQLite incorrecta')
        if schema:
            for table, required in {
                'FarmaTEFApp_salafarmacia': {'plano_bloqueado'},
                'FarmaTEFApp_medicamento': {'precio'},
                'FarmaTEFApp_movimientoinventario': {'cantidad', 'saldo_anterior', 'saldo_posterior'},
            }.items():
                columns = {row[1] for row in db.execute(f'PRAGMA table_info("{table}")')}
                if not required.issubset(columns):
                    raise RuntimeError(f'Esquema incompleto: {table}')


os.environ['CLINITENS_READ_ENV'] = '0'
os.environ['DJANGO_SETTINGS_MODULE'] = 'core.local_runtime'
import django
django.setup()
from django.conf import settings
from django.core.management import call_command
from django.db import connection
from django.db.migrations.executor import MigrationExecutor

if Path(settings.DATABASES['default']['NAME']).resolve() != SOURCE.resolve():
    raise RuntimeError('Destino inesperado')
plan = [(m.app_label, m.name, backwards) for m, backwards in MigrationExecutor(connection).migration_plan([TARGET])]
if plan not in (ALLOWED, ALLOWED[1:]):
    raise RuntimeError(f'Plan inesperado; no se modifica la base: {plan}')
connection.close()
DIRECTORY.mkdir(parents=True, exist_ok=False)
backup = DIRECTORY / 'db.sqlite3.before'
rehearsal = ROOT / '.test-artifacts' / f'activacion037-ensayo-{STAMP}.sqlite3'
verify(SOURCE)
with readonly(SOURCE) as source, sqlite3.connect(backup) as destination:
    source.backup(destination)
verify(backup)
source_hash = digest(SOURCE)
with readonly(backup) as source, sqlite3.connect(rehearsal) as destination:
    source.backup(destination)
metadata = {'fecha': STAMP, 'autorizacion': 'Usuaria: autorizo, 2026-12-09',
            'origen': str(SOURCE), 'respaldo': str(backup), 'bytes': backup.stat().st_size,
            'sha256': digest(backup), 'quick_check': 'ok', 'plan': plan, 'aplicada': False}
manifest = DIRECTORY / 'respaldo.json'


def record():
    manifest.write_text(json.dumps(metadata, indent=2), encoding='utf-8')


record()
environment = os.environ.copy()
environment['CLINITENS_TEST_DATABASE'] = str(rehearsal)
subprocess.run([sys.executable, 'manage.py', 'migrate', *TARGET, '--settings=core.test_settings', '--noinput'],
               cwd=ROOT, env=environment, check=True)
verify(rehearsal, schema=True)
metadata['ensayo'] = {'archivo': str(rehearsal), 'quick_check': 'ok', 'esquema': 'verificado'}
record()
if digest(SOURCE) != source_hash or digest(backup) != metadata['sha256']:
    raise RuntimeError('La base o el respaldo cambiaron; no se aplica')
current_plan = [(m.app_label, m.name, backwards) for m, backwards in MigrationExecutor(connection).migration_plan([TARGET])]
if current_plan != plan:
    raise RuntimeError('El plan cambió; no se aplica')
call_command('migrate', *TARGET, interactive=False, verbosity=1)
if MigrationExecutor(connection).migration_plan([TARGET]):
    raise RuntimeError('Quedan migraciones del objetivo pendientes')
connection.close()
verify(SOURCE, schema=True)
metadata.update(aplicada=True, quick_check_posterior='ok', esquema='verificado')
record()
call_command('check')
print(json.dumps(metadata, indent=2), flush=True)
