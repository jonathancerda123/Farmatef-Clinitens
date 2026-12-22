from django.apps import AppConfig


class ClinitensdocenteappConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "CliniTensDocenteApp"

    def ready(self):
        from . import signals  # noqa: F401
