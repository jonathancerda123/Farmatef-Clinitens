"""Documento del registro educativo guardado, apto para impresión."""

from io import BytesIO
from xml.sax.saxutils import escape

from django.conf import settings
from django.utils import timezone
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def pdf_registro_enfermeria(atencion):
    buffer = BytesIO()
    titulo = f"Registro de Atención de Enfermería #{atencion.pk}"
    documento = SimpleDocTemplate(
        buffer, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=18 * mm, bottomMargin=20 * mm, title=titulo, author="CliniTENS",
    )
    azul = colors.HexColor("#1B4FA0")
    tinta = colors.HexColor("#212E42")
    tenue = colors.HexColor("#536379")
    borde = colors.HexColor("#D7E0EC")
    estilos = getSampleStyleSheet()
    cuerpo = ParagraphStyle("RAECuerpo", parent=estilos["BodyText"], textColor=tinta, fontSize=10, leading=15)
    pequeno = ParagraphStyle("RAEMeta", parent=cuerpo, textColor=tenue, fontSize=9, leading=13)
    titulo_estilo = ParagraphStyle(
        "RAETitulo", parent=cuerpo, textColor=azul, fontName="Helvetica-Bold", fontSize=17, leading=22,
    )
    seccion = ParagraphStyle(
        "RAESeccion", parent=estilos["Heading2"], textColor=azul, fontSize=12, leading=17, spaceBefore=12,
    )

    def texto(valor, estilo=cuerpo):
        contenido = "<br/>".join(escape(linea) for linea in str(valor).splitlines())
        return Paragraph(contenido, estilo)

    def fecha(instante):
        return timezone.localtime(instante).strftime("%d/%m/%Y %H:%M") if instante else "Sin fecha registrada"

    def celda(etiqueta, valor):
        return [texto(etiqueta, pequeno), texto(valor)]

    def pie(pagina, doc):
        pagina.saveState()
        pagina.setStrokeColor(borde)
        pagina.line(doc.leftMargin, 15 * mm, A4[0] - doc.rightMargin, 15 * mm)
        pagina.setFont("Helvetica", 8)
        pagina.setFillColor(tenue)
        pagina.drawString(doc.leftMargin, 10 * mm, f"CliniTENS  |  RAE #{atencion.pk}  |  Simulación educativa")
        pagina.drawRightString(A4[0] - doc.rightMargin, 10 * mm, f"Página {doc.page}")
        pagina.restoreState()

    caso = atencion.caso
    estudiante = atencion.estudiante
    estado = "Finalizada" if atencion.finalizada else "Borrador"
    logo = Image(str(settings.BASE_DIR / "static" / "img" / "clinitens-mark.png"), 9 * mm, 9 * mm, kind="proportional")
    cabecera = Table([[logo, [
        texto("Registro de Atención de Enfermería", titulo_estilo),
        texto(f"RAE #{atencion.pk} · {estado}", pequeno),
    ]]], colWidths=[14 * mm, documento.width - 14 * mm], hAlign="LEFT")
    cabecera.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    filas = [
        [celda("Paciente simulado", f"{caso.paciente_nombre} · {caso.paciente_codigo}"), celda("Curso y caso", f"{caso.curso} · {caso.titulo}")],
        [celda("Registrado por", estudiante.get_full_name().strip() or estudiante.get_username()), celda("Creación del registro", fecha(atencion.creada_en))],
        [celda("Último guardado", fecha(atencion.actualizada_en)), celda("Finalización", fecha(atencion.finalizada_en) if atencion.finalizada else "Pendiente")],
    ]
    datos = Table(filas, colWidths=[documento.width / 2] * 2, hAlign="LEFT")
    datos.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F5F7FB")),
        ("LINEBELOW", (0, 0), (-1, -1), .35, borde),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    documento.build([
        cabecera, Spacer(1, 3 * mm), texto("Simulación educativa · Datos ficticios", pequeno), Spacer(1, 3 * mm), datos,
        texto("Cuidados realizados", seccion), texto(atencion.cuidados or "Sin cuidados registrados."),
        texto("Observaciones", seccion), texto(atencion.observaciones or "Sin observaciones."),
    ], onFirstPage=pie, onLaterPages=pie)
    return buffer.getvalue()
