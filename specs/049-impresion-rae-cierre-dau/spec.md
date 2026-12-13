# 049 — Impresión de Enfermería y cierre flexible de Urgencia

2026-12-10. Primera ampliación tras la revisión de Victoria y la confirmación del prototipo RAE. Se trabaja en Enfermería y Urgencia con una demo ficticia.

- RF-049-01. El estudiante autorizado y el docente con acceso al registro pueden abrir la versión guardada del RAE y usar el diálogo del navegador para imprimir o guardar como PDF. El documento identifica la simulación, el paciente SIM, estado, curso, autor y fechas. Un borrador se rotula como tal. La ruta directa aplica los permisos existentes.
- RF-049-02. En Urgencia se puede guardar un borrador parcial y finalizar con un dato de cierre, un procedimiento registrado o signos vitales guardados. Una atención completamente vacía no se finaliza. Los campos conservan sus límites, el cierre registra su fecha y un DAU finalizado permanece en solo lectura.

No requiere cambios de esquema. Laboratorio, Ficha Clínica, acceso de talleres y FarmaTEF son alcances posteriores.

## Ajuste tras la revisión de la demo

RF-049-03. El detalle y la vista de impresión muestran **Descargar PDF**. La descarga genera un archivo del registro guardado con los mismos permisos que la impresión. Se conservan autor, estado, fechas, cuidados y observaciones. Las notas largas deben continuar en páginas adicionales.
