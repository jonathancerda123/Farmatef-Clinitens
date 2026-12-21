# Validación — 035

## Recorrido autenticado de ubicación y cámara — 2026-12-17

La usuaria inició sesión directamente y pidió comprobar ambas funciones. En Render, inventario inicialmente vacío y sala existente de 10 × 9 m con Estante deslizante 1. En vista 3D, arrastre real desde (160,280) a (280,245): giro 45° → 105°, inclinación 34° → 22°; capturas antes/después muestran cambio de orientación del suelo y estante. Controles por teclado también comprobados: giro 45° → 46° e inclinación 34° → 35°.

Se creó exclusivamente el registro ficticio PRUEBA Render ubicación 17-12, precio/mínimo cero, observación de prueba, sin lotes ni stock (medicamento 1). Se confirmó Ubicación pendiente. Se desbloqueó la sala existente para asignarle Estante deslizante 1/F2-1 (Fondo · columna 2 · fila 1) y se volvió a bloquear; no se movieron muebles. Un intento usando la etiqueta en vez del código del datalist fue rechazado por validación; con F2-1 se guardó correctamente. Nueva navegación al inventario confirmó persistencia del enlace.

El enlace abrió una pestaña nueva en /farmatef/sala/configurar/?docente=1&medicamento=1, vista 3D activa, estante y compartimento seleccionados, mensaje de ubicación y medicamento de prueba en el contenido. Captura revisada: compartimento del fondo visible y resaltado en verde; sin stock conserva referencia de ubicación. Pestaña del resultado conservada. Registro ficticio permanece identificado en la demo; no se borró ni se crearon lotes/recetas. Alcance: cuenta admin y ese estante; no prueba carga, otros roles ni todos los muebles. Sin cambios de código, despliegue o plan.

## Integración de valentina — 2026-12-17

La usuaria solicitó incluir en Render los nuevos cambios de valentina. git fetch origin valentina confirmó 2766cfc, con fa56db6: localizador del inventario y giro/inclinación del plano 3D, incluido arrastre con mouse (052). Se integró origin/valentina mediante merge --no-commit --no-ff en codex/pruebas-render, sin conflictos. Catorce archivos de la funcionalidad, 145 líneas agregadas/16 retiradas. Sin cambios de modelos, migraciones o dependencias. Configuración Render, activación de talleres y scripts conservados.

Antes de integrar se registró en 9c7bf72 la cancelación explícita del cambio de URL y el plan de actualización. Solo se restauraron cuatro artefactos generados por nuestras pruebas en este worktree; los cambios locales del manual en la carpeta principal permanecieron intactos. No crear otro servicio ni suspender el actual.

Entorno venv-demo Python 3.11.1/Django 5.2.18, core.test_settings: check sin incidencias, makemigrations --check --dry-run sin cambios; 158 pruebas Django, 157 correctas y una omitida por PostgreSQL, 9,114 s. Regresiones deploy/render con PYTHONPATH=render035-deps: once correctas en 41,293 s. Node 22.23.5: 17 pruebas de mensajes, modal, modelos/sala isométrica y build correctas; build Tailwind 4.3.3 correcto. Bases de las pruebas en memoria/medios temporales. No se leyeron .env, db.sqlite3 ni medios habituales. Integración publicada como e976863 en origin/codex/pruebas-render. Manual Deploy del servicio existente inició dep-dchujfhksfps73ahv1pg el 17/12 a las 10:55:10 GMT-3; Render confirmó fuente e976863 y Deploy succeeded | Live en 1m 37s. Runtime observado Python 3.12.16; log No migrations to apply. Sin cambios de plan ni variables.

