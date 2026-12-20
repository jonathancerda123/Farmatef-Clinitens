# Cómo repetir las dos pruebas en Ubuntu

Esta guía usa la VM de VirtualBox y datos ficticios. Una persona puede ejecutar los pasos y la otra guardar capturas y anotar el resultado.

## 1. Preparar la terminal

Abre **Terminal dentro de Ubuntu** y comprueba Docker:

```bash
sudo docker version
sudo docker compose version
```

Entra a una copia de CliniTENS que contenga `manage.py` y `qa/postgres/`. Si la carpeta compartida del laboratorio está conectada y quieres usar el ZIP que ya está preparado, crea una copia nueva así:

```bash
carpeta=$(mktemp -d "$HOME/clinitens-practica.XXXXXX")
sudo cp /mnt/qa052/clinitens-qa052.zip "$carpeta/"
python3 -m zipfile -e "$carpeta/clinitens-qa052.zip" "$carpeta"
cd "$carpeta"
pwd
```

Si el ZIP compartido no está disponible, copia el archivo a Ubuntu y extráelo allí, o usa una copia del repositorio con el laboratorio. Mantén la misma terminal para los pasos siguientes.

Define esta función una vez. Deja visibles en la terminal dónde está el archivo Compose y qué proyecto usarán. [Nombre de proyecto en Docker Compose](https://docs.docker.com/compose/how-tos/project-name/)

```bash
qa() {
  sudo env COMPOSE_PROJECT_NAME="$proyecto" \
    CLINITENS_QA_DB_PORT="$puerto_bd" CLINITENS_QA_WEB_PORT="$puerto_web" \
    docker compose --env-file qa/postgres/compose.env -f qa/postgres/compose.yaml "$@"
}
```

Para preparar una base nueva, corre estas líneas **con las variables del ensayo que quieras hacer**, indicadas en las secciones 2 y 3. Detente si algún paso devuelve un error.

```bash
mkdir -p .test-artifacts/postgres-052
qa build web
qa up -d --wait postgres
qa run --rm --no-deps web python manage.py migrate --noinput
qa up -d --wait web
qa exec -T web python -m qa.postgres.lab seed
qa exec -T web python -m qa.postgres.lab verify --expected 0
qa ps
```

La verificación inicial debe mostrar **45 matrículas, cero dispensaciones y un saldo de 90**. Guarden una captura de `pwd` y `qa ps` donde se vean la ruta y los dos contenedores.

## 2. Prueba de carga con Locust

Locust representa estudiantes ficticios que inician sesión, abren una receta, registran una dispensación y consultan el resultado.

1. **Partan con 5 sesiones.** Copien estas líneas y luego ejecuten el bloque de preparación de la sección 1.

   ```bash
   sesiones=5
   corrida="carga-$(date +%Y%m%d-%H%M%S)-u$sesiones"
   proyecto="clinitens-$corrida"
   puerto_bd=$((55500 + sesiones))
   puerto_web=$((8100 + sesiones))
   ```

2. **Ejecuten Locust y cotejen la base.** Registren los códigos de salida. Locust puede devolver un código distinto de cero si hubo fallos y aun así dejar CSV como evidencia.

   ```bash
   qa run --rm --no-deps load -u "$sesiones" -r 5 -t 3m \
     --csv "/evidence/$corrida"
   echo "Salida de Locust: $?"
   qa exec -T web python -m qa.postgres.lab verify --expected "$sesiones"
   echo "Salida del cotejo de PostgreSQL: $?"
   ls -lh .test-artifacts/postgres-052/"$corrida"_*.csv
   ```

3. **Repitan con 30 y 45 si el entorno responde.** Primero guarden el resultado de la corrida que terminó. Pueden ejecutar `qa down` para detener **ese proyecto ficticio** y liberar sus recursos. Esa base temporal se descarta y los CSV permanecen en la copia de trabajo. Vuelvan al paso 1, cambien `sesiones` a `30` o `45` y ejecuten nuevamente el bloque de preparación antes de Locust. Así cada nivel parte de saldo 90 y recetas sin responder.

4. **Anoten el resultado.** En el CSV de historial, busquen el mayor valor de `User Count`. En el CSV de estadísticas, anoten solicitudes, fallos, p95 y solicitudes por segundo. El p95 indica el tiempo dentro del cual terminó aproximadamente el 95 % de las solicitudes. Comparen también las dispensaciones guardadas. Con 45 dispensaciones de dos unidades, el saldo esperado es cero. Si alcanzaron menos de 45 sesiones o faltan operaciones, registren el valor observado. Guarden una captura del resumen de Locust y otra del cotejo de PostgreSQL. [Opciones y archivos CSV de Locust](https://docs.locust.io/en/stable/configuration.html)

## 3. Prueba de sincronización al reconectar

1. **Preparen una base distinta.** En la misma terminal definan estas variables y ejecuten el bloque de preparación de la sección 1.

   ```bash
   proyecto="clinitens-offline-$(date +%Y%m%d-%H%M%S)"
   puerto_bd=55439
   puerto_web=8100
   ```

2. **Abran la aplicación desde el navegador dentro de Ubuntu**, en [http://127.0.0.1:8100/accounts/login/](http://127.0.0.1:8100/accounts/login/). Usen la cuenta ficticia `qa052-alumno-01` y la clave de laboratorio `Clave-ficticia-789`. Entren a FarmaTEF, abran la receta `QA052-01`, seleccionen el lote y elijan dispensar. Dejen el formulario listo.

3. **Corten la red solo en el navegador.** Abran las herramientas de desarrollo con **F12**, entren a **Red / Network**, activen **Conservar registros** y elijan **Sin conexión / Offline** en el menú de limitación. Con esa opción activa pulsen **Confirmar dispensación** una sola vez. Capturen el intento fallido. [Panel de red de Firefox](https://source.firefox.dev/docs/devtools-user/network_monitor/throttling/index.html) · [Panel de red de Chrome](https://developer.chrome.com/docs/devtools/network/reference/#offline)

4. **Reconecten y observen sin pulsar Guardar.** Vuelvan a **Sin limitación / No throttling**, mantengan abierta la pestaña y esperen 10 segundos. Miren si aparece otro envío. Si quedaron en una pantalla de error, vuelvan a abrir la misma receta con una navegación normal, sin aceptar un aviso de reenvío del navegador. Capturen el estado. Con la terminal, verifiquen si la operación quedó guardada:

   ```bash
   qa exec -T web python -m qa.postgres.lab verify --expected 1
   ```

5. **Comprueben el resultado final.** Si antes de tocar el formulario ya hay una dispensación y saldo 88, se observó guardado automático en este ensayo. Si el cotejo muestra cero dispensaciones, anoten el resultado y, como control, vuelvan a seleccionar el lote y reenvíen una sola vez. Repitan el comando. Debería quedar una dispensación y saldo 88. El resultado anterior del laboratorio requirió reenvío manual. Guarden capturas del corte, la reconexión sin reenvío y el cotejo final.
