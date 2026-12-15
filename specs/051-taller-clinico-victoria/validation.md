# Validación — Taller clínico, pauta y ficha

2026-12-10. Windows, Python 3.12.0, Django 5.2.18, SQLite y Chrome. Se aplicó la migración aditiva 0008 en memoria y en una copia consistente de la base ficticia 8025. Integridad y claves foráneas correctas. La base habitual y el archivo de la demo 8025 se conservaron. La vista previa 8051 usa otra copia con un caso de demostración y cookies propias.

| Requisito | Evidencia |
|---|---|
| RF-051-01 | Chrome generó el código como docente, entró con alias desde otra sesión, registró una atención y rechazó URLs de otro caso y de FarmaTEF. Al cerrar el taller, la URL del registro volvió al ingreso y el código no admitió otro participante. La suite cubrió además caducidad, cupo, ausencia de matrícula, gestión ajena y descarga RAE autorizada. |
| RF-051-02 | La búsqueda del mismo caso aceptó un código SIM con puntos en Enfermería y Laboratorio. El participante solo vio el caso habilitado. |
| RF-051-03 | Chrome emitió la orden con los exámenes esperados y una secuencia distinta. La pantalla marcó acierto en la selección, mostró la diferencia en la secuencia y presentó la pauta después de emitir. La suite verificó configuración válida/incompleta y ausencia de retroalimentación previa. |
| RF-051-04 | Chrome escribió `fce-aps028-03`, abrió la ficha, desactivó el código desde el perfil docente y obtuvo HTTP 403 en el caso y el editor por URL directa. Tras reactivar se recuperó el borrador. La suite verificó además el rechazo de POST y la asignación del docente desde el código. |

`manage.py check` correcto y `makemigrations --check --dry-run` sin cambios. Suite Django con 156 aprobadas y una omitida por requerir PostgreSQL. Capturas del taller y retroalimentación a 390 px en `.test-artifacts/taller-051-capturas/`. La vista previa habilita el acceso temporal solo en la configuración ficticia. Los alias identifican registros en la práctica supervisada y no son una verificación de identidad. Aceptación docente pendiente.

Para reiniciar desde la carpeta del proyecto:

```powershell
$env:CLINITENS_TEST_DATABASE = (Resolve-Path '.test-artifacts/taller-clinico-8051.sqlite3').Path
$env:CLINITENS_TEST_COOKIE_SCOPE = 'taller051'
& '.\.test-artifacts\clinica-019-env\Scripts\python.exe' manage.py runserver 127.0.0.1:8051 --settings=core.test_settings --insecure --noreload
```

La copia original de 8025 permite repetir el ensayo creando otra copia consistente. No revertir 0008 sobre un archivo con datos de taller que se quieran conservar.

## Revisión manual de la pauta docente en la demo 8051

Se preparó y publicó el caso ficticio **Prueba de pauta docente SIM** (`SIM-PAUTA-051`). En dos órdenes, el estudiante comprobó que la retroalimentación señala los exámenes faltantes y adicionales cuando difieren de la pauta, y que muestra **Coincide con la pauta** en **Selección de exámenes** y **Orden de los tubos** cuando selecciona **Panel de pauta A** y **Panel de pauta B**, con **Tubo SIM A** antes de **Tubo SIM B**. Ambas órdenes quedaron en el historial.

## Activación local autorizada — 2026-12-15

Valentina autorizó el push de su rama y la aplicación respaldada de la migración para revisar el prototipo. origin/valentina se actualizó de 21ed296 a f8ac2ef. La suite integrada ejecutó 157 pruebas Django, una omitida, y 17 JavaScript correctas. makemigrations --check --dry-run no detectó cambios.

La migración CliniTensSimulacionApp.0008 se ensayó en una copia consistente y luego se aplicó a la base local con core.local_runtime. Respaldo privado mediante SQLite Backup API en .test-artifacts/activacion051/20261215T195311293232Z/db.sqlite3.before, 1105920 bytes, SHA-256 9eb64d143fd9887c071fcb8401500d41bbe59735118119842eb366b7e69ad5b3. quick_check, foreign_key_check y verificación del esquema correctos en ensayo y destino. Registro de la operación en respaldo.json, aplicada=true.

El prototipo arranca en 127.0.0.1:8021 con core.local_runtime y la opción CLINITENS_TALLER_INVITADOS habilitada en el proceso local de revisión. HTTP 200 en acceso y entrada de talleres, check Django sin incidencias y ninguna migración pendiente. No se crearon casos, invitaciones o participantes durante esta activación.

Recuperación. Antes de restaurar el respaldo, detener escritores y preservar/evaluar operaciones posteriores a la migración. Una restauración completa perdería esas operaciones si no se recuperan previamente. Se conservan respaldo, copia de ensayo y código para una recuperación coordinada.
