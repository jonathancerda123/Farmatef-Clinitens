# Evidencia y protocolo de pruebas para el Informe 2

## Versión evaluada

24 de noviembre de 2026, rama `jonathan`, commit `302a72aaaaa97bded5c3fd4b6e8651fc1b143e85`. Árbol limpio al iniciar la verificación. Entorno local Windows con Python 3.12.0, Django 5.2.18, SQLite 3.42.0 y Node 24.22.3. El entorno existente `.test-artifacts/clinica-019-env` contiene Django 5.2.18; el intérprete objetivo documentado en 004 no estaba disponible en esta copia. Se usó `core.test_settings`, SQLite en memoria para la suite y una base nueva para el ensayo de recuperación. Datos del laboratorio: 22 cuentas, 20 matrículas, 30 medicamentos, 32 lotes y 30 recetas de una línea. Todas las personas y operaciones fueron ficticias.

### Cómo se usaron los documentos

- **Informe 2 y versión RETRO PROFE.** Ambos contienen los casos PT-01 a PT-10 y la meta de hasta tres segundos para las pantallas principales. La versión RETRO incorpora cambios de diagramas y del relato de los procesos. El DOCX no contiene comentarios de Word. La indicación de usar Ubuntu en VirtualBox proviene del relato del equipo. Para conciliar los diagramas, distingan la práctica estudiantil, que elige un lote para cada línea, de la entrega docente, que aplica FEFO. El módulo de simulación clínica ya tiene recorridos independientes. La generación con un proveedor de IA merece estado propio como propuesta pendiente.
- **Guía Unidad 2 y plantilla ES2.** Vinculan la arquitectura (2.1.2), los KPI/SLA (2.1.3), el plan de pruebas (2.1.4), el plan de implementación (2.1.5) y el cronograma (2.1.6). La guía incorpora la escala formativa EA3 y remite al instrumento sumativo EA4 del AAI. El archivo ES2 adjunto contiene la plantilla y sus secciones, sin criterios ponderados de EA4. Esta matriz se cruza con los criterios de la guía y la estructura ES2.
- **Traznova, Fernando Rosas Mardones, 2025.** Las pp. 99–104 incluyen el plan y el enlace requisito–prueba. Las pp. 101–103 proponen casos de operación, carga, usabilidad y aceptación. Las pp. 107–109 presentan disponibilidad y continuidad. La p. 125 describe la matriz del anexo 2 y la p. 69 muestra cómo usar mediciones para justificar una elección de tecnología. El anexo descrito como Excel no está incluido como matriz completa en el PDF. Para CliniTENS se adapta la estructura requisito → caso → dato → medición → decisión y se usan métricas del prototipo web.

## Datos para incorporar al Informe 2

### Sección V Resultados y trazabilidad de las pruebas

> El 24 de noviembre de 2026 verificamos la versión `302a72a` de FarmaTEF–CliniTENS con datos ficticios. Django descubrió 95 pruebas, con 94 aprobadas, cero fallidas y una omitida porque exige PostgreSQL. Las nueve pruebas JavaScript se aprobaron. El chequeo de Django no reportó incidencias, el cotejo de migraciones no detectó cambios pendientes de generar y `pip check` no encontró conflictos en el entorno evaluado. Las pruebas cubrieron escenarios específicos de autorización, stock, resultados, fichas y módulos de simulación. La tabla siguiente indica el alcance de cada caso del plan.

