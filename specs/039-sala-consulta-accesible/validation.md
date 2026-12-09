# Validación — 039

## Publicación autorizada

La usuaria indicó que le agrada el resultado y solicitó push para compartir con Jonathan; confirmó expresamente la rama valentina. Autorizados commit y push de esta sesión (presentación 039, documentación y scripts operativos 037/038). No se publican bases, respaldos, fixtures, medios o credenciales. La aprobación visual de la usuaria no sustituye aceptación docente completa. Ver COLABORACION_GITHUB.md para obtener código sin ejecutar operaciones de datos automáticamente.

Fecha 2026-12-09. Implementación autorizada por la solicitud de correcciones. Estado inicial: documentación preparada, pruebas aún no ejecutadas.

## Corrección posterior: escala y edición lateral

Solicitud posterior explícita: estante demasiado pequeño y configuración al lado del plano durante edición. Actualizados spec/plan antes de ajustes. En consulta, frontal a todo el ancho de su columna y contenido debajo; eliminado tope de altura 360px, SVG hasta 680px de ancho con superficie clara. En edición, cuadrícula vuelve a plano/configuración lado a lado y frontal en fila siguiente, conforme a la preferencia posterior. DOM plano/editor/frontal coincide con orden de lectura en edición; hidden omite editor en consulta. CSS ?v=039-2 evita conservar caché anterior. No se modifica SVG/Anatomy/JS ni datos.

Reejecutados `manage.py test FarmaTEFApp.tests_sala FarmaTEFApp.tests_control_inventario --settings=core.test_settings --noinput`: 27 correctas, check sin incidencias; `npm.cmd run build`: correcto, Tailwind 4.3.3. Mismo entorno documentado debajo. Vendor solo cambia finales de línea al construir; normalizados para conservar archivos ajenos sin diferencias efectivas.

Navegador con la misma fixture aislada 8039: 1440×1000, consulta con estante ampliado junto al plano; clic Móvil A fila 2 conserva contenido y stock de 25 u. A 1920×1080 SVG medido 680×620.86px; antes estaba limitado a 360px de altura. Al desbloquear, captura confirma configuración a derecha del plano. A 390×844, ambos modos sin desborde (ancho documental 375px con viewport 390), editor visible al desbloquear y hidden al bloquear. Viewport restablecido, pestaña QA cerrada. No se repitió revisión de tableta/lector de pantalla/zoom en esta corrección. Aceptación docente pendiente; el resto de esta página conserva evidencia de la primera versión.

Git inspeccionado: documentos/scripts de activación 037 e inventario 038 modificados/sin seguimiento; conservados. Leídos guía visual, frontend-design, sala.html, sala-farmacia.css/js, views_sala y regresiones existentes. Capturas muestran configuración deshabilitada visible y frontal debajo de panel largo. Sin lectura de .env, credenciales, medios o filas de base habitual en 039.

## Resultado implementado

Plantilla sala.html organiza plano y frontal dentro de la misma cuadrícula superior, contenido bajo el mueble y editor docente después. Cuando bloqueado, aside docente hidden desde servidor y fieldset disabled; los IDs permanecen para inicialización JS. No muestra instrucciones de arrastre ni asignación durante consulta bloqueada. Al desbloquear, controles reaparecen. El alumno conserva selector antes del plano. CSS dos columnas en escritorio y una hasta 800px; mapa limitado a 300px y frontal a 320px en móvil; texto de medicamentos puede partir líneas, stock conserva ancho. Scroll táctil disponible en plano bloqueado. Sin modificaciones JS, servicios, permisos, modelos ni datos habituales.

## Regresiones y build

Entorno `.test-artifacts/venv-demo/Scripts/python.exe`, Python 3.11.1, Django 5.2.18; target de dependencias indicado en AGENTS no existe en esta copia (comprobado en activación previa). `manage.py test FarmaTEFApp.tests_sala FarmaTEFApp.tests_control_inventario --settings=core.test_settings --noinput`: 27 pruebas correctas, check sin incidencias. Incluye URL directa, permisos, CSRF, CAS y guardado denegado con candado. No se añadió suite que replique el layout; corrección de presentación verificada en navegador.

`npm.cmd run build` en theme/static_src: correcto, Tailwind 4.3.3. Sin diferencias efectivas en CSS distribuido/vendor tras build. No se instalaron dependencias. Diff whitespace revisado al cierre.

## Navegador y límites

Fixture nueva `.test-artifacts/sala039-qa.sqlite3`, core.test_settings; script privado `.test-artifacts/sala039_qa.py` derivado de work/sala035_qa.py con cuentas SIM y rutas QA solo en ese proceso, puerto 8039. Primer servidor dentro del aislamiento inaccesible desde navegador; detenido y reiniciado fuera del aislamiento con --reuse, conexión correcta.

- 1440×900: plano y Estante 1 visibles juntos en zona superior, sin panel de configuración entre ambos. Bloquear plano por formulario: editorVisible=false y controles ausentes del árbol accesible. Consulta de Móvil A fila 2 muestra Ácido fólico SIM y 25 u.
- 768×1000 y 390×844: capturas revisadas, una columna, editor oculto; ancho documental 753 y 375 respectivamente, sin desborde horizontal. En móvil, scroll muestra frontal, contenido y tabla plegable sin configuración intermedia.
- Teclado: Enter en enlace Estante 3 selecciona su frontal; Enter en Fondo columna 2 fila 4 muestra Losartán SIM con 25 u. Desbloquear por formulario restaura editorVisible=true. No se modificaron medidas/ubicaciones/stock.
- Alumno SIM: navegación desde práctica hacia sala muestra selector y ubicación con contenido; cero elementos sala-editor y selector visible. Regresión de permisos adicional cubierta por suite citada.

Viewport restablecido y pestaña QA cerrada, servidor 8039 detenido. Servidor habitual 8020 reiniciado con core.local_runtime: check sin incidencias y sin aviso de migraciones pendientes. No se alteró candado de base habitual para probar. Aceptación docente, zoom y prueba con lector de pantalla pendientes; no es auditoría de accesibilidad completa ni prueba de carga. Sin commit/push/despliegue.
