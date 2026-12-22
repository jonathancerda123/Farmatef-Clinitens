# Validación 065
Implementación local en checkout aislado codex/pruebas-render. Sin publicación, migración de Render ni asignaciones reales. Main y cambios previos conservados; no se consultaron .env, SQLite recibido, media ni credenciales.

## Entorno y comandos ejecutados
Python 3.11.1 y Django 5.2.18 mediante .test-artifacts/venv-demo/Scripts/python.exe; configuración independiente core.test_settings, SQLite en memoria y medios temporales.
- manage.py check --settings=core.test_settings: sin problemas.
- manage.py test homeApp UsuarioApp CliniTensDocenteApp CliniTensFichaApp FarmaTEFApp CliniTensSimulacionApp --settings=core.test_settings: 233 pruebas en 13.765 s, 232 correctas y una omitida.
- manage.py makemigrations --check --dry-run --settings=core.test_settings: No changes detected.
- npm.cmd run build, desde theme/static_src: Tailwind 4.3.3 correcto.

## Evidencia funcional
18 regresiones nuevas en tests_colaboracion_casos.py: asignación administrativa múltiple atómica, principal ADMIN, rechazo de cargos/áreas incompatibles, URL directa permitida/denegada, consulta/edición/adjuntos privados, CAS de contenido/asignación, formulario obsoleto sin añadir archivos, uso del mismo caso en dos secciones propias, actividad sin curso del actor, rechazo de curso ajeno, revocación conservando actividades y evaluaciones, prohibición de borrar el caso por colaborar, control de cambio de área y de acceso inactivo. Edición por administración técnica deshabilitada para evitar omitir CAS.
Migración 0014 aditiva probada por la suite: contenido_version y M2M de colaboradores; sin relleno de asignaciones.

Navegador: páginas generadas por Django con fixtures ficticias y CSS compilado real; formulario de asignación revisado en escritorio y 390x844, dos seleccionados, nombres largos legibles, botones alineados y sin desborde horizontal (scrollWidth 375 <= viewport 390). Listado muestra una única tarjeta con principal y ambos colaboradores. Es una previsualización estática: los POST se verificaron mediante la suite, no desde esa maqueta. Recursos JS secundarios no servidos en la maqueta; no acredita toda la navegación móvil.

## Límites y publicación pendiente
CAS y denegaciones comprobados con SQLite; no se ejecutó una prueba real de concurrencia PostgreSQL ni carga. En PostgreSQL las vistas usan bloqueo de la misma fila del caso para serializar cambios de asignación y contenido. Mantener revisión autenticada después de publicar.
Antes de publicar/migrar se requiere autorización específica y respaldo actualizado verificado de PostgreSQL y adjuntos; el snapshot 064 no sustituye uno nuevo. Reversión coordinada con código/datos: exportar las nuevas asignaciones antes de retirar su tabla/columnas, sin borrar archivos ni historial. No ejecutado en Render. La usuaria hará las asignaciones manualmente.

## Publicación autorizada
La usuaria autorizó commit/push, respaldo actualizado, migración y despliegue gratuito en la rama Render, sin main ni asignaciones. Se prepara snapshot interno nuevo backup_colaboracion065 antes de migrate, con la misma verificación transaccional de conteos/contenido de 064; conserva copias previas. Incluye adjuntos privados PostgreSQL. No es una copia independiente y no protege ante vencimiento o pérdida de la base Free. Ante fallo de respaldo, el arranque se detiene antes de migrar.

Commit funcional 5be0d0de6de4ab16e7dc90222c59b8442925afd1 publicado en origin/codex/pruebas-render. Render inició despliegue manual dep-dcku1vvavr4c73dpj46g en el servicio Free existente. Dieciséis comprobaciones de configuración/respaldo correctas, 37.224 s; la primera ejecución carecía del controlador PostgreSQL en el intérprete local, resuelta utilizando PYTHONPATH=.test-artifacts/render035-deps (dependencias Render existentes), sin instalar ni cambiar dependencias. Pendiente verificar respaldo, migración y estado Live.

## Cierre de publicación
Render dep-dcku1vvavr4c73dpj46g: Deploy succeeded | Live, commit 5be0d0de6de4ab16e7dc90222c59b8442925afd1, servicio Free srv-dcheof9ksfps739ufeng. Registro de arranque 21-12-2026 GMT-3: 23:32:56 RESPALDO_065 copia consistente verificada de 54 tablas, conteos/contenido coinciden, esquema backup_colaboracion065; copias 064/061 conservadas. 23:33:13 migración CliniTensDocenteApp.0014 OK; 23:33:28 servicio Live. Compilación correcta; avisos HSTS W005/W021 existentes, sin cambios en esa configuración.

Revisión autenticada en Brave con cuenta administradora, solo navegación/GET: tres casos conservados, colaboradores Sin docentes asignados; Ernesto/Roberto conservan responsable efectivo admin y el caso previo de Sandro conserva su responsable. Conteos de adjuntos visibles 4/3/0 y actividades 1/1/2, coincidentes con la lectura anterior al despliegue. Miniaturas visibles. Formulario de Ernesto muestra principal seleccionable admin (@admin), colaboradores Camila Enfermería y Sandro Ambos, casillas vacías y Guardar asignación. Se abrió/cerró el selector sin seleccionar ni guardar. Principal heredado null sigue vacío en el formulario hasta elección manual; listado conserva fallback a autor. No se escribió ninguna asignación ni se modificaron cursos/áreas de usuarios. La usuaria hará las asignaciones según guia.md.

Main local permanece 1a0531ca81c73b951ae4f92e847c58059fe2f3cf y no recibió push. Sin nuevos servicios, gastos ni eliminación de datos/fotos. La copia es interna en la misma base gratuita; no se afirma respaldo independiente ni ensayo de restauración. No se probaron guardados reales por petición expresa de dejar las asignaciones a la usuaria; los guardados y denegaciones están cubiertos en fixtures locales.
