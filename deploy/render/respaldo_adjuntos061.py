"""Snapshot interno previo a la migración aditiva; nunca imprime filas."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
if os.environ.get("DJANGO_SETTINGS_MODULE") != "core.render_demo_settings":
    raise RuntimeError("Solo demo Render.")
import django
django.setup()
from django.db import connection, transaction


if connection.vendor != "postgresql":
    raise RuntimeError("Requiere PostgreSQL.")
schema = "backup_adjuntos061"
quote = connection.ops.quote_name
with transaction.atomic():
    with connection.cursor() as cursor:
        cursor.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ")
        cursor.execute("SELECT 1 FROM pg_namespace WHERE nspname=%s", [schema])
        if cursor.fetchone():
            print("RESPALDO_061 copia previa conservada; sin reemplazar.", flush=True)
        else:
            tables = [name for name in connection.introspection.table_names(cursor)
                      if name.lower().startswith("clinitensdocenteapp_")]
            if not tables:
                raise RuntimeError("No hay tablas clínicas para respaldar.")
            cursor.execute(f"CREATE SCHEMA {quote(schema)}")
            for table in tables:
                source = f'{quote("public")}.{quote(table)}'
                target = f'{quote(schema)}.{quote(table)}'
                cursor.execute(f"CREATE TABLE {target} AS TABLE {source}")
                cursor.execute(f"SELECT (SELECT count(*) FROM {source}) = (SELECT count(*) FROM {target})")
                if not cursor.fetchone()[0]:
                    raise RuntimeError("Conteo del respaldo no coincide.")
            print(f"RESPALDO_061 copia clínica consistente verificada: {len(tables)} tablas.", flush=True)
