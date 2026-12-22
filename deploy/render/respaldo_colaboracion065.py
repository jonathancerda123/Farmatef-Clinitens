"""Copia interna consistente de datos públicos antes de 065; no imprime filas.

No es un dump independiente: recuperación mediante esquema/migraciones de la
versión anterior y copia de datos; conserva backups 035/061 por separado.
"""
import os
import sys
from pathlib import Path

SCHEMA = "backup_colaboracion065"


def crear_respaldo(connection, atomic):
    if connection.vendor != "postgresql":
        raise RuntimeError("RESPALDO_065 requiere PostgreSQL; no se continuó.")
    quote = connection.ops.quote_name
    with atomic():
        with connection.cursor() as cursor:
            cursor.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ")
            cursor.execute("SELECT pg_advisory_xact_lock(650065)")
            cursor.execute("SELECT 1 FROM pg_namespace WHERE nspname=%s", [SCHEMA])
            if cursor.fetchone():
                cursor.execute("SELECT to_regclass(%s)", [SCHEMA + ".__manifest065"])
                if not cursor.fetchone()[0]:
                    raise RuntimeError("RESPALDO_065 previo incompleto; revisar antes de continuar.")
                cursor.execute(f"SELECT count(*) FROM {quote(SCHEMA)}.__manifest065")
                count = cursor.fetchone()[0]
                if count < 10:
                    raise RuntimeError("RESPALDO_065 manifiesto incompleto.")
                print(f"RESPALDO_065 copia previa verificada conservada: {count} tablas; sin reemplazar.", flush=True)
                return
            cursor.execute("SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename")
            tables = [row[0] for row in cursor.fetchall()]
            required = {"auth_user", "django_migrations", "CliniTensDocenteApp_curso", "UsuarioApp_profile"}
            if not required.issubset(tables):
                raise RuntimeError("RESPALDO_065 no encontró todas las tablas académicas requeridas.")
            cursor.execute(f"CREATE SCHEMA {quote(SCHEMA)}")
            for table in tables:
                source = f'{quote("public")}.{quote(table)}'
                target = f'{quote(SCHEMA)}.{quote(table)}'
                cursor.execute(f"CREATE TABLE {target} AS TABLE {source}")
                cursor.execute(f"SELECT count(*) FROM {source}")
                count = cursor.fetchone()[0]
                cursor.execute(f"SELECT count(*) FROM {target}")
                if cursor.fetchone()[0] != count:
                    raise RuntimeError("RESPALDO_065 conteo diferente; transacción revertida.")
                cursor.execute(f"SELECT NOT EXISTS ((TABLE {source} EXCEPT ALL TABLE {target}) UNION ALL (TABLE {target} EXCEPT ALL TABLE {source}))")
                if not cursor.fetchone()[0]:
                    raise RuntimeError("RESPALDO_065 contenido diferente; transacción revertida.")
                # Only table names and counts, never row data, enter the manifest.
                if table == tables[0]:
                    cursor.execute(f"CREATE TABLE {quote(SCHEMA)}.__manifest065 (tabla text PRIMARY KEY, filas bigint NOT NULL)")
                cursor.execute(f"INSERT INTO {quote(SCHEMA)}.__manifest065 (tabla, filas) VALUES (%s, %s)", [table, count])
            print(f"RESPALDO_065 copia consistente verificada: {len(tables)} tablas; conteos y contenido coinciden; esquema {SCHEMA}.", flush=True)


def main():
    if os.environ.get("DJANGO_SETTINGS_MODULE") != "core.render_demo_settings":
        raise RuntimeError("RESPALDO_065 solo admite la demo Render.")
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import django
    django.setup()
    from django.db import connection, transaction
    crear_respaldo(connection, transaction.atomic)


if __name__ == "__main__":
    main()
