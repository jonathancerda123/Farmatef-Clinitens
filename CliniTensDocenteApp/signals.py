from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from .models import Curso
from .academico import preparar_matricula


@receiver(m2m_changed, sender=Curso.estudiantes.through)
def carrera_matricula(sender, instance, action, reverse, pk_set, **kwargs):
    if action != "pre_add" or not pk_set:
        return
    if reverse:
        for curso in Curso.objects.filter(pk__in=pk_set).order_by("pk"):
            preparar_matricula(curso, {instance.pk})
    else:
        preparar_matricula(instance, pk_set)
