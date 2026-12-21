# Laboratorio Docker y PostgreSQL para el Informe 2

Ejecuta desde la raíz del repositorio en PowerShell. Django y PostgreSQL 17 corren en contenedores Linux, aislados de los archivos y configuración habituales. Gunicorn sirve Django con un worker y ocho hilos. PostgreSQL se publica en 127.0.0.1:55432 y Django en [localhost:8052](http://127.0.0.1:8052/accounts/login/). La base vive en memoria dentro del contenedor y los adjuntos en un volumen de QA.

## 1. Arrancar y demostrar la concurrencia

En Windows, habilita WSL 2 según la guía e instala o abre Docker Desktop con contenedores Linux. También puedes usar Docker Engine con Compose v2 en un equipo Linux. Comprueba que `docker version` muestre Client **y** Server. Guarda esta salida junto con las versiones efectivas del ensayo. [Instalación en Windows](https://docs.docker.com/desktop/setup/install/windows-install/) · [WSL 2](https://docs.docker.com/desktop/features/wsl/)

Desde PowerShell puedes ejecutar toda la preparación y PT-05 con un solo comando.

~~~powershell
.\qa\postgres\iniciar.ps1
~~~

Dentro de Ubuntu, comprueba primero `docker version`, `docker compose version` y `docker buildx version`. Si faltan en una VM Ubuntu 26.04 que usa los repositorios de Ubuntu, ejecuta `sudo apt update` y `sudo apt install docker.io docker-compose-v2 docker-buildx`. Después, desde la raíz de la copia de laboratorio, ejecuta `bash qa/postgres/iniciar.sh`. El script usa `sudo` si la cuenta necesita permisos para acceder al motor. Abre el navegador dentro de la VM. [Paquetes de Ubuntu](https://packages.ubuntu.com/search?keywords=docker&suite=resolute) · [Docker Engine en Ubuntu](https://docs.docker.com/engine/install/ubuntu/)

Si ejecutaste el script, conserva las dos variables iniciales `$c` y `$e` del bloque siguiente para las demás pruebas. El resto del bloque muestra cómo realizar cada paso por separado.

~~~powershell
docker version
docker compose version
$c = @('compose', '--env-file', 'qa/postgres/compose.env', '-f', 'qa/postgres/compose.yaml')
$e = '.test-artifacts/postgres-052'
New-Item -ItemType Directory -Force $e | Out-Null
docker @c config --quiet
docker @c build web
docker @c up -d --wait postgres
docker @c exec -T postgres psql -X -v ON_ERROR_STOP=1 -U clinitens_qa -d clinitens_qa -c "SELECT version(); CREATE EXTENSION IF NOT EXISTS pg_stat_statements;"
docker @c run --rm --no-deps web python manage.py migrate --noinput
docker @c run --rm --no-deps web python manage.py test FarmaTEFApp.tests.DispensacionConcurrenteTests --noinput --verbosity 2 2>&1 | Tee-Object "$e/PT-05.txt"
docker @c up -d --wait web
docker @c exec -T web python -m qa.postgres.lab seed
docker @c exec -T web python -m qa.postgres.lab verify --expected 0
docker @c exec -T web python -m qa.postgres.lab smoke --expected 0
~~~

Detente ante un error de Compose, migración, prueba o cotejo. En PowerShell revisa `$LASTEXITCODE` inmediatamente después de cada comando Docker. La prueba PT-05 debe mostrar **una prueba ejecutada, OK y cero omitidas**. Dos recetas compiten por 7 unidades y piden 5 cada una. El resultado exigido es una entrega, un rechazo, saldo 2 y un movimiento de 5. Django crea y descarta la base separada `test_clinitens_qa`.

Adjunta la salida PT-05, las versiones y `docker @c ps`. Registra `git rev-parse HEAD` y `git status --short`. Si hay cambios locales, conserva una copia de la revisión que se ensayó. Guarda también `docker image inspect postgres:17 clinitens-qa-web:local --format '{{.Id}} {{json .RepoDigests}}'`.

Para entrar por navegador usa `qa052-alumno-01` o `qa052-docente`, contraseña ficticia `Clave-ficticia-789`. El primero está inscrito en el curso de 45 alumnos. El guion asigna una receta a cada sesión y el listado del curso muestra todas. Usa otra ejecución si haces una dispensación manual antes de medir. En Ubuntu con Bash puedes ejecutar los mismos comandos Docker con el prefijo `docker compose --env-file qa/postgres/compose.env -f qa/postgres/compose.yaml`.

## 2. Cargar el curso y observar PostgreSQL

Comienza con 5 sesiones, luego repite con 30 y 45. Antes de **cada** nivel levanta una base nueva con la sección 1. Conserva las evidencias de cada ejecución con nombres distintos. Para reiniciar, `docker @c down` descarta la base temporal del proyecto y conserva el volumen de medios. La semilla debe ejecutarse una sola vez por base y volverá a generar el manifiesto del curso.

~~~powershell
$n = 5
$run = "$(Get-Date -Format yyyyMMdd-HHmmss)-u$n"
docker @c run --rm --no-deps load -u $n -r 15 -t 2m --csv "/evidence/$run" 2>&1 | Tee-Object "$e/$run-locust.txt"
$locustExit = $LASTEXITCODE
docker @c exec -T web python -m qa.postgres.lab verify --expected $n | Tee-Object "$e/$run-stock.json"
$stockExit = $LASTEXITCODE
docker @c logs --no-color --since 5m web postgres | Set-Content "$e/$run-servicios.txt"
"locust=$locustExit stock=$stockExit" | Set-Content "$e/$run-salidas.txt"
~~~

Cada sesión inicia con una cuenta distinta, lista y abre su receta, envía una dispensación con CSRF y consulta la evaluación automática persistida. Después de enviar, la sesión sigue consultando hasta el fin de la prueba. Guarda conteo, errores, p50/p95/p99 y solicitudes/s de cada operación. El máximo de sesiones configurado se documenta junto con el máximo observado en el historial. Las escrituras se concentran en el arranque y deben aportar una muestra por alumno. Registra ese tamaño antes de interpretar p99. La tasa agregada incluye lecturas, autenticación y escrituras. [Configuración de Locust](https://docs.locust.io/en/stable/configuration.html)

Mientras corre Locust, usa otra consola. Conserva la misma raíz del repositorio y repite la asignación de `$c`. Toma muestras antes, durante y después de la carga. `Ctrl+C` detiene la visualización de recursos. Usa un nombre de archivo por corrida.

~~~powershell
docker stats --format '{{.Name}} CPU={{.CPUPerc}} RAM={{.MemUsage}}' |
    ForEach-Object { "$(Get-Date -Format o) $_" } |
    Tee-Object ".test-artifacts/postgres-052/recursos-$(Get-Date -Format yyyyMMdd-HHmmss).txt"
~~~

Desde otra consola registra muestras SQL y guárdalas con un prefijo por ejecución.

~~~powershell
docker @c exec -T postgres psql -X -U clinitens_qa -d clinitens_qa -c "SELECT now(), state, count(*) FROM pg_stat_activity WHERE datname = current_database() GROUP BY state;"
docker @c exec -T postgres psql -X -U clinitens_qa -d clinitens_qa -c "SELECT calls, round(total_exec_time::numeric,2) AS total_ms, round(mean_exec_time::numeric,2) AS media_ms, left(query,160) AS consulta FROM pg_stat_statements WHERE dbid = (SELECT oid FROM pg_database WHERE datname = current_database()) ORDER BY total_exec_time DESC LIMIT 10;"
~~~

Si quieres atribuir las estadísticas a la carga, captura una línea base o ejecuta `SELECT pg_stat_statements_reset();` en la base ficticia inmediatamente antes. Relaciona cambios de conexiones activas y tiempos SQL con las marcas de tiempo del CSV y de los logs. [pg_stat_statements](https://www.postgresql.org/docs/17/pgstatstatements.html)

## 3. Interrupción y recuperación de sesión

Usa una ejecución recién sembrada, con la prueba de carga detenida. En el navegador inicia sesión como alumno 01, abre QA052-01, selecciona el lote y deja el formulario listo.

1. **Django–PostgreSQL.** Obtén el ID con `$db = docker @c ps -q postgres`. Ejecuta `docker network disconnect clinitens-qa_default $db`, anota la hora y realiza una consulta autenticada desde el navegador. Registra el HTTP observado y su mensaje. Espera 30 a 60 segundos. Reconecta con `docker network connect --alias postgres clinitens-qa_default $db`. Anota la hora y mide hasta que la misma sesión abra la receta y compruebe su estado. Si interrumpes una escritura, consulta primero su resultado tras reconectar.
2. **Navegador sin conexión.** En DevTools, pestaña Network, selecciona Offline y envía el formulario. Registra si falla el envío y si se conserva la selección. Vuelve a Online y consulta el estado antes de reenviar. Guarda si se sincronizó automáticamente, requirió reenvío o se perdió el dato. Si se requiere reenvío, ejecuta uno y comprueba que solo existe una respuesta y un descuento.
3. **Evidencia.** Captura desconexión, mensaje, primer acceso exitoso y registro final. Si el alumno 01 guardó una dispensación, ejecuta `docker @c exec -T web python -m qa.postgres.lab verify --expected 1`; si quedó sin guardar, usa `--expected 0`. El tiempo de recuperación de sesión incluye la espera hasta la primera operación autenticada exitosa y se informa por separado del RTO de restauración.

## 4. Restaurar base, medios y aplicación

Haz una copia con las escrituras detenidas. Usa el número exacto de dispensaciones verificadas en el origen. Si quieres observar pérdida controlada, usa una corrida de cinco alumnos, toma el respaldo, confirma una nueva dispensación como alumno 06 y verifica que el origen tiene seis antes de iniciar la restauración. Cambia `$respaldadas` según corresponda. Mantén privado el respaldo sintético y deja la base origen disponible para comparar.

~~~powershell
$respaldadas = 5
Get-Date -Format o
docker @c exec -T web python -m qa.postgres.lab verify --expected $respaldadas
docker @c exec -T postgres pg_dump -U clinitens_qa -d clinitens_qa -Fc -f /tmp/clinitens.dump
docker @c cp postgres:/tmp/clinitens.dump "$e/clinitens.dump"
docker @c exec -T web tar -czf /evidence/medios.tgz -C /qa/media .
Get-FileHash "$e/clinitens.dump", "$e/medios.tgz", "$e/curso.json" | Tee-Object "$e/backup-sha256.txt"
Get-Date -Format o
~~~

Comprueba los códigos de salida antes de seguir. `docker compose cp` mantiene el archivo binario intacto en PowerShell. El destino `clinitens-qa-restore` debe ser un proyecto nuevo, con sus propios contenedores y volumen. Usa otro nombre si ya existe. El destino comparte los archivos de evidencia y carga el mismo código empaquetado en la imagen que se verificó en el origen.

~~~powershell
$r = @('compose', '--env-file', 'qa/postgres/compose.env', '-f', 'qa/postgres/compose.yaml', '-p', 'clinitens-qa-restore')
$env:CLINITENS_QA_DB_PORT = '55433'
$env:CLINITENS_QA_WEB_PORT = '8053'
$t = [Diagnostics.Stopwatch]::StartNew()
docker @r up -d --wait postgres
docker @r cp "$e/clinitens.dump" postgres:/tmp/clinitens.dump
docker @r exec -T postgres pg_restore -U clinitens_qa -d clinitens_qa --exit-on-error --single-transaction --no-owner --no-privileges /tmp/clinitens.dump
docker @r run --rm --no-deps web tar -xzf /evidence/medios.tgz -C /qa/media
docker @r up -d --wait web
docker @r exec -T web python -m qa.postgres.lab verify --expected $respaldadas
docker @r exec -T web python -m qa.postgres.lab smoke --expected $respaldadas
$t.Stop()
$t.Elapsed
~~~

Solo registra el RTO medido como restauración exitosa si todos los pasos pasan. Anota hora del incidente, hora del respaldo, última escritura confirmada en el origen y última recuperada; compara también la cantidad de registros. Si confirmaste una escritura extra después de la copia, reporta esa diferencia. Usa el puerto 8053 en una ventana de incógnito para comprobar también en navegador. Para continuar en el origen, elimina las dos variables temporales con `Remove-Item Env:CLINITENS_QA_DB_PORT, Env:CLINITENS_QA_WEB_PORT`. La recuperación ensayada recrea el entorno en un destino limpio y conserva el origen como evidencia. [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html) · [pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html)

## 5. Revisión pasiva con ZAP

Ejecuta el baseline pasivo en la red del laboratorio. El comando fija la entrada a la pantalla de acceso de la app local. El alcance público de esta revisión se complementa con las pruebas de autorización de Django y el cotejo HTTP autenticado del laboratorio.

~~~powershell
$evidenceDir = (Resolve-Path $e).Path
docker run --rm --network clinitens-qa_default --mount "type=bind,source=$evidenceDir,target=/zap/wrk" ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://web:8000/accounts/login/ -m 1 -r zap-baseline.html -J zap-baseline.json 2>&1 | Tee-Object "$e/zap-baseline.txt"
$LASTEXITCODE
~~~

Guarda la versión/ID de imagen, código de salida, rutas revisadas y cantidad de alertas por riesgo. Revisa cada alerta antes de presentarla como defecto. El laboratorio usa HTTP local y configuración de pruebas. [ZAP Baseline](https://www.zaproxy.org/docs/docker/baseline-scan/)

## Opcional. 500 transacciones SQL del laboratorio anterior

Ejecuta con el proyecto aislado y fuera de la carga web. `pgbench` inicializa sus tablas sintéticas en `clinitens_qa`. Conserva TPS, latencia media y transacciones completadas. [pgbench](https://www.postgresql.org/docs/17/pgbench.html)

~~~powershell
docker @c exec -T postgres pgbench -U clinitens_qa -i -s 1 clinitens_qa
docker @c exec -T postgres pgbench -U clinitens_qa -c 10 -j 2 -t 50 -r clinitens_qa
~~~

Al terminar, `docker @c down` y `docker @r down` detienen cada proyecto. Conserva la carpeta de evidencia y el adjunto de prueba. Usa la [matriz para el informe](../../docs/borradores/LABORATORIO_DOCKER_POSTGRES_INFORME2.md) para vincular cada resultado con un criterio docente.