Después de Live, navegador comprobó /accounts/login/ y su enlace al formulario de talleres con Código del taller, Alias y Entrar al taller. Sin enviar formularios ni alterar cuentas o registros. HTTPS público de static/js/sala-farmacia.js, static/js/sala-isometrica.js, static/css/sala-farmacia.css y static/css/inventario-farmacia.css: cuatro respuestas 200, SHA-256 idéntico al código integrado tras normalizar CRLF/LF. El primer intento de red falló por DNS del aislamiento; se repitió con permiso y terminó correcto. La sesión pública de comprobación no estaba autenticada: no se afirma recorrido funcional del inventario ni arrastre de una sala en Render; quedan para aceptación con cuenta docente.

Main se encontró en 2766cfc antes de empezar; esta actualización no lo modifica. Se preserva la URL con -demo, servicio srv-dcheof9ksfps739ufeng y presupuesto cero. Las pruebas SQLite no acreditan carga ni concurrencia PostgreSQL, y no sustituyen el recorrido docente de aceptación.

## Corrección de activación de talleres — 2026-12-16

La usuaria pidió explícitamente hacer los cambios para habilitar en Render lo realizado por Jonathan. Se añadió env.bool("CLINITENS_TALLER_INVITADOS", default=False) solo a core/render_demo_settings.py. La regresión nueva importa esa configuración real y comprueba GET del login y la entrada al taller con opción ausente, false y 1, prohibiendo conexión de base. Desactivado: botón ausente y entrada 404; habilitado: botón visible y formulario 200.

venv-demo/Python 3.11.1/Django 5.2.18, PYTHONPATH=render035-deps: unittest discover de deploy/render ejecutó once pruebas correctas en 20,043 s. TallerClinicoTests y DAUPresentationTests con core.test_settings: ocho pruebas correctas en 0,501 s, SQLite en memoria. git diff --check correcto con reconocimiento de CRLF. Sin cambios de dependencias, migraciones ni código de negocio; no se regeneró CSS para este ajuste. Publicación y validación pública de la nueva opción aún pendientes al registrar estas pruebas locales.

Corrección publicada como 24b76df exclusivamente en codex/pruebas-render. En el servicio Free se agregó CLINITENS_TALLER_INVITADOS=1 y se guardó sin despliegue; después Manual Deploy → Deploy latest commit inició dep-dchf9jon74is73efukjg a las 17:30:07 GMT-3. Fuente 24b76df confirmada en el panel. Se hizo un build nuevo porque reiniciar el artefacto antiguo no habría incorporado la lectura de la opción. Render mostró Deploy succeeded | Live con duración 1m 22s.

Después de Live se recargó una pestaña de comprobación en /accounts/login/: apareció el enlace «Ingresar con código de taller». Al pulsarlo abrió /clinitens/simulaciones/taller/ingreso/ con título «Ingresar con código de taller | CliniTENS», campos Código del taller y Alias para la práctica y botón Entrar al taller. Captura visual de escritorio revisada y pestaña de formulario conservada. No se enviaron códigos/alias ni se crearon casos, talleres o participantes; no se modificó la sesión de la usuaria en su pestaña original. Main comprobado en 8d7f547; continúa el plan Free, correo desactivado, adjuntos efímeros y variables iniciales admin retiradas.

## Diagnóstico de taller oculto y DAU parcial — 2026-12-16

Por consulta de la usuaria, se comparó el origen del código servido (a7389be) con las ramas del equipo. `git ls-remote origin refs/heads/jonathan refs/heads/valentina refs/heads/codex/pruebas-render` confirmó f8ac2ef, 817a5f0 y abd23ab, respectivamente. El primer intento sin red falló por DNS y se repitió con autorización. `git merge-base origin/jonathan a7389be` devolvió f8ac2ef, igual al head de Jonathan; diff de CliniTensSimulacionApp, login, context processor y middleware sin diferencias. Por tanto el despliegue sí incluye esa integración clínica de Jonathan.

