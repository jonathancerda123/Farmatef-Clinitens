import contextlib
import io
import unittest
from types import SimpleNamespace
from deploy.render.respaldo_colaboracion065 import crear_respaldo


class CursorFicticio:
    def __init__(self, *, existing=False, mismatch=False, complete=True):
        self.existing, self.mismatch, self.complete = existing, mismatch, complete
        self.calls = []
        self.row = None

    def __enter__(self): return self
    def __exit__(self, *args): pass

    def execute(self, sql, params=None):
        self.calls.append((sql, params))
        if 'pg_namespace' in sql: self.row = (1,) if self.existing else None
        elif 'to_regclass' in sql: self.row = ('manifest',) if self.complete else (None,)
        elif 'SELECT count(*)' in sql: self.row = (11 if '__manifest065' in sql else 2,)
        elif 'SELECT NOT EXISTS' in sql: self.row = (not self.mismatch,)

    def fetchone(self): return self.row
    def fetchall(self):
        return [(x,) for x in ['auth_user', 'django_migrations', 'CliniTensDocenteApp_curso', 'UsuarioApp_profile', *[f'ficticia{i}' for i in range(7)]]]


class Respaldo065Tests(unittest.TestCase):
    def run_backup(self, cursor, vendor='postgresql'):
        conn=SimpleNamespace(vendor=vendor, cursor=lambda:cursor, ops=SimpleNamespace(quote_name=lambda x:'"'+x.replace('"','""')+'"'))
        with contextlib.redirect_stdout(io.StringIO()) as output:
            crear_respaldo(conn, contextlib.nullcontext)
        return output.getvalue()

    def test_copia_cada_tabla_y_verifica_contenido_antes_de_completar(self):
        cursor=CursorFicticio()
        output=self.run_backup(cursor)
        self.assertEqual(sum(' AS TABLE ' in sql for sql,_ in cursor.calls),11)
        self.assertEqual(sum('EXCEPT ALL' in sql for sql,_ in cursor.calls),11)
        self.assertEqual(sum('INSERT INTO' in sql for sql,_ in cursor.calls),11)
        self.assertIn('contenido coinciden',output)
        self.assertEqual(cursor.calls[0][0],'SET TRANSACTION ISOLATION LEVEL REPEATABLE READ')

    def test_no_reemplaza_respaldo_previos(self):
        cursor=CursorFicticio(existing=True)
        self.assertIn('sin reemplazar',self.run_backup(cursor))
        self.assertFalse(any('CREATE' in sql for sql,_ in cursor.calls))

    def test_falla_si_el_contenido_no_coincide(self):
        with self.assertRaises(RuntimeError): self.run_backup(CursorFicticio(mismatch=True))

    def test_falla_si_respaldo_existente_no_tiene_manifiesto(self):
        with self.assertRaises(RuntimeError): self.run_backup(CursorFicticio(existing=True,complete=False))

    def test_no_abre_sqlite(self):
        cursor=CursorFicticio()
        with self.assertRaises(RuntimeError): self.run_backup(cursor,vendor='sqlite')
        self.assertEqual(cursor.calls,[])
