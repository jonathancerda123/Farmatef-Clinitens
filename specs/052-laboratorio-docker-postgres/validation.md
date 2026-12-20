# Validación 052

2026-12-11. Rama jonathan, HEAD 21ed296 y cambios locales previos. Datos sintéticos en Python 3.12 y Django 5.2.18 desde .test-artifacts/clinica-019-env. El target indicado en AGENTS no está instalado en esta copia. Se ensayaron las migraciones en SQLite aislado.

| Control | Resultado actual | Pendiente |
| --- | --- | --- |
| QA-052-01 · Infraestructura | YAML leído con PyYAML. Verificados servicios, puertos locales y URL interna de carga. AST válido para configuración y guiones. PowerShell analizado y probado con una CLI simulada para detectar éxito y omisión de PT-05. | Configuración con Docker Compose, build real, arranque y migraciones en PostgreSQL. |
| QA-052-02 · Recorrido | Fixture con 45 matrículas y recetas, saldo 90. Cinco flujos secuenciales mediante Cliente Django con CSRF, evaluación registrada, cinco dispensaciones y cinco movimientos. Saldo final 80 y adjunto íntegro. | CSV y cotejo después de las corridas Docker con 5, 30 y 45 sesiones. |
| QA-052-03 · Competencia | manage.py check sin incidencias. manage.py test FarmaTEFApp --settings=core.test_settings: 55 encontradas, 54 aprobadas y PT-05 omitida por requerir PostgreSQL. | Ejecutar PT-05 en PostgreSQL y guardar salida. |
| QA-052-04 · Red | Protocolo preparado. | Medir interrupción, reanudación y resultado de modo sin conexión en navegador. |
| QA-052-05 · Recuperación | Comprobación auxiliar WSGI/HTTP sobre un SQLite nuevo: anónimo 302, estudiante propio 200, estudiante en adjunto ajeno 404, docente titular descarga 200 con SHA-256 coincidente. | Restauración real de base PostgreSQL, medios e imagen en un destino nuevo. Medir RTO y RPO. |
| QA-052-06 · Métricas y seguridad | Guiones operativos y matriz preparados. | Ejecutar captura Docker/SQL, revisión pasiva ZAP y registrar resultados. |

## Límites y punto de reanudación

Docker está ausente en PATH y en las rutas habituales de Windows. WSL reportó que no está instalado. La VM de pruebas FarmaTEF estaba apagada, se inició en modo headless y llegó a la pantalla de inicio de sesión de Ubuntu. Requiere acceso interactivo. La instalación auxiliar de paquetes QA en un directorio de prueba quedó bloqueada porque pip no encontró las distribuciones solicitadas en su índice accesible. Los pines de Locust y psycopg existen en PyPI.

Se preparó el arranque Bash y un ZIP del código del laboratorio para esa VM. La carpeta compartida temporal `qa052` se añadió en modo de solo lectura. La conexión a Docker desde Ubuntu aún requiere iniciar sesión y comprobar el motor.

La [guía](../../qa/postgres/README.md) describe la ejecución. Al inicio de la verificación en Windows quedaban pendientes PT-05 y las mediciones. La aprobación académica queda pendiente.

## Continuación en Ubuntu, 2026-12-11

Se recuperó el acceso interactivo a la VM PruebasFarmatefClinitens. Se instalaron Docker Engine 29.1.3, Compose 2.40.3 y Buildx 0.30.1 en Ubuntu 26.04. Se usaron 2 CPU virtuales y 3,32 GiB de RAM visibles para Docker. Python 3.12.16, PostgreSQL 17.12 y Django 5.2.18.

El primer build detectó que el contexto omitía `utils.customer_img`. Se incluyó el directorio en la lista de archivos permitidos. El segundo build superó `pip check`, recopiló 253 estáticos, migró una base sintética vacía y levantó los servicios. PT-05 ejecutó una prueba en 0,597 s, correcta y sin omisiones. Se verificaron una entrega de cinco unidades, saldo dos y un rechazo por stock. El arranque generó 45 estudiantes, saldo inicial 90 y un adjunto privado cuyo SHA-256 coincidió en la descarga autorizada. El acceso anónimo devolvió 302 y el adjunto ajeno devolvió 404 al estudiante.

Las salidas del primer intento, arranque correcto y PT-05 se conservan en `.test-artifacts/postgres-052/resultados-vm`.

| ID | Resultado medido en Docker |
| --- | --- |
| QA-052-02 | 5 sesiones, 5 de 57 peticiones fallaron, saldo 80 con 5 entregas. 30 sesiones, 24 de 259 peticiones fallaron, saldo 32 con 29 entregas. El tramo configurado para 45 alcanzó un pico de 15 y terminó al inicio de sesión con 15 fallos de 25 peticiones y cero entregas. |
| QA-052-04 | Tras 49,44 s sin PostgreSQL, la misma sesión volvió a HTTP 200 a los 0,69 s de reconectar. Chrome recuperó el formulario en 616 ms y requirió seleccionar el lote y reenviar. El reenvío produjo una dispensación y saldo 88 en su propia base. |
| QA-052-05 | Restauración en un proyecto Compose nuevo en 27 s. Inventario, matrículas y adjunto coincidieron. Copia de hasta 152 s de antigüedad al incidente simulado, con una marca posterior excluida. Se verificaron los tres SHA-256 de los respaldos exportados. |
| QA-052-06 | Registros de CPU, RAM, SQL y HTTP conservados. El calendario de muestras tuvo interrupciones y Gunicorn registró tiempos de espera agotados. ZAP 2.17.1 ejecutó el baseline contra 36 URL públicas. Salida 2 con 11 advertencias. El JSON registró 1 alta, 2 medias, 4 bajas y 6 informativas. |

