# Validación

Suite aislada con `core.test_settings`: 171 pruebas, 170 aprobadas y una omitida. Regresiones específicas verifican retiro y restauración auditados, conservación del saldo, acceso de alumno denegado a retiro, borradores propios, evaluaciones protegidas, códigos activos, casos con actividad, cuentas inactivas con y sin relaciones y atenciones finalizadas. El cotejo de migraciones no detectó cambios. No se aplican migraciones ni se eliminan datos de la base local durante la validación.

Se reinició el servidor local 8021. Django reportó checks correctos y la pantalla de acceso respondió HTTP 200. La revisión visual autenticada por la usuaria queda pendiente.
