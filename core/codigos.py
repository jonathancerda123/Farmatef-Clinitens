"""Códigos para copiar o dictar en actividades educativas."""
from secrets import choice


ALFABETO_CODIGO = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
LONGITUD_CODIGO = 8


def generar_codigo_breve():
    return "".join(choice(ALFABETO_CODIGO) for _ in range(LONGITUD_CODIGO))