| ID y vínculo | Comprobación obtenida | Estado que corresponde en ES2 |
| --- | --- | --- |
| PT-01 · RF-005-05 | En el alta de inventario se aceptó el producto válido y un lote de 8 unidades. Un nombre ausente y las cantidades vacía y −1 quedaron sin guardar. El formulario de línea de receta aceptó cinco unidades y rechazó vacío y −1. La suite probó duplicados, normalización y alcance del selector. | Verificado para las entradas ejercitadas. |
| PT-02 · RF-005-05 · BP-01 | La prueba `test_alertas_coinciden_con_resultados_y_permisos` compara alertas, lotes y el ámbito del usuario. Se cubren rutas separadas de filtro y registro. | Verificado en la suite para los escenarios definidos. Validación docente del criterio y revisión del catálogo de demostración por confirmar. |
| PT-03 · RF-005-03 · BP-02 | La suite prueba decisión correcta, lote inválido, falta de stock, motivo obligatorio, retroalimentación por intento y ocultamiento del resultado antes de responder. | Verificado en la suite para esas variantes. |
| PT-04 · RF-005-04 · BP-03 | Dispensación correcta pasa de 8 a 3 unidades al entregar 5. Un caso de dos líneas con faltante deja intacta la primera. El reenvío conserva el saldo. En el ensayo de fallo interno, se interrumpió el registro del movimiento después de observar el saldo de 3 dentro de la transacción. El saldo volvió a 8 y quedaron cero respuestas, dispensaciones y movimientos. | Verificado para éxito, faltante, repetición y reversión simulada. La competencia entre operaciones pertenece a PT-05. |
| PT-05 · RF-005-04 | Existe una prueba transaccional con dos recetas y un lote de 7, solicitado por 5 en cada operación. SQLite omite este caso. | Pendiente de ejecución en PostgreSQL. |
| PT-06 · RF-005-08 | Rutas directas de cuentas, catálogo, rúbrica, PDF/etiquetas y archivos protegidos. En HTTP real fueron denegados 5/5 accesos no autorizados del ensayo web, por redirección al ingreso (302), prohibición (403) u ocultación de existencia del objeto (404), según el caso. | Verificado para la matriz ejecutada. |
| PT-07 · BP-06 | Envío completo, borrador incompleto, control de versión y bloqueo posterior, publicación completa de rúbrica y visibilidad de resultados. | Verificado en la suite por etapas. Falta un recorrido único en navegador desde el borrador hasta el resultado publicado. |
| PT-08 · RF-005-08 | Sanitización de HTML en servidor, notificaciones que muestran texto literal, sesiones, expiración de contraseña inicial, archivos falsificados y permisos. Un POST autenticado sin token CSRF devolvió 403 y el lote correspondiente quedó intacto. | Verificado para estos controles. Axes queda fuera de esta cobertura por la configuración de prueba. |
| PT-09 · KPI de respuesta | 90/90 navegaciones bajo 3 s en cada entorno. En Windows y Ubuntu, los niveles de 1, 5 y 10 sesiones terminaron sin errores y bajo 3 s. A 20 sesiones, Windows registró un HTTP 500 y 48 respuestas válidas sobre 3 s. Ubuntu registró un HTTP 400 y 10 respuestas válidas sobre 3 s. | Ejecutado en Windows y Ubuntu. Veinte sesiones incumplió el criterio de cero fallos y máximo de 3 s en ambos entornos para este perfil de carga. Causa de los errores pendiente. |
| PT-10 · aceptación | Requiere una sesión observada con docente de Farmacia y estudiantes. El equipo puede dirigir la prueba y registrar sus observaciones. | Pendiente del piloto con usuarios. |
| SIM-01 · BP-08 | La suite cubre DAU, RAE, Laboratorio y CAD, con reglas de publicación, matrícula y propiedad. | Verificado en escenarios automatizados. Validación pedagógica pendiente. |
| DOC-01 · RF-005-03 | La suite comprueba MIME, firma PDF, acceso privado, etiqueta del lote usado, cantidad despachada y conservación de dosis/indicaciones ficticias. En Chrome se logró la dispensación de 5 unidades, saldo 3, un movimiento de 5, vista previa de la etiqueta y PDF renderizado con producto, lote, cantidad y marca educativa. Se revisó el resultado a 390 px sin desbordamiento horizontal. | Verificado para el recorrido y formatos revisados. Calibración de impresora pendiente. |
| IA-01 · RF-005-06 · BP-04/BP-05 | El material del informe describe generación y aprobación de material generado con IA como un recorrido propuesto. | Pendiente de implementación e integración. La publicación de casos clínicos por curso tiene evidencia propia en SIM-01. |

Para el **KPI de exactitud de inventario**, dividan los casos con saldo y alerta correctos por todos los casos ejecutados del inventario. Para **consistencia de dispensación**, usen casos con estado, saldo y auditoría esperados sobre todos los casos de dispensación. Para **acceso**, usen solicitudes no autorizadas correctamente denegadas sobre todas las solicitudes no autorizadas del ensayo. En la tabla coloquen el numerador, denominador, versión y evidencia. La proporción 94/95 resume resultados de la suite Django, con una omisión explícita. Para defectos, registren como indicadores distintos la tasa de corrección verificada y la proporción de defectos documentados. Si hay cero defectos de severidad alta, informen `0 identificados` y dejen la tasa de cierre sin valor calculado.

