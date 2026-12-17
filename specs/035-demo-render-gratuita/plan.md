# Plan técnico — 035

## Actualización desde valentina — 2026-12-17

Solicitud explícita de incluir en el Render existente los cambios nuevos de valentina. Referencia consultada con git fetch origin valentina: 2766cfc (incluye fa56db6), ubicación de inventario y giro de plano 3D de spec 052. Integrar origin/valentina solo en codex/pruebas-render, conservando core/render_demo_settings, scripts de despliegue, opción de talleres y base PostgreSQL existente. No hay migraciones ni dependencias nuevas entre 817a5f0 y 2766cfc. Antes del merge registrar las notas propias pendientes y descartar solo los artefactos de build que produjo esta copia aislada; preservar el trabajo local del manual en la carpeta principal. Validar suite Django, regresiones Render, JavaScript, cotejo y build. Publicar la integración en la rama autorizada y desplegar su commit exacto en srv-dcheof9ksfps739ufeng; verificar login/taller y recursos de sala actualizados. Main parte en 2766cfc y no se modifica. Mantener Free, URL con -demo y cancelación del servicio nuevo.

## Reanudación — 2026-12-16

Cambio de dirección CANCELADO por la usuaria el 16/12: el renombrado solo cambió la etiqueta; se restauró clinitens-farmatef-demo. Se llegó a preparar un formulario de servicio nuevo, pero NO se creó el recurso y el formulario se cerró al interrumpirse la tarea. La usuaria pidió conservar el servicio y enlace existentes. No crear ni suspender servicios por este plan anterior. Mantener https://clinitens-farmatef-demo.onrender.com/ salvo nueva solicitud explícita.

Corrección posterior autorizada: definir CLINITENS_TALLER_INVITADOS mediante env.bool en core/render_demo_settings.py, con default False. Añadir regresión que importe la configuración pública y consulte login/entrada de taller con la opción habilitada y deshabilitada, sin conectar ninguna base. Ejecutar también TallerClinicoTests y DAUPresentationTests existentes. Publicar la corrección solo en codex/pruebas-render, añadir CLINITENS_TALLER_INVITADOS=1 en el servicio Free y desplegar el commit nuevo. Comprobar enlace visible y formulario público sin generar participantes ni tocar la sesión admin de la usuaria.

La solicitud de retomar el despliegue conserva presupuesto cero y datos ficticios. La preparación continúa sin commit en codex/pruebas-render, avanzada mediante fast-forward desde 5085059 hasta valentina 817a5f0, que ya incluye main 8d7f547 y la integración clínica de Jonathan del 15/12; no se modificaron las ramas principales ni los cambios locales del manual 047. Antes del avance se resguardaron las tres adiciones documentales propias de noviembre; la configuración nueva sin seguimiento se conservó. Se repitieron diez regresiones de Render, 157 Django (una omitida), 17 JS y build, con resultados correctos. La publicación Git sigue pendiente de autorización explícita; no se crearon recursos externos. Si se crea PostgreSQL el 16/12, sus 30 días alcanzarían aproximadamente hasta el 15/01/2027, según la hora exacta del proveedor.

Spec: [spec.md](spec.md). Preparación/pruebas gratuitas autorizadas; sin publicación realizada.

## Base inspeccionada

Rama local actual: valentina, HEAD 5085059; main local en el mismo commit. Según referencias locales, valentina tiene dos commits pendientes respecto de origin/valentina; no se ejecutó fetch y no se afirma el estado remoto actual. La rama de Jonathan es parte del flujo indicado por la usuaria; no aparece como rama local en esta copia.

El árbol contiene modificaciones y archivos nuevos de 033/034 y otros trabajos, incluidos core/middleware.py, core/context_processors.py y UsuarioApp/migrations/0004_profile_area_docente_and_more.py. No mover, guardar en stash, descartar, publicar ni adjudicar esos cambios a 035 automáticamente.

## Integración y ramas propuestas

