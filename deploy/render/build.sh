#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
python -m pip install -r deploy/render/requirements.txt
npm ci --prefix theme/static_src
npm run build --prefix theme/static_src
python manage.py check --deploy --settings=core.render_demo_settings --fail-level ERROR
python manage.py collectstatic --noinput --settings=core.render_demo_settings