### Sección IV Resultados de rendimiento local

El cliente y Django se ejecutaron en el mismo Windows 11, Intel Core i5-11400H de 6 núcleos y 12 hilos, aproximadamente 15,6 GiB de RAM, con tráfico por loopback. Django usó su servidor de desarrollo con SQLite en archivo ficticio, estáticos locales y `core.test_settings`. Chrome 158.0.8127.38, escritorio 1440×900, caché desactivada y solicitudes externas bloqueadas. Los percentiles corresponden al rango más próximo. El tiempo de navegación llega hasta el final del evento `load` de la pantalla. Las peticiones HTTP de carga contabilizan recepción de la respuesta y lectura del cuerpo, sin navegador.

| Pantalla autenticada | n | p50 (ms) | p95 (ms) | Máximo (ms) | Sobre 3.000 ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Inventario docente | 30 | 366,3 | 621,7 | 633,9 | 0 |
| Lista de práctica | 30 | 321,8 | 468,1 | 472,9 | 0 |
| Detalle de receta | 30 | 267,2 | 308,8 | 335,4 | 0 |

| Sesiones HTTP | Solicitudes | Fallos | p50 (ms) | p95 (ms) | Máximo (ms) | Válidas sobre 3.000 ms | Solicitudes/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 | 0 | 107,99 | 142,39 | 160,87 | 0 | 4,53 |
| 5 | 150 | 0 | 367,63 | 720,87 | 1.530,25 | 0 | 9,39 |
| 10 | 300 | 0 | 842,89 | 1.651,15 | 2.210,69 | 0 | 9,57 |
| 20 | 600 | 1 | 1.061,83 | 3.334,78 | 6.985,61 | 48 | 12,58 |

En tres repeticiones por nivel, los percentiles y máximos agrupan respuestas válidas de las dos rutas. El rendimiento en solicitudes/s usa todas las solicitudes y la duración total de los tres ensayos, incluidas sus pausas. La petición fallida se demoró 7.208,46 ms y devolvió 500 al cargar el detalle de una receta. En el perfil ensayado hubo 1.079 respuestas válidas de 1.080 solicitudes. Diez sesiones fue el mayor nivel probado con cero fallos y todas las respuestas válidas bajo 3 s. La prueba usó dos rutas de lectura, una base pequeña y un perfil breve. La capacidad institucional, el tráfico mixto, las escrituras simultáneas y el rendimiento en Ubuntu quedan por medir.

**Hallazgo REND-01.** A 20 sesiones, en la tercera repetición, una lectura de detalle devolvió un error interno. En las tres repeticiones se observaron 48 respuestas válidas sobre 3 s. El reensayo de diagnóstico, con 600 solicitudes adicionales a 20 sesiones, registró 594 respuestas válidas, 34 válidas sobre 3 s y seis fallos: un HTTP 400 y cinco errores de cliente sin código HTTP registrado. El HTTP 500 inicial quedó sin causa establecida. Conserven ambas corridas en el anexo y prueben el mismo perfil en Ubuntu antes de dimensionar el entorno de demostración.

### Sección VI Continuidad y disponibilidad

> Ensayamos el respaldo de una base SQLite con 30 medicamentos, 32 lotes y 30 recetas. En una copia se simuló que un lote bajaba de 8 a 0 unidades. Se restauró el respaldo en un archivo nuevo y el saldo regresó a 8. El chequeo de integridad devolvió `ok`, el contenido lógico recuperado coincidió con el original y la vista de inventario devolvió HTTP 200. La copia SQLite tomó 26,05 ms y la restauración del archivo tomó 23,91 ms. Los tiempos corresponden a la operación sobre el archivo ficticio. La recuperación integral del servicio, incluidos adjuntos, configuración y tiempo de reinicio, se medirá como ensayo separado.

Para §6.1, durante una sesión de demostración de 30 minutos consulten cada 5 segundos una pantalla autenticada y validen HTTP 200 y texto del contenido esperado. Anoten respuestas correctas y totales, hora, interrupciones y recuperación. Si provocan una parada, registren por separado cuándo dejan de recibir respuestas válidas y cuándo se recupera el recorrido. Para §6.3, conserven el commit, versiones y manifiestos y abran una ficha por defecto con pasos, impacto, prioridad, responsable, verificación y resultado del reensayo. Para §VII, agreguen fechas, responsables y dependencias de las pruebas pendientes, especialmente piloto, concurrencia y recuperación.

