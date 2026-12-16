# Tareas — 035

Spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

- [x] T-035-01 — Inspeccionar Git, documentación y límites vigentes de Render; registrar gratuidad, fecha probable y estrategia de ramas. RF-035-01/02.
- [x] T-035-02 — Ejecutar checks y suite local aislada para establecer la base de partida. No equivale a validación del hosting. RF-035-04/06.
- [x] T-035-03 — Preparar configuración, dependencias y build/arranque específicos de demo en checkout aislado; no modificar el trabajo local del equipo. RF-035-01/02/03/07. Preparación hecha, diez regresiones correctas; ejecución Linux pendiente.
- [x] T-035-04 — Documentar las exclusiones del recorrido demostrable: adjuntos temporales y correo desactivado. RF-035-07. No resuelve adjuntos persistentes ni acredita aceptación de estas limitaciones.
- [ ] T-035-05 — Ensayar PostgreSQL, migraciones, permisos, dispensación concurrente y exportación/restauración con datos ficticios. RF-035-03/04/05/06.
- [ ] T-035-06 — Confirmar acceso a la cuenta, revisar recursos Free e integrar/publicar archivos por el flujo del equipo con autorización de commit/push. RF-035-01/02.
- [ ] T-035-07 — Crear demo Free y registrar vencimiento real; verificar HTTPS, reinicio, despliegue y persistencia; completar recorrido de navegador. RF-035-01/03/04/07.
- [ ] T-035-08 — Medir carga acordada, ensayar recuperación y preparar contingencia local para la defensa probable del 21/12. RF-035-05/06.

## Autorización y reanudación

Autorización explícita posterior del 16/12: commit/push de la preparación a codex/pruebas-render y continuación del despliegue gratuito; main intacta y presupuesto cero. Se procede con el alcance ya revisado, sin solicitar nuevamente ese permiso. Registro del resultado de publicación y despliegue en validation.md.

2026-12-16: preparación actualizada a 817a5f0; la carpeta principal sigue en valentina y conserva los cambios del manual 047. Se resguardaron solo las tres adiciones documentales propias de noviembre antes del fast-forward, en .test-artifacts/render035-docs-noviembre. Se repitieron diez regresiones Render, check/cotejo y 157 pruebas Django (156 correctas, una omitida), 17 JS y build Node 22.23.5/Tailwind 4.3.3. Se agregó guía paso a paso en deploy/render/README.md. Sin gastos, recursos, commit/push ni conexión a bases habituales. Publicar esta rama permanece pendiente de autorización explícita; no avanzar al despliegue del main desactualizado por error.

El 2026-11-24 Valentina acepta empezar pruebas siempre que no haya gasto. Se consideran autorizadas la preparación y pruebas aisladas dentro de ese límite. Confirmó el inicio de sesión; panel Render autenticado comprobado y formulario New Web Service abierto, sin crear recursos. Rama temporal y worktree creados; no se hicieron commits/push. No solicitar contraseñas ni tokens por el chat; usar acceso interactivo si se necesita.

Próximo paso autorizado: publicar la preparación revisable exclusivamente en codex/pruebas-render. Después crear recursos Free, registrar vencimiento y verificar PostgreSQL/HTTP real; no integrar en main en este alcance. No iniciar la cuenta atrás de PostgreSQL antes de disponer del código público preparado.
