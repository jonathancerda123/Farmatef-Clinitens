# Validación

Se ensayó la migración 0016 en memoria mediante `core.test_settings`. Las 62 pruebas de FarmaTEF dieron 61 correctas y una omitida. Se comprobó acceso compartido, matrícula, control de fecha, cierre, reenvío, edición y saldo auditados por práctica y alumno. El cotejo de migraciones no detectó diferencias.

La suite de homeApp, UsuarioApp, CliniTensDocenteApp, CliniTensFichaApp, FarmaTEFApp y CliniTensSimulacionApp ejecutó 164 pruebas con 163 aprobadas y una omitida. Se adaptaron las expectativas de aislamiento por docente al catálogo común. Se conservó el ámbito anterior para cursos y configuración de las salas.

Antes de migrar una base persistente, crear un respaldo consistente.

Con autorización explícita se respaldó SQLite local en `.test-artifacts/db.before-0016-20261217-200135.sqlite3` mediante SQLite backup y `quick_check=ok`. Se aplicó y verificó 0016 con `core.local_runtime`. Reinicio de 8021 correcto, checks sin avisos y cuatro rutas de inventario/códigos/historial respondieron HTTP 302 al inicio de sesión. La aceptación visual con cuentas locales queda pendiente.