## Ejecución en Ubuntu con VirtualBox

**Objetivo del laboratorio.** Acreditar instalación reproducible, ejecución web y rendimiento de la versión evaluada en Ubuntu. La configuración propuesta inicialmente se materializó en una VM dedicada con Ubuntu 26.04.1 LTS, como consta en los resultados.

1. Creen una VM dedicada con Ubuntu 24.04 LTS, inicialmente 2 vCPU, 4 GiB RAM y 25 GiB de disco dinámico si el anfitrión permite esa asignación. Registren los recursos efectivos, además de CPU/RAM del anfitrión, versión de VirtualBox, sistema invitado y conexión a red. [Ubuntu 24.04 LTS](https://documentation.ubuntu.com/release-notes/24.04/)
2. Configuren adaptador NAT. En el reenvío de puertos, agreguen TCP con IP anfitrión `127.0.0.1`, puerto anfitrión `8067`, puerto invitado `8000` e IP invitada en blanco para el NAT simple por defecto. [Oracle VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/networkingdetails.html)
3. Transfieran una copia limpia del commit `302a72a`, por ejemplo mediante `git archive --format=zip --output=clinitens-302a72a.zip 302a72a` en el anfitrión. Copien también `preparar_datos.py` dentro de `.test-artifacts/informe2-20261124/` en la copia de Ubuntu. La prueba se ejecuta con la base creada por ese script. Desde la raíz extraída:

```bash
sudo apt update
sudo apt install -y python3-venv
python3 -m venv .venv-qa
source .venv-qa/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python manage.py check --settings=core.test_settings
python manage.py makemigrations --check --dry-run --settings=core.test_settings
python manage.py test --settings=core.test_settings --verbosity 2
mkdir -p .test-artifacts/informe2-20261124
export CLINITENS_TEST_DATABASE="$PWD/.test-artifacts/informe2-sintetica-ubuntu.sqlite3"
python .test-artifacts/informe2-20261124/preparar_datos.py
python manage.py runserver 0.0.0.0:8000 --settings=core.test_settings --noreload --insecure
```

4. En Windows abran `http://127.0.0.1:8067/accounts/login/`, accedan con las cuentas que crea el script y comprueben que las pantallas y sus estilos cargan. Guarden una captura con la URL del anfitrión y otra con el servidor de Ubuntu mostrando la petición. `runserver` y la configuración de pruebas son para este laboratorio de puerto local. [Django 5.2, runserver](https://docs.djangoproject.com/en/5.2/ref/django-admin/#runserver)

### Rendimiento y capacidad

| Ensayo | Procedimiento | Resultado que se puede afirmar |
| --- | --- | --- |
| PT-09A · Tiempo de pantalla | Midan inventario docente, lista de práctica y detalle de receta. Hagan 3 cargas de calentamiento y 30 mediciones por pantalla, con caché del navegador desactivada. Esperen el evento `load` y registren `performance.getEntriesByType('navigation')[0].duration`. Confirmen HTTP 200 y un elemento esperado de la pantalla. | Cumplimiento de la meta del informe si el máximo de las cargas válidas es ≤ 3.000 ms y el total de fallos es cero. Informen n, p50, p95, máximo y número de muestras sobre el umbral. |
| PT-09B · Carga HTTP | Corren un usuario por sesión desde el anfitrión. Comparen 1, 5, 10 y 20 sesiones, con tres repeticiones por nivel. El script alterna lista de práctica y detalle, 10 solicitudes por usuario y 100 ms de pausa. Registra estado, contenido, fallos, latencias y solicitudes/s. | El mayor nivel que satisfaga el criterio acordado **dentro de los ensayados**. Para una prueba de resistencia posterior, mantengan cada nivel representativo durante tres minutos y registren CPU, RAM y errores. La pausa forma parte del perfil de carga. |
| PT-05 · Escrituras concurrentes | Ejecuten el [laboratorio Compose actualizado](../../qa/postgres/README.md), que incluye Django, PostgreSQL 17 y el caso automatizado `FarmaTEFApp.tests.DispensacionConcurrenteTests`. | Exactamente una entrega confirmada y otra rechazada por stock, saldo 2, un movimiento de 5, sin duplicados. Es una prueba de consistencia. |
| SQL-01 · Capacidad de PostgreSQL | Opcional, si quieren justificar el motor. Ejecuten `pgbench` con 10 clientes y 50 transacciones por cliente según el laboratorio del repo. | 500 transacciones SQL esperadas, junto con TPS, latencia y fallos. Cada métrica corresponde al guion SQL sintético de pgbench. |

Para repetir PT-09 desde Windows usen `medir.cjs` con Node, Playwright y Chrome. Configuren `CLINITENS_QA_URL=http://127.0.0.1:8067`. Si tienen Playwright instalado en una ubicación separada, asignen a `CLINITENS_PLAYWRIGHT` la ruta de su paquete. Ejecuten el script una vez por base recién sembrada: realiza una dispensación real del prototipo sobre la receta 1 y guarda evidencia. Lleven al anexo el JSON de la ejecución y una tabla por nivel con sesiones, número de solicitudes, fallos, p50, p95, máximo y solicitudes/s. Registren también las versiones reales de navegador, Python, Django y base. [W3C Navigation Timing](https://www.w3.org/TR/navigation-timing-2/) · [Métricas HTTP de k6 como alternativa](https://grafana.com/docs/k6/latest/using-k6/metrics/reference/) · [PostgreSQL 17 pgbench](https://www.postgresql.org/docs/17/pgbench.html)

Si necesitan instalar Playwright, desde una carpeta que contenga solo una copia nueva del ejecutor pueden usar:

```powershell
npm init -y
npm install --save-dev playwright
$env:CLINITENS_QA_URL = 'http://127.0.0.1:8067'
node .\medir.cjs
```

El script de preparación crea `qa-informe-docente` para inventario, `qa-informe-01` a `qa-informe-20` para práctica y `qa-informe-externo` para permisos. Usen la contraseña ficticia definida en `core/test_helpers.py`. Si van a recorrer manualmente la misma receta que usa el ejecutor, háganlo en una base de laboratorio separada.

### Resultados en Ubuntu y comparación con Windows

El 24 de noviembre de 2026 se repitió PT-09 desde Chrome y Playwright en el anfitrión Windows, contra Django ejecutándose dentro de Ubuntu Desktop 26.04.1 LTS. VirtualBox 7.2.16 registró 2 CPU virtuales al 100 %, 4 GiB de RAM y red NAT con reenvío de `127.0.0.1:8067` a `8000` en el invitado. El prototipo utilizó el commit `302a72a`, Python **3.12.16**, Django **5.2.18**, SQLite en archivo ficticio y `core.test_settings`. Se sembraron 22 cuentas, 20 matrículas, 30 productos, 32 lotes y 30 recetas. El chequeo de Django del invitado no reportó incidencias. La suite completa de Django se registró previamente en Windows y queda por repetir en Ubuntu.

| Pantalla autenticada | n Ubuntu | p50 Ubuntu (ms) | p95 Ubuntu (ms) | Máximo Ubuntu (ms) |
| --- | ---: | ---: | ---: | ---: |
| Inventario docente | 30 | 109,5 | 133,1 | 143,1 |
| Lista de práctica | 30 | 106,2 | 133,9 | 153,9 |
| Detalle de receta | 30 | 109,8 | 149,3 | 224,6 |

Las 90 navegaciones de Ubuntu cumplieron la referencia de 3.000 ms. El ensayo web también registró la dispensación simulada de 5 unidades, saldo visible de 3, comprobante, etiqueta y cinco accesos no autorizados denegados. El envío autenticado sin token CSRF obtuvo 403.

| Sesiones HTTP | Solicitudes por entorno | p95 Windows (ms) | p95 Ubuntu (ms) | Máximo válido Ubuntu (ms) | Fallos Windows / Ubuntu | Válidas sobre 3 s Windows / Ubuntu |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 | 142,39 | 66,93 | 97,34 | 0 / 0 | 0 / 0 |
| 5 | 150 | 720,87 | 225,08 | 285,61 | 0 / 0 | 0 / 0 |
| 10 | 300 | 1.651,15 | 560,01 | 1.077,60 | 0 / 0 | 0 / 0 |
| 20 | 600 | 3.334,78 | 1.963,50 | 5.351,77 | 1 / 1 | 48 / 10 |

En Ubuntu se completaron 1.079 respuestas válidas de 1.080. El fallo correspondió a HTTP 400 en la lista de práctica, a 20 sesiones, con una duración de 5.446,84 ms. La causa quedó por establecer. **Diez sesiones fueron el mayor nivel ensayado con cero fallos y todas las respuestas bajo 3 segundos en ambos entornos.** La comparación usa dos rutas de consulta y tres repeticiones breves por nivel. Cambiaron el sistema operativo, la ejecución en VM, el trayecto de red y la revisión de Python. La diferencia observada corresponde a los entornos completos.

**Pie de figura para el informe.** Latencia HTTP p95 por número de sesiones autenticadas en Windows local y Ubuntu sobre VirtualBox. Se ejecutaron tres repeticiones por nivel sobre las rutas de lista y detalle de receta. Se grafican respuestas válidas. Los errores figuran en la tabla. Fuente: elaboración propia con registros de PT-09 del 24 de noviembre de 2026.

- [Acceso desde Windows con registro Django en Ubuntu](../../.test-artifacts/informe2-ubuntu-20261124/acceso-desde-windows.png).
- [Comparación gráfica de latencia HTTP](../../.test-artifacts/informe2-ubuntu-20261124/comparacion-http.png), [tabla completa](../../.test-artifacts/informe2-ubuntu-20261124/comparacion-http.csv), [configuración comprobada de la VM](../../.test-artifacts/informe2-ubuntu-20261124/vm.txt) y [muestras de Ubuntu](../../.test-artifacts/informe2-ubuntu-20261124/rendimiento.json).

### Sesión de aceptación y usabilidad

Inviten a un docente y, si están disponibles, dos estudiantes. Acuerden previamente criterios y operen con casos ficticios. Pidan al docente preparar el stock y asignar una receta. Cada estudiante debe identificar la receta, elegir el lote y completar la dispensación o justificar el rechazo. Para CliniTENS, un estudiante guarda y envía una ficha y el docente publica la evaluación. Registren por tarea éxito sin ayuda, éxito con ayuda o tarea no completada, duración, error observado y comentario. En el acta incluyan fecha, rol, versión, casos, defectos pendientes y decisión docente. Complementen con revisión a ancho móvil y de impresión si la usarán en la demo.

### Presentación de los anexos

En §4 informen metas y resultados medidos para cada KPI o nivel de servicio. En §5 referencien la matriz de casos y el detalle de los fallos u omisiones. En §6 describan la recuperación comprobada y las responsabilidades de operación. En §7 registren las fechas de los reensayos. En §X numeren las evidencias en el orden en que aparecen. Como mínimo, adjunten la salida automatizada, la ficha de laboratorio, la tabla de resultados, el respaldo/restauración y el acta si se completa. La guía puede servir además para justificar los controles revisados de autorización, autenticación e integridad con OWASP. [OWASP Top 10:2025](https://top10.owasp.org/2025/) · [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)

## Registros locales

- [Salida Django](../../.test-artifacts/informe2-20261124/django-suite.txt) y [salida JavaScript](../../.test-artifacts/informe2-20261124/javascript.txt).
- [Chequeo Django](../../.test-artifacts/informe2-20261124/django-check.txt), [cotejo de migraciones](../../.test-artifacts/informe2-20261124/migraciones-check.txt), [consistencia de dependencias](../../.test-artifacts/informe2-20261124/pip-check.txt), [casos de alta y reversión](../../.test-artifacts/informe2-20261124/casos-adicionales.json) y [datos sintéticos](../../.test-artifacts/informe2-20261124/datos.json).
- [Mediciones y códigos de acceso](../../.test-artifacts/informe2-20261124/rendimiento.json), [verificación de saldos](../../.test-artifacts/informe2-20261124/saldo-web.json), [comprobante simulado](../../.test-artifacts/informe2-20261124/comprobante.pdf), [captura móvil](../../.test-artifacts/informe2-20261124/dispensacion-movil.png) y [vista previa de etiqueta](../../.test-artifacts/informe2-20261124/etiqueta.png).
- [Reensayo de diagnóstico con 20 sesiones](../../.test-artifacts/informe2-20261124/diagnostico-20.json).
- [Procedimiento de preparación](../../.test-artifacts/informe2-20261124/preparar_datos.py), [ejecutor de medición web](../../.test-artifacts/informe2-20261124/medir.cjs) y [comparación de la base recuperada](../../.test-artifacts/informe2-20261124/restauracion.json).
