# Informe 2: resultados del laboratorio Docker y PostgreSQL

Fecha de preparación 2026-12-11. Fuente del cruce académico: síntesis de la retroalimentación compartida por el equipo. Confirmar numeración y términos contra el Word comentado antes de entregar. [Guion completo del laboratorio](../../qa/postgres/README.md) · [Estado de validación](../../specs/052-laboratorio-docker-postgres/validation.md)

## Texto para la arquitectura

> AWS se describe como arquitectura de referencia para el diseño y la estimación de costos. Render se considera para el despliegue de un piloto. El laboratorio académico usa Django y PostgreSQL 17 en Docker con datos ficticios. Si el piloto usa Render PostgreSQL, se seleccionará explícitamente la misma versión mayor para facilitar la comparación. El laboratorio mide el desempeño y la recuperación en su propia configuración. El piloto requiere repetir las mediciones en el alojamiento elegido.

Render permite escoger PostgreSQL 17 y ofrece PostgreSQL 18 por defecto en la documentación consultada. Si el piloto considera el plan gratuito de PostgreSQL, registrar que expira a los 30 días, tiene 1 GB de almacenamiento y carece de recuperación administrada. La estrategia de respaldo del equipo debe reflejar el plan finalmente utilizado. [Creación de Render Postgres](https://render.com/docs/postgresql-creating-connecting) · [Límites del plan gratuito](https://render.com/docs/free#free-postgres) · [Recuperación y respaldo](https://render.com/docs/postgresql-backups)

## Trazabilidad de pruebas y anexos

| Comentario de la síntesis | Ensayo | Evidencia a adjuntar | Resultado Docker |
| --- | --- | --- | --- |
| 2.1.3.9. Latencia por operación y volumen de curso | Carga con 5, 30 y 45 sesiones de FarmaTEF | CSV por operación, historial, errores y cotejo persistido | Corridas iniciales ejecutadas. Incumplimiento del criterio de fallos. El ensayo configurado para 45 alcanzó un pico observado de 15. |
| 2.1.3.10 y 2.1.4.11. Simultaneidad, conectividad y recuperación de sesión | PT-05 más desconexión de PostgreSQL y modo Offline del navegador | Salida PT-05, bitácora, capturas y cotejo de estado | PT-05 y recuperación de sesión verificados. Modo Offline requirió seleccionar el lote y reenviar. |
| 18 y 19. Restauración | Restaurar base, adjunto y aplicación en un destino limpio | Hashes, salida de la restauración, verificación por HTTP y cronómetro | RTO observado de 27 s. Copia de hasta 152 s de antigüedad y una marca posterior ausente, según lo esperado. |
| Monitoreo durante carga | CPU, RAM, conexiones y actividad SQL | Muestras sincronizadas con CSV y registros HTTP | Muestras guardadas. Hubo intervalos sin observación y reinicios de workers registrados. |
| 20. Seguridad | Revisión pasiva del entorno local | Reporte ZAP, rutas alcanzadas y revisión de alertas | 36 URL. El JSON registró 1 alerta alta, 2 medias, 4 bajas y 6 informativas. |

## KPI y niveles de servicio

| Indicador | Cálculo y evidencia | Meta o interpretación |
| --- | --- | --- |
| Latencia por operación | p50/p95/p99 en ms, máximo y número de muestras. Identificar operación, perfil de concurrencia y ventana medida. | La referencia histórica fue 3 s para navegación. Acordar el percentil o máximo exigible y qué operaciones aplican antes de evaluar cumplimiento. |
| Fallos HTTP o funcionales | Solicitudes fallidas o con respuesta funcional inesperada ÷ solicitudes emitidas × 100. Mostrar conteos por operación. | Cero en el recorrido nominal como criterio del ensayo. Enumerar los fallos esperados de la prueba de interrupción aparte. |
| Curso simultáneo | Pico de sesiones activas, alumnos que completaron ÷ alumnos lanzados y solicitudes/s. Cotejar las escrituras contra PostgreSQL. | Perfil de ensayo de 45 sesiones. Carga máxima validada: mayor tramo repetido que cumple la latencia y el criterio de fallos adoptados. |
| Consistencia de stock | Casos con saldo, dispensación y movimientos exactos ÷ casos ejecutados. PT-05 exige una entrega y un rechazo. Para 45 dispensaciones de 2 unidades, saldo esperado 0 de 90 iniciales. | 100% en los casos ejecutados, con denominador publicado. |
| Recuperación de sesión | Tiempo desde reconexión hasta la primera operación autenticada exitosa. Registrar también duración total de la interrupción, guardados confirmados, reenvíos y duplicados. | Reportar resultados observados y estado de la sincronización automática. |
| RTO | Tiempo desde el inicio del incidente simulado hasta verificación exitosa de app, datos y adjunto. Anotar cuál fue el instante inicial. | ≤30 min como meta académica mencionada en la retroalimentación. Resultado de laboratorio pendiente. |
| RPO | Diferencia de tiempo entre el incidente y el último punto recuperable. Complementar con escrituras confirmadas en origen y ausentes al restaurar. | Meta pendiente de acuerdo. Un respaldo sin escrituras posteriores puede recuperar todos los registros y aun así tener antigüedad medible. |
| Disponibilidad del piloto | (Tiempo del período acordado − tiempo indisponible) ÷ tiempo del período × 100, con sondeo y exclusiones acordadas. | Requiere observación durante la ventana del piloto. La prueba de 2 min sirve para latencia y fallos bajo carga. |

## Ficha por corrida

- Fecha y zona horaria, operador, revisión Git y estado local, hash de imagen, versión efectiva de PostgreSQL, Django y Locust.
- CPU/RAM disponibles para Docker, topología, versión de Docker/Compose, número de sesiones, datos iniciales, duración y velocidad de arranque.
- Por operación: solicitudes, fallos, p50/p95/p99, máximo, solicitudes/s y unidad. Guardar el CSV original.
- Resultado de stock, corte de red, RTO/RPO o reporte pasivo según corresponda. Vincular archivos de evidencia y documentar límites y discrepancias.

Para pegar en el informe tras ejecutar:

| Sesiones | Operación | Solicitudes | Fallos | p50 ms | p95 ms | p99 ms | Máximo ms | Req/s | Anexo |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
|  |  |  |  |  |  |  |  |  |  |

Registra por separado el [antecedente académico de Windows y Ubuntu](RESULTADOS_PRUEBAS_INFORME2.md). Las corridas nuevas tendrán su propio código, perfil de carga y configuración de base.

## Primera evidencia en Docker

El 11 de diciembre de 2026 se levantaron Django 5.2.18 y PostgreSQL 17.12 en Docker Engine 29.1.3 y Compose 2.40.3 dentro de la VM Ubuntu 26.04, con 2 CPU virtuales y 3,32 GiB disponibles para Docker. La revisión corresponde a `21ed296` más la copia de trabajo de QA 052. Se migró una base vacía y se generó un curso ficticio con 45 estudiantes, 45 recetas, un lote de 90 unidades y un adjunto privado.

**PT-05 aprobado en PostgreSQL.** Dos recetas compitieron por siete unidades del mismo lote. Solo una entrega de cinco quedó confirmada, la otra falló por stock y el saldo fue de dos unidades. Django ejecutó un caso en 0,597 s con cero omisiones. El cotejo HTTP verificó el acceso del estudiante a su receta y del docente a su adjunto, con SHA-256 coincidente. Se registraron la redirección anónima y un 404 al solicitar el adjunto desde la cuenta estudiantil.

## Carga inicial en la VM

Locust 2.47.0, 120 s configurados por tramo y arranque de hasta 15 usuarios por segundo. Antes de cada tramo se recreó la base sintética. Los percentiles incluyen las solicitudes fallidas y usan el redondeo de Locust. Los archivos se identifican con el prefijo `20261211-191538` en `.test-artifacts/postgres-052/resultados-vm`.

| Sesiones configuradas | Pico observado | Solicitudes | Fallos | p50 agregado | p95 agregado | p99 agregado | Req/s | Dispensaciones persistidas | Stock |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 5 | 57 | 5 (8,77 %) | 0,91 s | 97 s | 98 s | 0,48 | 5 | 80 |
| 30 | 30 | 259 | 24 (9,27 %) | 8,2 s | 189 s | 192 s | 0,95 | 29 | 32 |
| 45 | 15 | 25 | 15 (60 %) | 221 s | 221 s | 221 s | 0,11 | 0 | 90 |

| Tramo | Solicitud | N | Fallos | p50 ms | p95 ms | p99 ms |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 5 | Formulario de acceso | 5 | 0 | 120 | 130 | 130 |
| 5 | Iniciar sesión | 5 | 0 | 960 | 2.100 | 2.100 |
| 5 | Listar recetas | 21 | 5 | 830 | 97.000 | 98.000 |
| 5 | Abrir receta | 5 | 0 | 1.200 | 2.300 | 2.300 |
| 5 | Registrar decisión y dispensar | 5 | 0 | 1.700 | 2.600 | 2.600 |
| 5 | Consultar evaluación | 16 | 0 | 780 | 1.900 | 1.900 |
| 30 | Formulario de acceso | 30 | 0 | 1.600 | 1.900 | 2.000 |
| 30 | Iniciar sesión | 30 | 1 | 19.000 | 28.000 | 28.000 |
| 30 | Listar recetas | 79 | 17 | 12.000 | 191.000 | 193.000 |
| 30 | Abrir receta | 29 | 0 | 9.800 | 11.000 | 12.000 |
| 30 | Registrar decisión y dispensar | 29 | 0 | 9.800 | 11.000 | 12.000 |
| 30 | Consultar evaluación | 62 | 6 | 6.600 | 189.000 | 192.000 |
| 45 | Formulario de acceso | 15 | 5 | 200 | 221.000 | 221.000 |
| 45 | Iniciar sesión | 10 | 10 | 221.000 | 221.000 | 221.000 |

El tramo de cinco completó todas sus dispensaciones y tuvo cinco consultas sin respuesta. El de 30 registró un HTTP 500 de inicio de sesión, 23 solicitudes sin respuesta y una dispensación menos que la esperada. El de 45 terminó antes de que el historial observara 45 sesiones y quedó limitado al acceso. Gunicorn registró tiempos de espera agotados y reinicio de workers. El kernel de Ubuntu registró bloqueos de CPU virtual de hasta 229 s. Uno de 89 s coincide con la hora en que se reportaron los cinco fallos del primer tramo. Las muestras de recursos también tuvieron pausas superiores al intervalo configurado. Los resultados incluyen la inestabilidad de la VM. Los tramos iniciales incumplieron la referencia de cero fallos y máximo de 3 s. Adjuntar `diagnostico-vm.txt` para contextualizar la medición.

Se preparó una repetición de 45 sesiones, con arranque de cinco por segundo y tres minutos configurados. Django y PostgreSQL quedaron saludables en un proyecto nuevo. La VM dejó de emitir registros durante la preparación de datos y continuó bloqueada después de una pausa y reanudación desde VirtualBox. Al cierre no había CSV adicional. Para determinar la capacidad de un curso completo, repetir en un entorno estable y verificar las 45 sesiones observadas, el cotejo de las escrituras y los umbrales acordados.

La desconexión entre Django y PostgreSQL se observó durante 49,44 s. Una consulta con la sesión abierta devolvió HTTP 500 durante la interrupción. La misma sesión volvió a responder HTTP 200 unos 0,69 s después de reconectar la red. El cotejo de base, lote y adjunto fue idéntico antes y después. Se conservan los eventos en `red-eventos-20261211-193833.txt` y las solicitudes en `red-sesion-20261211-193833.txt`.

En una segunda base de QA se abrió la práctica desde Chrome y se desconectó el navegador antes del envío. El POST devolvió `ERR_INTERNET_DISCONNECTED`. Al reactivar la conexión la misma sesión recuperó el formulario en 616 ms. Tras dos segundos de observación, no apareció una dispensación automática y el lote se mostraba sin selección. Al seleccionar nuevamente y reenviar una vez, PostgreSQL registró una respuesta, una dispensación y un movimiento de dos unidades. El saldo quedó en 88. Evidencia en `offline-navegador.txt`, `offline-verificacion.json` y cuatro capturas `offline-*.png`.

## Restauración completa

Se respaldaron PostgreSQL y los medios sintéticos, y se restauraron en un proyecto Compose nuevo con la imagen de Django ya disponible. Transcurrieron **27 s** desde el incidente simulado hasta cotejar el estado y verificar por HTTP el acceso y la descarga íntegra. Se recuperaron 45 matrículas, un lote con saldo 90, el adjunto y el estado de cero dispensaciones que tenía el origen. La comparación del estado antes y después fue idéntica.

Entre el inicio de la copia y el incidente pasaron **152 s**. Una marca de prueba insertada y confirmada después de la copia quedó fuera de la restauración. La edad de la copia aproxima el punto recuperable de este ensayo y la marca confirma una escritura posterior perdida. Adjuntar `restauracion.log`, `restauracion-origen.json`, `restauracion-destino.json` y `backup-sha256.txt`. La meta académica de RTO de 30 min se cumple en este ensayo local con la imagen disponible.

## Seguridad pasiva

ZAP 2.17.1 ejecutó el baseline de las rutas públicas del entorno ficticio y alcanzó 36 URL. El comando terminó con código 2, 11 advertencias y 57 reglas aprobadas. El reporte JSON contiene 13 tipos de alertas: 1 alta, 2 medias, 4 bajas y 6 informativas. Adjuntar `zap-baseline.html`, `zap-baseline.json`, `zap-baseline.txt` y `zap-imagen.txt`.

- **Alerta alta para revisión.** ZAP identificó el archivo servido `static/vendor/purify.min.js` como DOMPurify 3.4.16. Los tres avisos del mantenedor confirman rangos afectados que incluyen esa versión y documentan requisitos de configuración específicos. La llamada encontrada en `static/js/modal.js` usa las opciones por defecto. Queda pendiente completar la evaluación de aplicabilidad, actualizar la copia del proveedor y repetir la revisión pasiva. [Aviso GHSA-mrv2-3pqr-j5jr](https://github.com/cure53/DOMPurify/security/advisories/GHSA-mrv2-3pqr-j5jr) · [Aviso GHSA-c6gr-qvv4-5v3f](https://github.com/cure53/DOMPurify/security/advisories/GHSA-c6gr-qvv4-5v3f) · [Aviso GHSA-cg2g-xh64-v4q7](https://github.com/cure53/DOMPurify/security/advisories/GHSA-cg2g-xh64-v4q7)
- **Alertas medias.** ZAP registró ausencia de CSP en páginas públicas y acceso de origen cruzado con comodín en recursos estáticos públicos. Son controles a evaluar con la configuración del alojamiento piloto. El flujo de autenticación y la autorización de adjuntos se comprobaron con los recorridos HTTP del laboratorio.