1. Preparar archivos de despliegue en una rama temporal codex/pruebas-render basada en main, con checkout/worktree aislado cuando se implemente. No copiar trabajo ajeno incompleto a esa rama.
2. Registrar exactamente qué versión y cambios de las ramas del equipo estarán incluidos en la demo. Integrar los trabajos locales necesarios mediante el flujo habitual y con autorización para commit/push.
3. Revisar e integrar la preparación Render en main. Conectar el servicio a main y mantener despliegue manual inicialmente, evitando recompilar por cada cambio de desarrollo.
4. Conservar las ramas personales; main sigue siendo la versión integrada. La cuarta rama es temporal y no necesita sincronizarse por separado durante todo el proyecto.

La primera revisión no creó ramas. Tras la confirmación de inicio de sesión se creó `codex/pruebas-render` desde main (5085059) en `.test-artifacts/render035-worktree`; la carpeta principal permanece en valentina. No se copiaron los cambios locales de 033/034/sala de farmacia a esa rama.

## Preparación implementada localmente

- `core/render_demo_settings.py`: exige bandera de demo, secreto suficiente, host onrender.com y PostgreSQL explícito con TLS; desactiva lectura de .env antes de importar la configuración común. DEBUG y cookies seguras no pueden relajarse por variables heredadas. WhiteNoise sirve solo estáticos.
- `.python-version`: Python 3.12 con parche resuelto por Render. Node 22 configurado en la guía; build local realizado con Node 22.23.5.
- `deploy/render/requirements.txt`: añade Gunicorn 27.0.1, psycopg[binary] 3.3.9, WhiteNoise 6.12.0 y typing_extensions 4.15.0 para Python <3.13, sin cambiar requirements.txt general. Dependencias adicionales descargadas de PyPI en `.test-artifacts/render035-deps`, no en .venv.
- `deploy/render/build.sh`, `start.sh` y `bootstrap_admin.py`: build, collectstatic, migraciones solo al destino PostgreSQL de demo y alta inicial opcional sin contraseña predefinida, sin sobrescribir cuentas existentes. El usuario debe ingresar sus credenciales iniciales directamente en Render y retirar esas variables después.
- Un único worker síncrono conserva el ámbito de caché de credenciales de uso único. No se activan access logs con rutas que podrían incluir tokens. HSTS corto, sin subdominios ni preload; los avisos security.W005/W021 son esperados y se comprueban de forma explícita en la regresión.
- Adjuntos en directorio temporal independiente, sin promesa de conservación. Correo dummy, sin enlaces/credenciales en logs. Las exclusiones están en deploy/render/README.md; todavía no se aceptan como demo completa.
- `.gitattributes`: fija LF para scripts Bash. No se ha ejecutado Bash/Gunicorn en Linux en este equipo.
- `deploy/render/test_render.py`: diez pruebas de configuración, ausencia de lectura .env/SQLite, bootstrap idempotente, WSGI y estáticos/medios.

El panel permite Public Git Repository. Para una demo manual puede evitarse la concesión de permisos OAuth de GitHub. No se conectó repositorio ni se creó servicio/base. Antes de publicar se requiere autorización de commit/push por la regla explícita de AGENTS.md.

## Preparación prevista

| RF | Archivo / componente propuesto | Validación |
|---|---|---|
| 01/02 | Manifiesto Free de Render o configuración documentada del panel; scripts de build/arranque | Revisar planes, rama y consumo antes de crear recursos |
| 03 | Configuración dedicada de demo y dependencias de Gunicorn/PostgreSQL/estáticos | Sin lectura de .env ni fallback SQLite; migraciones solo a PostgreSQL ficticio |
| 04 | Aplicación y permisos existentes, sin reconstruir funcionalidades | Pruebas PostgreSQL, HTTP real, navegador y PDF |
| 05 | Procedimiento privado de exportación/restauración y demo local | Ensayo de restauración ficticia; nunca versionar exportaciones |
| 06 | Laboratorio existente qa/postgres y prueba acotada de concurrencia | Acordar cantidad simultánea y medir sin agotar cuotas |
| 07 | Almacenamiento y correo | Decidir adjuntos privados antes de despliegue; SMTP Free no disponible en puertos habituales |