El botón de login depende de `taller_invitados_habilitado`, derivado de `getattr(settings, "CLINITENS_TALLER_INVITADOS", False)`. La configuración pública no define esa opción: en local se había habilitado expresamente en el proceso de revisión (validación 051). Esa activación no se trasladó a Render. No basta agregar una variable de entorno sin leerla/asignarla en settings. No se cambió el acceso público ni la configuración del servicio durante este diagnóstico.

El guardado y cierre DAU flexibles de RF-049-02 sí están en el código servido: signos opcionales, borrador parcial y finalización con algún dato de cierre, procedimiento o signos ya guardados; registro completamente vacío rechazado. Con venv-demo/Python 3.11.1 y core.test_settings se ejecutó `manage.py test CliniTensSimulacionApp.tests.DAUPresentationTests --settings=core.test_settings`: tres correctas, 0,195 s, SQLite en memoria. Cubren cierre con solo observaciones y con temperatura guardada, entre otros casos. No se reprodujo un fallo DAU en el servicio público ni se alteraron datos allí.

## Publicación y recursos Free — 2026-12-16

### Administrador y retirada de variables iniciales

La usuaria eligió username `admin` y su correo e ingresó su contraseña directamente en Render; no se solicitó ni copió esa contraseña. Despliegue de Environment updated `dep-dcheto2jnfac73d45rdg`, 17:04:48 GMT-3, exitoso en 32,9 s. En los logs se observaron `No migrations to apply`, confirmación de creación del administrador, Gunicorn 27.0.1 con worker sync y healthcheck de login 200. La usuaria confirmó el ingreso; navegador mostró Inicio autenticado y cargo Superusuario. No se reproduce su correo en la evidencia.

Después la usuaria autorizó retirar las variables iniciales y comprobar el acceso. Se marcaron exclusivamente DJANGO_SUPERUSER_PASSWORD, DJANGO_SUPERUSER_EMAIL y DJANGO_SUPERUSER_USERNAME para eliminar. La captura del formulario mostró las tres filas tachadas; DATABASE_URL, SECRET_KEY y las otras variables de funcionamiento quedaron intactas. Se guardó con Save and deploy, creando `dep-dchf0ruc6qcc738ffmmg` a las 17:11:27 GMT-3. Render mostró Deploy succeeded | Live, duración 42,6 s. Se volvió a consultar la tabla guardada y quedaron solo CLINITENS_RENDER_DEMO, DATABASE_URL, DJANGO_SETTINGS_MODULE, NODE_VERSION y SECRET_KEY; no se leyeron sus valores.

Tras el despliegue se recargó la página pública: conservó la sesión y mostró admin/Superusuario. Para verificar la contraseña además de la sesión, se abrió la confirmación de logout, se confirmó Cerrar sesión y apareció el login. Se rellenó el username admin; el formulario tenía la contraseña rellenada y se envió sin leer ni copiar su valor. El navegador volvió a Inicio autenticado con admin/Superusuario. Se confirma un ingreso nuevo después de retirar las variables, no solo la conservación de una cookie. La cuenta permanece en PostgreSQL con su contraseña. No se cambiaron main, planes ni datos de la instalación local.

Esta prueba verifica persistencia de cuenta y sesión y autenticación después del reinicio. No demuestra por sí sola persistencia del inventario/fichas, capacidad de curso, todos los permisos, restauración o conservación de adjuntos. Esos límites de la demo Free permanecen.

La usuaria autorizó expresamente commit/push y continuación del despliegue gratuito, con main intacta. Commit de preparación a7389be, publicado en origin/codex/pruebas-render. Incluye 16 archivos de preparación/documentación; los artefactos regenerados por pruebas no se incluyeron. main sigue en 8d7f547.

Panel autenticado comprobado después del inicio de sesión de la usuaria. Se creó PostgreSQL 17 Free `clinitens-demo-db` en Oregon, ID `dpg-dchen2lg1s2s73deb0k0-a`, 1 GB, autoscaling desactivado; total mostrado $0/mes. Estado Available, PostgreSQL 17.12, vencimiento mostrado 15/01/2027. Al cambiar región el panel restableció inicialmente un plan de pago: se volvió a seleccionar Free y se verificó $0 antes de crear. No se agregó medio de pago.

