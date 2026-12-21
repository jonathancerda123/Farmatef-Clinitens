"""Comprobación mínima del proceso y la conexión de la demo."""
from django.conf import settings
from django.db import connection
from django.http import Http404, JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def health(request):
    if not getattr(settings, "CLINITENS_DEMO_DB_MEDIA", False):
        raise Http404
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        cursor.fetchone()
    response = JsonResponse({"status": "ok", "release": "adjuntos061-persistencia"})
    response["Cache-Control"] = "no-store"
    return response
