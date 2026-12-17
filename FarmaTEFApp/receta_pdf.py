from io import BytesIO
from xml.sax.saxutils import escape

from django.conf import settings
from django.utils import timezone
from reportlab.lib import colors
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Flowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


JADE = colors.HexColor("#008568")
JADE_OSCURO = colors.HexColor("#00503F")
TINTA = colors.HexColor("#212E42")
SECUNDARIO = colors.HexColor("#536379")
LINEA = colors.HexColor("#C7DCD4")
MEDICO_FICTICIO = "Dra. Emilia Robles Arancibia"


class TimbreYFirma(Flowable):
    def __init__(self, *, desplazado):
        super().__init__()
        self.width = 300
        self.height = 104
        self.desplazado = desplazado

    def draw(self):
        papel = self.canv
        papel.saveState()
        papel.translate(226, 73 if self.desplazado else 50)
        papel.rotate(-12 if self.desplazado else 0)
        papel.setStrokeColor(JADE)
        papel.setFillColor(JADE_OSCURO)
        papel.roundRect(-58, -19, 116, 38, 4)
        papel.setFont("Helvetica-Bold", 9)
        papel.drawCentredString(0, 3, "CLÍNICA FARMATEF")
        papel.setFont("Helvetica", 8)
        papel.drawCentredString(0, -10, "Timbre de práctica")
        papel.restoreState()

        papel.setStrokeColor(colors.HexColor("#163b7c"))
        papel.setLineWidth(1.5)
        x = 106 if self.desplazado else 226
        firma = papel.beginPath()
        firma.moveTo(x - 31, 38)
        firma.curveTo(x - 14, 38, x + 5, 79, x - 11, 60)
        firma.curveTo(x - 19, 51, x - 21, 33, x - 8, 39)
        firma.curveTo(x + 5, 47, x + 8, 58, x + 12, 46)
        firma.curveTo(x + 15, 39, x + 23, 48, x + 36, 49)
        papel.drawPath(firma)
        papel.setStrokeColor(LINEA)
        papel.setLineWidth(0.6)
        papel.line(x - 58, 25, x + 58, 25)
        papel.setFillColor(SECUNDARIO)
        papel.setFont("Helvetica", 8)
        papel.drawCentredString(x, 12, MEDICO_FICTICIO)


def receta_pdf(receta):
    archivo = BytesIO()
    documento = SimpleDocTemplate(
        archivo, pagesize=A5, leftMargin=42, rightMargin=42,
        topMargin=111, bottomMargin=53, title="Receta de práctica | Clínica FarmaTEF",
    )
    estilos = getSampleStyleSheet()
    estilos.add(ParagraphStyle(
        name="CampoReceta", fontName="Helvetica", fontSize=10, leading=14, textColor=TINTA,
    ))
    estilos["Heading2"].textColor = JADE_OSCURO
    estilos["BodyText"].textColor = TINTA
    estilos["Normal"].textColor = SECUNDARIO
    ancho = documento.width - 12
    motivo = receta.motivo_rechazo_esperado
    paciente = "&nbsp;" if motivo == "INFORMACION_INCOMPLETA" else escape(receta.persona_ficticia)
    emision = timezone.localtime(receta.creado_en).date()
    if motivo == "VENCIDA":
        emision = min(emision, receta.vence_el)
    campos = Table(
        [
            [Paragraph(f"<b>Paciente ficticio</b><br/>{paciente}", estilos["CampoReceta"]),
             Paragraph(f"<b>Folio</b><br/>{escape(receta.numero)}", estilos["CampoReceta"])],
            [Paragraph(f"<b>Fecha de emisión</b><br/>{emision:%d/%m/%Y}", estilos["CampoReceta"]),
             Paragraph(f"<b>Válida hasta</b><br/>{receta.vence_el:%d/%m/%Y}", estilos["CampoReceta"])],
        ],
        colWidths=[ancho * 0.56, ancho * 0.44],
        style=TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("LINEBELOW", (0, 0), (-1, -1), 0.6, LINEA),
        ]),
    )
    contenido = [
        campos,
        Spacer(1, 15),
        Paragraph('<font size="22">Rx</font> &nbsp; Medicamentos prescritos', estilos["Heading2"]),
        Spacer(1, 5),
    ]
    for numero, linea in enumerate(receta.lineas.all(), 1):
        medicamento = linea.medicamento
        presentacion = " · ".join(filter(None, (medicamento.concentracion, medicamento.forma_farmaceutica)))
        detalle = [
            Paragraph(f"<b>{numero}. {escape(medicamento.nombre)}</b>", estilos["BodyText"]),
            Paragraph(f"{escape(presentacion)}{' · ' if presentacion else ''}{linea.unidades} unidades", estilos["Normal"]),
        ]
        if motivo == "DATOS_INCONSISTENTES" and numero == 1:
            detalle.append(Paragraph(f"<b>Cantidad total prescrita:</b> {linea.unidades + 1} unidades", estilos["BodyText"]))
        if linea.dosis:
            detalle.append(Paragraph(f"<b>Dosis simulada</b> {escape(linea.dosis)}", estilos["BodyText"]))
        if linea.indicaciones:
            detalle.append(Paragraph(escape(linea.indicaciones), estilos["BodyText"]))
        detalle.append(Spacer(1, 10))
        contenido.append(KeepTogether(detalle))
    desplazado = receta.sospecha_falsificacion or motivo in receta.MOTIVOS_FALSIFICACION
    contenido.append(TimbreYFirma(desplazado=desplazado))

    def membrete(papel, doc):
        ancho_pagina, alto = A5
        izquierda = doc.leftMargin + 6
        derecha = ancho_pagina - doc.rightMargin - 6
        papel.setFillColor(JADE)
        papel.rect(0, alto - 6, ancho_pagina, 6, stroke=0, fill=1)
        papel.drawImage(
            str(settings.BASE_DIR / "static" / "img" / "farmatef-mark.png"),
            derecha - 50, alto - 81, 50, 50, preserveAspectRatio=True, mask="auto",
        )
        papel.setFillColor(JADE_OSCURO)
        papel.setFont("Helvetica-Bold", 22)
        papel.drawString(izquierda, alto - 54, "Clínica FarmaTEF")
        papel.setFillColor(SECUNDARIO)
        papel.setFont("Helvetica", 11)
        papel.drawString(izquierda, alto - 72, MEDICO_FICTICIO + " · Médica ficticia")
        papel.setStrokeColor(JADE)
        papel.setLineWidth(0.9)
        papel.line(izquierda, alto - 93, derecha, alto - 93)
        papel.line(izquierda, 41, derecha, 41)
        papel.setFillColor(JADE_OSCURO)
        papel.setFont("Helvetica-Bold", 8)
        papel.drawString(izquierda, 25, "SIMULACIÓN EDUCATIVA · SIN VALIDEZ CLÍNICA")
        papel.drawRightString(derecha, 25, str(doc.page))

    documento.build(contenido, onFirstPage=membrete, onLaterPages=membrete)
    archivo.seek(0)
    return archivo