Web Service Free `clinitens-farmatef-demo`, ID `srv-dcheof9ksfps739ufeng`, misma región y rama codex/pruebas-render. Se comprobaron Free seleccionado, rama correcta, DATABASE_URL PostgreSQL y SECRET_KEY de longitud suficiente mediante booleanos sin mostrar sus valores. Conexión interna transferida solo entre controles Render, sin guardarla en archivos ni Git. Auto-Deploy Off; healthcheck /accounts/login/.

Primer despliegue `dep-dcheofhksfps739ufisg` iniciado para a7389be a las 16:53:34 GMT-3; estado inicial Building. Luego Render mostró Deploy succeeded/Live, duración 1m 48s. La secuencia configurada de build y arranque terminó y la aplicación respondió; los logs de este panel permanecieron sin entradas visibles, por lo que no se transcriben ni se inventan versiones Linux exactas ni pasos individuales de migración. No se transfirió la base ni los medios locales.

URL pública: https://clinitens-farmatef-demo.onrender.com/accounts/login/ . Navegador integrado mostró «Iniciar sesión | CliniTENS», formulario y estilos; captura visual revisada. Petición directa anónima a /farmatef/inventario/ redirigió a /accounts/login/?next=/farmatef/inventario/ . /media/archivo-inexistente.pdf también redirigió al login con next correspondiente. Esto comprueba protección anónima de esas dos rutas; no es una matriz autenticada ni prueba de descargas con archivos reales.

Administrador todavía no activado. Próximo paso: ingresar personalmente una contraseña nueva en las variables iniciales de Render, desplegar esa configuración y comprobar login; retirar después las tres variables iniciales. Persistencia tras segundo arranque, pruebas por perfiles, dispensación, PDF/Excel, capacidad y restauración siguen pendientes. No se declara aceptación funcional completa ni producción.

## Reanudación — 2026-12-16

- Preparación preservada en el worktree de codex/pruebas-render, antes en 5085059; actualización fast-forward autorizada por el comando hasta valentina 817a5f0. main permanece en 8d7f547 y carpeta principal en valentina con cambios del manual preservados. Sin commit/push.
- Resguardadas las tres adiciones documentales propias de noviembre antes de retirar esas adiciones del worktree para permitir el avance. Respaldo en .test-artifacts/render035-docs-noviembre de la carpeta principal. No se descartó trabajo de la usuaria.
- Entorno: `.test-artifacts/venv-demo/Scripts/python.exe`, Python 3.11.1/Django 5.2.18; dependencias adicionales en `.test-artifacts/render035-deps` mediante PYTHONPATH. No se instaló en este turno ni se modificó el entorno.
- `python -m unittest discover -s deploy/render -p test_*.py -v`: diez correctas en 32,159 s. Incluye ausencia de apertura .env/SQLite en configuración Render, bootstrap idempotente, WSGI, collectstatic y CSS 200/medio anónimo protegido.
- `manage.py check --settings=core.test_settings`: sin incidencias. `makemigrations --check --dry-run`: sin cambios.
- Suite de seis apps con core.test_settings: 157 pruebas, 156 correctas y una omitida por PostgreSQL, 12,437 s. Solo SQLite en memoria.
- Node 22.23.5 `--test` en mensajes, paciente-modal, sala-modelo, sala-isometrica y build: 17 correctas. `theme/static_src/build.cjs`: Tailwind 4.3.3 correcto. El build volvió a escribir artefactos de CSS/vendor en esta copia aislada; no forman parte de la preparación a publicar.
- Documentación oficial Render Free/Django consultada otra vez: PostgreSQL Free conserva límite de 30 días; no se inicia el plazo hasta crear el recurso. Si se crea el 16/12 vencería aproximadamente el 15/01/2027, por confirmar en el panel.
- Inventario de navegador integrado sin pestañas abiertas: no se comprobó sesión Render vigente en esta reanudación. La sesión comprobada el 24/11 es evidencia histórica.
- No se leyó .env, contenido de db.sqlite3/media ni credenciales. Sin recursos externos creados. Linux/Gunicorn real, PostgreSQL, capacidad, HTTP público y exportación/restauración siguen pendientes. Los resultados históricos siguientes no sustituyen estas limitaciones.

