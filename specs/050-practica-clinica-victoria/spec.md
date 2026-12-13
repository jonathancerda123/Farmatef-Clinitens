# 050 — Práctica clínica a partir de la revisión de Victoria

2026-12-10. Implementación autorizada para los pendientes del área clínica. Enfermería y Urgencia ya tienen los cambios de las especificaciones 048 y 049.

- RF-050-01. Las entradas estudiantiles de Laboratorio Clínico y Centro de Apoyo Diagnóstico permiten localizar un paciente por código SIM entre casos publicados de cursos matriculados. La página de práctica ofrece ambos destinos en la misma búsqueda. No se piden datos reales.
- RF-050-02. En Laboratorio el estudiante confirma al paciente, selecciona exámenes de un catálogo educativo y elige el tubo de cada examen antes de ver el resumen. El catálogo combina opciones del caso con opciones ficticias de práctica. El nombre de la muestra y el tubo asociado se muestran después de la elección. Si hay varios tubos, el alumno elige su secuencia para esta práctica. El servidor valida cada par y posición y conserva la orden, el historial, el PDF y las etiquetas existentes. El PDF y las etiquetas mantienen la instantánea y secuencia de la orden simulada.
- RF-050-03. En Apoyo Diagnóstico, la búsqueda lleva a los resultados preparados por el docente. El estudiante puede consultarlos y marcar la revisión. Las rutas directas verifican publicación y matrícula.
- RF-050-04. Si el docente desactiva un código de Ficha Clínica, la ficha iniciada se puede consultar en solo lectura. Los POST directos de guardado y envío quedan bloqueados, incluso desde pestañas abiertas. Reactivar el código permite continuar un borrador propio. La revisión docente y los estados de entrega conservan sus reglas.
- RF-050-05. La entrada rápida usa la cuenta y matrícula existentes, sin contraseñas compartidas ni datos reales. La importación por Excel existente sigue siendo el mecanismo para matricular listas. Cualquier acceso sin cuenta queda para decisión explícita.

La implementación no cambia FarmaTEF ni requiere migraciones. Aceptación humana pendiente.
