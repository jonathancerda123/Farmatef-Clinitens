# Plan — Taller clínico, pauta y ficha

Reutilizar los casos ficticios y la autenticación de sesión. La invitación se almacena mediante huella y cada ingreso recibe una identidad de práctica limitada a su caso. Los permisos actuales de alumnos matriculados y docentes conservan su ruta normal. Las listas de participantes del curso siguen gestionándose desde el flujo habitual.

Conservar las filas de catálogo y las órdenes anteriores. Añadir la pauta docente al caso y guardar los resultados de comparación en la orden. La simulación compara con la pauta configurada para ese caso, sin inferir reglas clínicas.

Conservar códigos de ficha, propiedad, estados y versiones. Usar la actividad activa como requisito de ingreso y de edición. Aplicar la migración únicamente a una copia ficticia bajo .test-artifacts y verificar un regreso seguro a la demo anterior.