El [borrador para el Informe 2](../../docs/borradores/LABORATORIO_DOCKER_POSTGRES_INFORME2.md) detalla los percentiles con denominadores y las limitaciones del ensayo. Después de la carga inicial se ajustó el guion Locust para conservar la excepción de transporte original y salir del contexto de reporte antes de detener el usuario por fallo de acceso.

El diagnóstico de Ubuntu registró bloqueos de CPU virtual de hasta 229 s. La repetición con rampa gradual del perfil de 45 quedó bloqueada después del arranque de los servicios, durante la preparación de datos. VirtualBox confirmó estado `running` tras pausar y reanudar, sin nuevas salidas al cierre. Log `20261211-195443-repeticion.log`. Las cifras de rendimiento quedan limitadas a las corridas iniciales. Ejecutar la repetición en un entorno estable antes de usar estas métricas como nivel de servicio del piloto.

## Repetición del 15 de diciembre para los comentarios 6.1 y 6.2

En Ubuntu 26.04.1, Docker Engine 29.1.3 y Compose 2.40.3 iniciaron el proyecto ficticio `qa1512-144456-3394`. Se aplicaron las migraciones y Docker mostró PostgreSQL y Django saludables. Una consulta del servidor confirmó PostgreSQL 17.12. La terminal registró bloqueos de CPU de 86, 45 y 117 s. Los intentos de retoma quedaron en la preparación. No se generaron una serie de monitoreo ni una medición nueva de restauración. Capturas y bitácoras en `.test-artifacts/postgres-052/retoma-1512/Evidencia-15-diciembre`.

La evidencia del 11 de diciembre respalda la restauración integral local de base, aplicación y adjunto. La verificación HTTP de esa corrida comprobó consulta y descarga. El criterio de continuidad que exige también una escritura autorizada después de restaurar queda por comprobar. Para disponibilidad, iniciar una serie periódica y sostenida en un entorno estable, con muestreo de CPU, RAM, ruta HTTP autenticada y PostgreSQL, y registrar las interrupciones programadas por separado.

## Evidencia ZAP incorporada al Informe 3 — 2026-12-17

Se contrastó el JSON original de ZAP 2.17.1 con el registro de ejecución. Resultado del 11 de diciembre: 36 URL públicas, 13 tipos de alerta (1 alta, 2 medias, 4 bajas y 6 informativas), salida 2. La compilación del laboratorio se preparó sobre 21ed296 con cambios locales. El anexo A12 registra su identificación, alcance y fecha, y la sección 6.4 lo enlaza con los criterios de seguridad.

Se verificó que el ZIP de entrega conserva los seis archivos originales byte por byte y contiene sus SHA-256. El Informe 3 se preparó en una copia. El reensayo de la versión candidata, la evaluación de la alerta alta y la revisión pasiva del recorrido autenticado están pendientes.

Se exportaron el original y la copia final con Microsoft Word. Ambos tienen 124 páginas. Se compararon las páginas renderizadas y se revisaron visualmente las cinco con cambios de contenido o flujo (43, 87, 109, 123 y 124).

## Protocolo de reensayo de A12

Controles de aceptación: inventario y huella del recurso efectivamente servido, recorrido equivalente entre versiones, prueba de sesión válida por rol, recuento pasivo por severidad y reporte original. El cotejo de Docker/PostgreSQL del 11 se conserva como antecedente cuando se utilice un entorno auxiliar.

### Resultados del 17 de diciembre de 2026

Entorno auxiliar en Windows, revisión f8ac2ef, Python 3.12.0, Django 5.2.18, PostgreSQL 17.12, WhiteNoise 6.11.0 y Waitress 3.0.2. ZAP 2.17.1 con Retire.js 0.70.0 observó las solicitudes en modo Safe. Se ejecutó `.test-artifacts/informe3-zap/reensayo/ejecutar.ps1`. PostgreSQL se inició en loopback sobre un directorio nuevo. Se aplicaron migraciones de la base ficticia, `check` quedó sin incidencias y se comprobó la fixture. Las dos aplicaciones de prueba y el proxy se cerraron al finalizar.

Se verificó el inicio de sesión de docente y estudiante, las consultas autorizadas (200), la redirección anónima (302) y las denegaciones de una receta de un curso sin matrícula y un adjunto ajeno (404). No se envió una dispensación. Los SHA-256 del recurso servido coincidieron con las copias de referencia y candidata. Ambas corridas terminaron con 58 URL y cola pasiva en cero.

| Variante | Alta | Media | Baja | Informativa | Regla 10003 |
| --- | ---: | ---: | ---: | ---: | --- |
| DOMPurify 3.4.16 | 1 | 2 | 1 | 4 | Presente |
| DOMPurify 3.5.1 | 0 | 2 | 1 | 4 | Ausente |

Las dos alertas medias se refieren a CSP y al origen cruzado de recursos estáticos. La baja señala la cookie CSRF sin HttpOnly. El Word y el ZIP de la carpeta `reensayo/entrega` conservan los dos ensayos y el antecedente de Docker del 11. Los cuatro informes HTML/JSON y los recorridos se cotejaron byte por byte dentro del ZIP. La remediación se verificó en la copia candidata. La próxima compilación de entrega debe incorporar el recurso validado y repetir los controles aplicables al entorno de destino.

Seguimiento 053 del 17 de diciembre: la versión 3.5.1 se integró al proyecto. Los estáticos recolectados desde el repositorio sirvieron el archivo con la huella oficial y un nuevo recorrido ZAP autenticado registró 0 alertas altas en 58 URL. [Verificación de la corrección](../053-dompurify-351/validation.md).