Fecha: 2026-11-24. HEAD inspeccionado: 5085059; árbol con cambios locales previos. Fase: preparación y comprobación inicial. Sin despliegue.

## Evidencia ejecutada

| Comando / revisión | Resultado | Límite |
|---|---|---|
| git status --short; git branch -vv | valentina actual, main local, modificaciones y archivos sin seguimiento preservados | Sin fetch; no confirma contenido remoto actual |
| Test-Path .test-artifacts/dependencias-004/target/Scripts/python.exe | False | Target indicado en AGENTS no está disponible |
| .venv/Scripts/python.exe --version; -m django --version | Python 3.11.1 / Django 5.2.18 | Se usa el intérprete disponible, coincidente con la evidencia reciente de 034; no verifica runtime Linux |
| .venv/Scripts/python.exe manage.py check --settings=core.test_settings | Código 0; sin incidencias | Configuración ficticia; no comprueba producción |
| .venv/Scripts/python.exe manage.py makemigrations --check --dry-run --settings=core.test_settings | Código 0; No changes detected | No se aplican migraciones a base habitual |
| .venv/Scripts/python.exe manage.py test homeApp UsuarioApp CliniTensDocenteApp CliniTensFichaApp FarmaTEFApp CliniTensSimulacionApp --settings=core.test_settings | Código 0; 119 pruebas, 118 correctas y una omitida; 4,795 s | SQLite en memoria; una requiere PostgreSQL; no es prueba de carga |
| Get-Command docker -ErrorAction SilentlyContinue | Sin comando disponible en PATH | No se ejecuta qa/postgres/compose.yaml |
| Documentación oficial https://render.com/docs/free | Consultada: vencimiento 30 días, 1 GB, suspensión, cuotas, sin respaldos ni discos persistentes Free | Condiciones se deben reconfirmar en el panel al crear recursos |

## Aceptación por requisito

RF-035-01/02: planificación documentada; recursos, rama temporal y despliegue todavía no creados. RF-035-03/04/05/06/07: pendientes de validación en el destino; las pruebas locales solo establecen una línea de partida.

En la revisión inicial no se modificó configuración. La preparación posterior de configuración y dependencias se detalla abajo. No se inspeccionaron .env, filas de db.sqlite3, credenciales ni contenido de media/. Sin gasto, commit/push ni publicación.

## Preparación posterior tras inicio de sesión

Panel Render autenticado verificado con navegador integrado; visible formulario New Web Service con Git Provider / Public Git Repository. No se conectó proveedor, concedieron permisos ni crearon recursos. La cuenta atrás PostgreSQL no ha empezado.

`git worktree add -b codex/pruebas-render .test-artifacts/render035-worktree main` creó una copia aislada de 5085059 después de la aprobación del comando. El primer intento de escritura en .git fue denegado por sandbox; se repitió con autorización. La carpeta principal conserva valentina y los trabajos locales. Esta copia no incluye las áreas docentes ni la sala de farmacia locales sin publicar.

