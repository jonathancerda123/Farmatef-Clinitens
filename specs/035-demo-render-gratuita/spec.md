# 035 — Demo gratuita en Render para la defensa

Fecha: 2026-11-24. Estado: preparación y comprobaciones locales iniciadas; no desplegada. Fuente: solicitud de Valentina de empezar pruebas sin gastar dinero, con defensa probable el 2026-12-21. Área: infraestructura de demostración.

Reanudación 2026-12-16: se retoma la solicitud de despliegue sin respuesta previa a la autorización de commit/push. Se conserva el límite $0 y la base ficticia nueva. Rama de pruebas avanzada por fast-forward a valentina 817a5f0, que contiene main y la integración reciente de Jonathan. Diez regresiones de configuración correctas, 156 pruebas Django correctas y una omitida, 17 JS correctas y build Node 22 correcto. Son pruebas locales; recursos Render, persistencia real y publicación Git siguen pendientes.

Autorización posterior del 2026-12-16: «Sí, autorizo el commit y push de la preparación a codex/pruebas-render. Sigamos con el despliegue gratuito, sin modificar main ni gastar dinero». Quedan autorizadas esa publicación y la demo Free; no gastos, cambios en main, transferencia de datos locales ni producción.

Autorizada la preparación y las pruebas gratuitas. No se infiere autorización para gastos, commit/push, publicación de datos locales ni cambios en la base habitual. La usuaria confirmó el inicio de sesión y se comprobó el panel autenticado de Render el 2026-11-24. Revisión humana de la demo: pendiente.

## Problema, actores y resultado

Jonathan y Valentina trabajan en sus ramas e integran en main. Se necesita comprobar el proyecto por internet antes de la defensa, sin alterar ese flujo ni depender de la copia local del equipo para la demostración.

Observado: Django 5.2.18, SQLite local, adjuntos privados y trabajo local pendiente de publicación. Configuración Render preparada sin commit en el worktree aislado de codex/pruebas-render. Propuesto: un único Web Service Free y una única base Render Postgres Free con datos exclusivamente ficticios. Alojamiento aún no verificado.

## Alcance y exclusiones

- Documentar límites gratuitos y fechas; preparar y ensayar configuración específica de demo antes de publicar.
- Mantener las tres ramas del equipo; proponer una cuarta rama temporal `codex/pruebas-render` para la preparación y posterior integración en main. Render se conectaría a main con despliegues manuales inicialmente.
- No crear servicios de pago, discos persistentes de pago, dominios contratados ni activar ampliaciones de pago. Usar una cuenta sin método de pago cuando sea posible; si ya tiene uno, comprobar las condiciones y controles de facturación antes de crear recursos.
- No subir SQLite, .env, medios recibidos, credenciales ni exportaciones con datos personales. No usar core.test_settings ni core.local_runtime como configuración pública.
- No se promete persistencia de adjuntos locales. Resolver y verificar su almacenamiento privado gratuito o delimitar explícitamente un recorrido sin cargas persistentes antes de publicar la demo.
- No incluye producción, SLA, garantía de disponibilidad, migración de datos originales, purga histórica ni una prueba de carga ilimitada.

## Requisitos y aceptación

Ampliación autorizada el 2026-12-16: habilitar en Render el acceso por código de taller que ya implementó Jonathan. RF-035-08: la configuración de demo lee CLINITENS_TALLER_INVITADOS como booleano (desactivado por defecto); al habilitarlo, el login público muestra «Ingresar con código de taller» y su destino responde con formulario de código/alias. Se conservan límites, caducidad, cupos y permisos de 051. No requiere pull/merge en main, modelos nuevos ni migraciones. La autorización de publicación/despliegue en codex/pruebas-render y el presupuesto cero se conservan.

| RF | Resultado verificable | Límite / caso negativo |
|---|---|---|
| RF-035-01 | Solo recursos Free; registrar fecha de creación y vencimiento exactos mostrados en el panel | Detener cualquier selección que implique costo; límites pueden suspender el servicio |
| RF-035-02 | Preparación aislada, integración revisada en main y actualización manual de la misma URL | Cambios solo locales no se consideran publicados; no desplegar durante la defensa |
| RF-035-03 | PostgreSQL ficticio conserva un registro tras reinicio y despliegue | SQLite y archivos locales del contenedor no constituyen almacenamiento persistente |
| RF-035-04 | Login y recorridos docente/estudiante; ficha, dispensación, stock y PDF; rutas ajenas denegadas | Probar con perfiles distintos y solicitudes directas; conservar reglas por curso y área |
| RF-035-05 | Exportación privada y restauración ensayadas antes de la expiración; copia local de demostración disponible | La base Free no ofrece respaldos administrados; revertir código no revierte datos |
| RF-035-06 | Medir respuesta, errores y recursos con usuarios ficticios según concurrencia acordada | No deducir capacidad por cantidad de tablas ni convertir pruebas SQLite en evidencia PostgreSQL |
| RF-035-07 | Adjuntos conservan autorización; documentar qué persiste y qué se excluye; correo de recuperación probado o pendiente visible | No hacer públicos los medios; SMTP en puertos 25/465/587 está bloqueado en Web Service Free |

## Fechas y condiciones verificadas

Del 2026-11-24 al 2026-12-21 transcurren 27 días. PostgreSQL Free vence 30 días después de su creación; creado el 24/11 vencería aproximadamente el 24/12, según hora exacta del proveedor. No es un mes gratuito de todos los servicios. La fecha de defensa es probable y no sustituye las fechas académicas históricas de 005.

Web Service Free: suspensión después de 15 minutos sin tráfico, arranque aproximado de un minuto, sistema de archivos efímero, sin disco persistente. PostgreSQL Free: una base por workspace, 1 GB, 30 días, sin respaldos administrados. Se deben comprobar horas, transferencia y minutos de compilación disponibles en la cuenta; sin método de pago, los excesos pueden suspender servicios o nuevas compilaciones.

Fuente oficial consultada el 2026-11-24: [Deploy for Free](https://render.com/docs/free). Despliegues: [Deploying on Render](https://render.com/docs/deploys).

## Carga del arsenal autorizada — 2026-12-17

RF-035-09: solicitud explícita de ingresar el PDF en el inventario de Render con precios, existencias, lotes y ubicaciones ficticios por orden alfabético. Destino exclusivo admin del servicio existente. Fuente de 363 presentaciones ya incluida/cotejada (007/038); conservar nombre, concentración, forma, clasificación y observaciones. No borrar el registro de prueba ni tocar cuentas, recetas o inventarios ajenos. Sin cambios de esquema ni main, con presupuesto cero.
