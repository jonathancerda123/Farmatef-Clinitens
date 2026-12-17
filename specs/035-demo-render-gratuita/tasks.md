# Tareas — 035

Spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

- [x] T-035-01 — Inspeccionar Git, documentación y límites vigentes de Render; registrar gratuidad, fecha probable y estrategia de ramas. RF-035-01/02.
- [x] T-035-02 — Ejecutar checks y suite local aislada para establecer la base de partida. No equivale a validación del hosting. RF-035-04/06.
- [x] T-035-03 — Preparar configuración, dependencias y build/arranque específicos de demo en checkout aislado; no modificar el trabajo local del equipo. RF-035-01/02/03/07. Preparación hecha, diez regresiones correctas; ejecución Linux pendiente.
- [x] T-035-04 — Documentar las exclusiones del recorrido demostrable: adjuntos temporales y correo desactivado. RF-035-07. No resuelve adjuntos persistentes ni acredita aceptación de estas limitaciones.
- [ ] T-035-05 — Ensayar PostgreSQL, migraciones, permisos, dispensación concurrente y exportación/restauración con datos ficticios. RF-035-03/04/05/06.
- [x] T-035-06 — Confirmar acceso a la cuenta, revisar recursos Free y publicar archivos autorizados en codex/pruebas-render. RF-035-01/02. Commit a7389be publicado; no integración en main.
- [ ] T-035-07 — Demo Free, HTTPS y administrador comprobados; cuenta y sesión persisten tras despliegue sin variables iniciales y nuevo login correcto. Vence PostgreSQL el 15/01/2027. Pendientes recorrido de negocio autenticado y persistencia de sus registros. RF-035-01/03/04/07.
- [ ] T-035-08 — Medir carga acordada, ensayar recuperación y preparar contingencia local para la defensa probable del 21/12. RF-035-05/06.
- [x] T-035-09 — Retirar exclusivamente las tres variables iniciales y comprobar acceso. RF-035-02/03/04. Cinco claves de funcionamiento conservadas; despliegue Live, sesión persistente y logout/login como admin correctos el 16/12. No se consultó su contraseña.
- [x] T-035-10 — Leer y habilitar la opción de talleres en Render; probar login y ruta de taller en ambos estados y revisar en el servicio público. RF-035-08. Commit 24b76df desplegado Live el 16/12 con CLINITENS_TALLER_INVITADOS=1; once regresiones Render y ocho de talleres/DAU correctas. Enlace visible y navegación al formulario público comprobados. Sin cambios en main ni reglas clínicas.
T-035-11 — **Cancelada por la usuaria el 16/12**. No se creó servicio nuevo ni se suspendió el anterior. Conservar el enlace con -demo; no retomar el cambio de URL salvo nueva solicitud.
- [x] T-035-12 — Integrar y desplegar los cambios nuevos de valentina 2766cfc en el servicio existente; suite, build y verificación de login/taller/recursos de sala. Autorizado y completado el 17/12: e976863 Live en 1m 37s; login/taller y cuatro recursos estáticos 200 con contenido cotejado. Sin cambios en main, datos locales ni planes Free. Recorrido funcional docente público pendiente de aceptación.

## Autorización y reanudación

Autorización explícita posterior del 16/12: commit/push de la preparación a codex/pruebas-render y continuación del despliegue gratuito; main intacta y presupuesto cero. Se procede con el alcance ya revisado, sin solicitar nuevamente ese permiso. Registro del resultado de publicación y despliegue en validation.md.

2026-12-16: preparación actualizada a 817a5f0; la carpeta principal sigue en valentina y conserva los cambios del manual 047. Se resguardaron solo las tres adiciones documentales propias de noviembre antes del fast-forward, en .test-artifacts/render035-docs-noviembre. Se repitieron diez regresiones Render, check/cotejo y 157 pruebas Django (156 correctas, una omitida), 17 JS y build Node 22.23.5/Tailwind 4.3.3. Se agregó guía paso a paso en deploy/render/README.md. Sin gastos, recursos, commit/push ni conexión a bases habituales. Publicar esta rama permanece pendiente de autorización explícita; no avanzar al despliegue del main desactualizado por error.

El 2026-11-24 Valentina acepta empezar pruebas siempre que no haya gasto. Se consideran autorizadas la preparación y pruebas aisladas dentro de ese límite. Confirmó el inicio de sesión; panel Render autenticado comprobado y formulario New Web Service abierto, sin crear recursos. Rama temporal y worktree creados; no se hicieron commits/push. No solicitar contraseñas ni tokens por el chat; usar acceso interactivo si se necesita.

Publicación, despliegue gratuito, activación admin, retirada de variables iniciales y nuevo ingreso realizados el 16/12; detalles e identificadores en validation.md. Próximo paso: recorrer las funciones docentes/estudiantiles con datos ficticios y ensayar exportación/restauración antes de depender de la demo. No integrar en main en este alcance.

- [x] T-035-13 — Cotejar PDF, preparar/ensayar carga APS aditiva e idempotente, aplicar solo a admin Render y revisar inventario/localizador; restaurar Start Command. RF-035-09.