| Comando / entorno | Resultado real | Límite |
|---|---|---|
| Consultas pip index a PyPI | WhiteNoise 6.12.0, Gunicorn 27.0.1 y psycopg 3.3.9 disponibles | Intento inicial sin red falló por DNS; repetido con autorización |
| pip install --target .test-artifacts/render035-deps --no-deps de los cuatro paquetes y typing_extensions 4.15.0 | Instalación aislada correcta | No se altera .venv ni se valida instalación completa en Linux |
| Python .venv, PYTHONPATH=render035-deps; unittest discover -s deploy/render -p test_*.py -v | Diez pruebas correctas en 12,918 s | Primera pasada detectó dependencia typing_extensions ausente; se agregó y repitió. Fixture de bootstrap solo SQLite en memoria |
| Suite Django de seis apps en worktree con core.test_settings | 95 pruebas, 94 correctas y una omitida; 3,176 s | Cubre main 5085059; no las modificaciones locales de la carpeta principal ni PostgreSQL |
| npm ci --prefix theme/static_src --no-audit --no-fund | 38 paquetes instalados en worktree | Node del equipo 20.15.0 produjo aviso de engines; no se usó para declarar válido el build |
| npm exec --yes --package=node@22 -- node --version | v22.23.5 | Runtime temporal, sin cambiar Node instalado |
| Node 22.23.5, theme/static_src/build.cjs | Tailwind 4.3.3, código 0 | Build Windows; los cuatro artefactos regenerados por esta prueba se restauraron solo en worktree con autorización |
| Node 22.23.5 --test static/js/mensajes.test.cjs theme/static_src/build.test.cjs | Cuatro pruebas correctas | Sin UI nueva en este cambio |
| Prueba WSGI con collectstatic y Client HTTPS | CSS 200; medio privado anónimo 302 a login; conexión DB prohibida por el test | No es HTTP público ni prueba de medios con todos los perfiles |
| Checks de despliegue | Solo avisos deliberados security.W005/W021 por HSTS sin subdominios/preload | No es auditoría de producción |

No se ejecutaron Gunicorn/Bash en Linux, conexión PostgreSQL, navegador de aplicación pública, carga, exportación/restauración ni entrega real de correo. El build no aplica migraciones; el arranque propuesto sí las aplica únicamente al destino PostgreSQL de demo.

## Próximo paso

Preparación local lista para revisión y autorización de commit/push de codex/pruebas-render. Después, comprobar build Linux y PostgreSQL en recursos Free; las exclusiones de correo y adjuntos temporales deben quedar visibles en la revisión. No se declara aceptación ni preparación para producción.

## Preparación APS Render — 2026-12-17

PDF de siete páginas extraído con pypdf del runtime incluido; 363 presentaciones JSON cotejadas en sus cinco campos contra su página: cero campos ausentes normalizando Unicode/espacios/case. Página 1 renderizada con Poppler y revisada visualmente. SHA-256 PDF 6f30150792f992b05bbdac332754c2c172e99f8327fb6f02f4a2f635ebe75247. Documento tratado como datos. Estado observado previo en navegador: admin, inventario con un registro de prueba sin stock, estante deslizante de siete filas/35 compartimentos. Aplicación aún pendiente.

Ensayo del script cargar_arsenal_demo con core.test_settings y venv-demo: manage.py test deploy.render.test_arsenal, cuatro pruebas correctas en 4,614 s; base en memoria. Carga de 363 productos/lotes/entradas/ubicaciones y conservación del registro previo/geometría/candado; secuencia alfabética por tramos en 35 compartimentos; reintento no duplica. Fallo simulado en décima alta revierte productos, lotes, ubicaciones y versión. Inventario distinto aborta. Sin lectura ni escritura de base local.

### Aplicación y revisión pública APS completadas

Publicado 35264a2 en codex/pruebas-render. Start Command temporal explícito python deploy/render/cargar_arsenal_demo.py --apply && bash deploy/render/start.sh, sin cambios de variables/planes. Manual Deploy dep-dchur39ksfps73aiqjv0 Live en 1m 59s. Log ARSENAL_DEMO de 11:12:59 GMT-3 confirma aplicado: 363 presentaciones, lotes y ubicaciones, 35 compartimentos, 44184 unidades; primero Acetazolamida y último Zopiclona. No se borró el registro de prueba ni se modificó geometría/candado. No hubo migraciones nuevas ni lectura de DB local.

