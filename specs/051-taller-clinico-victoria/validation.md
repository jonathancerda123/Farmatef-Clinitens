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
