FROM python:3.12-slim
WORKDIR /srv/clinitens
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt /srv/clinitens/
COPY qa/postgres/requirements-qa.txt /tmp/requirements-qa.txt
RUN pip install --no-cache-dir -r requirements.txt -r /tmp/requirements-qa.txt && pip check
COPY . /srv/clinitens/
RUN CLINITENS_QA_CONTAINER=1 python manage.py collectstatic --noinput --settings=core.postgres_test_settings
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--threads", "8", "--access-logfile", "-", "core.wsgi:application"]