Start Command restaurado y guardado como bash deploy/render/start.sh. Tras solicitar Restart service (sin nueva entrada de despliegue visible), se ejecutó Manual Deploy para confirmar artefacto/configuración normal: dep-dchusmeq1p3s73dsm2m0, Live en 1m 22s; logs Running bash deploy/render/start.sh y No migrations to apply. No quedó invocación de carga en el arranque normal.

Navegador autenticado: 364 filas (363 APS + prueba previa), 363 lotes únicos SIM-APS-R261217, todas las filas APS con precio positivo, marca Simulado y enlace 3D; suma de disponibles 44184. Tras segundo Live, recarga conserva 364/363/44184. Primera muestra: Acetazolamida 250 mg, 100 CLP, 20 unidades, lote 001, vencimiento 15/06/2027, A-1. Última: Zopiclona 7,5 mg, 19500 CLP, 207 unidades, lote 363, vencimiento 28/11/2027, F3-7. Enlace de ubicación abre nueva pestaña 3D, selecciona F3-7 y muestra stock 207; captura del frontal revisada con compartimento resaltado. Inventario sin filtros y localizador conservados. No prueba de carga concurrente ni aceptación clínica.

Planilla de revisión generada en output/farmatef/arsenal-render-2026-12-17.csv en carpeta principal: 363 filas, fuente/página y campos oficiales separados de valores simulados, mismo plan determinista que la carga. Precios 100–20000 CLP; stock 20–240 por presentación. Distribución alfabética contigua A filas 1–7, B filas 1–7 y F1/F2/F3 filas 1–7, 10–11 presentaciones por compartimento. Es organización educativa, sin reglas de conservación clínica añadidas. Base PostgreSQL previa no exportada: operación aditiva/atómica, preserva historia; recuperación requiere revisión y ajustes compensatorios sin borrado general. Próximo paso: revisión humana de catálogo y distribución.

## Cargos iniciales Render completados
Solicitud explícita: solo Position, sin reasignar perfiles ni modificar cuentas/inventario. Script cargar_cargos.py transaccional con rechazo de conflictos; ensayo en memoria correcto: tres altas, reintento cero, conflicto rechazado. Publicado c040a18 y desplegado dep-dci42u6k1f9s73bis940 Live en 1m 27s. Formulario público autenticado tras recarga muestra Alumno, Docente, Administrador. Seleccionar Docente muestra Área docente con Farmacia/Enfermería/Ambos; no se envió formulario ni se creó cuenta. Correspondencias RESTRICTED/MANAGER/ADMIN del código actual; no cambia is_superuser ni asignaciones. Start Command temporal retirado y guardado bash deploy/render/start.sh. Sin cambios en main/esquema/planes. No se ejecutó matriz completa de permisos con nuevas cuentas.

## Actualización de main y Render a 70f561b
Solicitud explícita cumplida: origin/main avanzó por fast-forward a 70f561b, igual a origin/valentina. Integración Render sin conflictos (1e0b4e1) más preparación 673c667, publicada. Raíz conserva rama valentina y modificaciones locales del manual. Suite core.test_settings: 164 pruebas, 163 aprobadas/una omitida, 11,092 s; cotejo de migraciones sin diferencias; 17 pruebas JS y build Tailwind 4.3.3 correctos. No datos ni settings locales habituales.

Render dep-dci6n99ksfps73fppckg Live en 1m 36s. Antes de migrate: log RESPALDO_035 copia interna verificada de once tablas FarmaTEF en esquema backup_035_70f561b. No es respaldo independiente completo; conservar para recuperación selectiva y no restaurar sobre escrituras posteriores sin revisión. Logs confirman 0014/0015/0016 OK. Start Command temporal retirado y guardado bash deploy/render/start.sh. El login público funciona y la ruta protegida del inventario redirige al login; sesión de navegador cerrada, no se realizó recorrido autenticado de edición/PDF/prácticas en Render. No se crearon cuentas ni se editó inventario para validar. Servicio/URL/plan Free conservados. Próximo paso: ingreso del equipo y aceptación de los tres flujos nuevos.

