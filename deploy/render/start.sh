#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
export DJANGO_SETTINGS_MODULE=core.render_demo_settings
python deploy/render/respaldo_academico064.py
python deploy/render/respaldo_colaboracion065.py
python deploy/render/respaldo_adjuntos061.py
python manage.py migrate --noinput
python deploy/render/bootstrap_admin.py
# Un solo proceso/hilo: la caché local de credenciales no se comparte entre workers.
exec gunicorn core.wsgi:application --bind "0.0.0.0:${PORT:?Render debe definir PORT}" --workers 1 --worker-class sync --threads 1 --timeout 60 --error-logfile -
