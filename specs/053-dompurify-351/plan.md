# Plan técnico — DOMPurify 3.5.1

[Alcance](spec.md)

1. Cotejar el paquete oficial npm con su integridad y extraer la distribución y licencia. Fijar versión en los dos manifiestos y versionar la URL que genera la plantilla.
2. Recolectar los estáticos directamente desde el proyecto, iniciar Django y PostgreSQL en loopback y comprobar la respuesta real. Ejecutar el recorrido pasivo de QA-052-06 con la versión incorporada.
3. Actualizar la copia del Informe 3 y empaquetar los archivos de corrección y la evidencia original de las corridas. Cotejar huellas y revisar la presentación de A12.

El cambio no implica migración ni configuración nueva. La reversión consiste en recuperar los archivos de distribución, plantilla y manifiestos del mismo estado anterior.