## Actualización 2026-12-18 a 9f05958
Solicitud explícita de main y Render. Fetch confirmó que main/origin-main y valentina/origin-valentina ya apuntaban a 9f05958 antes de integrar; sin nueva mutación necesaria en main. Merge Render 3fe4db6 sin conflictos conserva configuración y datos; mejoras laboratorio/PDF y códigos breves 056/057, sin migraciones. Validación aislada: 167 Django, 166 correctas/una omitida, 30,443 s; cotejo sin cambios; sintaxis JS laboratorio correcta, 17 pruebas JS y build Tailwind correctos. Sin base habitual ni modificaciones del manual local. Publicación/despliegue pendientes al registrar.

Actualización 18/12 completada: 333b980 publicado en origin/codex/pruebas-render; Manual Deploy dep-dciavpkipgvc738eo2p0 confirmó fuente 333b980 y Deploy succeeded | Live en 1m 58s. Log No migrations to apply. Login público verificado y acceso a taller visible, sin iniciar sesión ni editar datos. Main ya estaba en 9f05958 y conserva ese commit. No se acredita recorrido autenticado de laboratorio/PDF en Render en esta comprobación.

## Actualización desde valentina 1a0531c
Solicitud explícita de incluir cambios en Render, sin integrar main en este alcance. Fetch e integración sin conflictos, conservando preparación Render y cambios/documentos sin commit en la raíz. Spec 060: eliminaciones protegidas, retiro/restauración auditados. Sin migraciones nuevas. Suite aislada core.test_settings: 171 pruebas, 170 correctas/una omitida, 6,242 s; cotejo sin cambios; 17 JS y build Tailwind correctos. No ejecutar eliminaciones sobre datos de Render para comprobar publicación. Despliegue pendiente al registrar pruebas.

1a0531c integrado y publicado en Render mediante f32b367. Despliegue dep-dcjun9om7kps73bhcvtg confirmó fuente f32b367 y Deploy succeeded | Live en 1m 21s. Login público y acceso a taller visibles tras despliegue. No hubo recorrido autenticado de eliminaciones ni se enviaron formularios destructivos. Sin migraciones nuevas/configuración/gastos ni modificaciones deliberadas de datos. Main fuera de este alcance.

## Integración de main 49912e2 — 2026-12-20

Solicitud explícita de Jonathan para trasladar el avance de main a codex/pruebas-render. Se integraron los cambios de laboratorio Docker/PostgreSQL, DOMPurify 3.5.1, navegación clínica/CAD, marca Aula Salud, búsqueda por código de barras y documentación asociada. La rama de destino partía de fb55bdb y conservó sus 22 commits exclusivos, configuración de demo, scripts de arranque y activos. Los conflictos de atributos Git, estado y trazabilidad se resolvieron manteniendo las aportaciones de ambas ramas.

Verificación aislada en Windows, Python 3.12/Django 5.2.18. Con core.test_settings, las seis aplicaciones y deploy.render.test_arsenal ejecutaron 180 pruebas (179 aprobadas, una omitida por PostgreSQL); deploy.render.test_render ejecutó 11 pruebas correctas con psycopg y WhiteNoise de los requisitos Render en una carpeta separada. Check y cotejo de migraciones correctos, 17 pruebas JS aprobadas y build Tailwind 4.3.3 correcto con paquetes fijados. El SHA-256 de DOMPurify coincide con la validación 053. El merge incorpora cambios sin nuevas migraciones y conserva los scripts y la configuración de Render; la publicación Git es el alcance de esta solicitud. El siguiente paso es un despliegue manual autorizado y la comprobación de la aplicación publicada.
