# 051 — Acceso por taller, pauta de laboratorio y código de ficha

2026-12-10. Implementación autorizada para probar los ajustes pendientes de la revisión de Victoria. La base habitual queda fuera de la prueba.

- RF-051-01. El docente clínico genera un código temporal para un caso publicado propio. Permite entrar al taller sin matrícula previa con un alias ficticio. La identidad de cada participante queda asociada a sus registros, sin RUT real ni contraseña compartida. El código vence en dos horas, admite hasta 40 ingresos y se puede cerrar. El participante accede únicamente al caso de ese taller en Enfermería, Urgencia, Laboratorio y Apoyo Diagnóstico. La autorización se comprueba también en cada ruta directa, informe y exportación.
- RF-051-02. Un mismo identificador de paciente SIM del caso funciona en todos los módulos del taller. Los formatos con y sin puntos de un identificador SIM con formato de RUT se normalizan. Otros códigos SIM previos se conservan. La consulta se limita al caso autorizado.
- RF-051-03. Laboratorio admite una pauta docente opcional, con exámenes y posición de cada tubo del caso. La pauta permanece reservada hasta emitir la orden, que conserva aciertos y diferencias del ejercicio como retroalimentación. Los catálogos y órdenes anteriores siguen disponibles y pueden carecer de pauta.
- RF-051-04. El alumno escribe el código de Ficha Clínica. El docente se determina desde el código. Desactivar bloquea la apertura del caso y el acceso directo al editor. Reactivar recupera el borrador. Los resultados de fichas ya enviadas o calificadas conservan su acceso previo.

Las invitaciones y la retroalimentación persistida requieren una migración aditiva, ensayada primero en memoria y en una copia ficticia de la demo. FarmaTEF queda fuera del cambio.