Leer configuración de producción desde variables del servicio; DEBUG=False, hosts explícitos, CSRF/HTTPS/proxy y cookies comprobados. Compilar Tailwind con Node compatible y servir estáticos con un mecanismo de producción. Los archivos privados no deben incorporarse al servicio de estáticos.

Caché de credenciales temporales: elegir una solución que conserve TTL y uso único entre procesos, o limitar explícitamente el proceso y validar sus límites. No dar por válida la caché local con varios workers. La configuración pública no puede heredar hashers débiles ni seguridad de core.test_settings.

## Persistencia, recuperación y operación

Crear una base PostgreSQL vacía de demo; aplicar migraciones existentes solo a ese destino y cargar datos ficticios. Migrar de SQLite a PostgreSQL requiere ensayar las reglas y la concurrencia; no basta que migrate termine. No cambiar modelos para adaptarlos al hosting salvo necesidad documentada.

Respaldar antes de cada migración de la demo, probar restauración y registrar retención local privada. Cambiar versión del código puede requerir compatibilidad de esquema; no asumir que el botón de rollback restaura datos. La creación de la base inicia el plazo: hacerla cuando el build esté preparado para aprovecharlo.

Antes de la defensa: congelar cambios, comprobar acceso desde otro equipo/red, abrir con antelación para completar el arranque tras suspensión y tener demo local ficticia disponible. No usar peticiones artificiales continuas para eludir límites. No se programa una automatización sin solicitud específica.

## Operación de carga APS en Render — 2026-12-17

Agregar script operativo explícito, sin endpoint ni ejecución automática normal. Dry-run por defecto, --apply explícito y configuración Render exclusiva. Una transacción bloquea propietario/sala y crea 363 productos, precios CLP 100–20000, lotes SIM con 20–240 unidades/vencimiento futuro, entradas auditadas y ubicaciones válidas. Reutilizar registrar_alta y asignar_ubicacion; ordenar sin acentos por nombre/concentración/forma, agrupar tramos contiguos en los 35 compartimentos del estante existente. No modificar geometría ni registros previos. Guardia contra carga parcial/duplicados, reintento completo no escribe. Ensayar en memoria carga/reintento/rollback. Publicar script en rama Render, ejecutar una vez mediante Start Command temporal y devolver bash deploy/render/start.sh. Reversión: transacción ante error; tras éxito, conservar registros e historia y usar ajustes compensatorios/revisión, nunca restauración general que pierda escrituras posteriores. No leer .env, DB local ni secretos. Verificar conteos, stock/precios, ubicaciones y muestra A/Z en UI.

## Reubicación autorizada entre cuatro estantes
Solicitud explícita: distribuir las 363 presentaciones APS alfabéticamente entre E1–E4 (91/91/91/90). Script operativo aditivo solo actualiza ubicaciones mediante servicio/CAS en transacción, conserva candado, geometría, lotes y precios. Vista previa por defecto; ensayo aislado y ejecución única con Start Command temporal, restauración y comprobación UI. Reintento idempotente. Ante fallo revierte transacción; guardar ubicación anterior en resumen privado para recuperación.

## Cargos iniciales autorizados
Solicitud explícita: cargar Alumno/RESTRICTED, Docente/MANAGER y Administrador/ADMIN solo en catálogo Position de Render. No asignar cargos a cuentas, no crear superusuarios ni modificar inventario. Script transaccional e idempotente; aborta ante nombres/códigos incompatibles. Ensayo aislado antes de aplicar mediante Start Command temporal; restaurar arranque normal y verificar formulario sin crear cuentas.

## Integración 70f561b autorizada en main y Render
Solicitud explícita de integrar y publicar ambas ramas. Fast-forward de main a valentina 70f561b; Render conserva sus scripts. Migraciones 0014/0015/0016 aditivas revisadas. Antes de migrate, copia transaccional PostgreSQL de tablas FarmaTEF en esquema privado backup_035_70f561b, verificando conteos, sin exportar credenciales/cuentas. No equivale respaldo completo ni recuperación probada: conserva filas preexistentes para revisión selectiva, sin restaurar sobre escrituras posteriores. Ensayo de migraciones/suite en memoria; arranque temporal copia+start.sh, restaurar comando normal; verificar rutas públicas y estado Live.
