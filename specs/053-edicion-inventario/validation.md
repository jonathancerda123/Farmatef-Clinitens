# Validación

En la rama `valentina`, el comando `manage.py test FarmaTEFApp --settings=core.test_settings` con el intérprete de `.test-artifacts/venv-demo` ejecutó 57 pruebas. Pasaron 56 y se omitió una. La regresión cubre el lápiz, la edición, los permisos, el reenvío obsoleto y la conservación del saldo.

La migración `0014_edicioninventario` se aplicó a la base temporal de las pruebas. Para probar en el prototipo habitual, respaldar su SQLite antes de aplicar la migración con la configuración de esa instancia. La migración crea una tabla nueva. Para recuperar el historial tras una reversión, conservar el respaldo actualizado de la base.
