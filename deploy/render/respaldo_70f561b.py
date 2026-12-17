"""Copia interna consistente de FarmaTEF antes de migraciones aditivas 0014–0016."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
if os.environ.get('DJANGO_SETTINGS_MODULE', 'core.render_demo_settings') != 'core.render_demo_settings':
    raise RuntimeError('Solo demo Render.')
os.environ['DJANGO_SETTINGS_MODULE'] = 'core.render_demo_settings'
import django
django.setup()
from django.db import connection, transaction

if connection.vendor != 'postgresql':
    raise RuntimeError('Requiere PostgreSQL.')
schema = 'backup_035_70f561b'
q = connection.ops.quote_name
with transaction.atomic():
    with connection.cursor() as c:
        c.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ')
        c.execute('SELECT 1 FROM pg_namespace WHERE nspname=%s', [schema])
        if c.fetchone():
            print('RESPALDO_035 esquema previo conservado; sin reemplazar copia.', flush=True)
        else:
            tables = [t for t in connection.introspection.table_names(c) if t.lower().startswith('farmatefapp_')]
            if not tables:
                raise RuntimeError('No se encontraron tablas FarmaTEF.')
            c.execute(f'CREATE SCHEMA {q(schema)}')
            for table in tables:
                source = f'{q("public")}.{q(table)}'
                target = f'{q(schema)}.{q(table)}'
                c.execute(f'CREATE TABLE {target} AS TABLE {source}')
                c.execute(f'SELECT (SELECT count(*) FROM {source}) = (SELECT count(*) FROM {target})')
                if not c.fetchone()[0]:
                    raise RuntimeError('Conteo de respaldo no coincide.')
            print(f'RESPALDO_035 copia interna verificada: {len(tables)} tablas; esquema {schema}.', flush=True)
