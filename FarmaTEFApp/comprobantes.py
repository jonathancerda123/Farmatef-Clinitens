from io import BytesIO
from xml.sax.saxutils import escape

from django.conf import settings
from django.utils import timezone
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.barcode.code128 import Code128
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.platypus import HRFlowable, Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def comprobante_dispensacion(dispensacion, *, vista_previa=False):
    buffer = BytesIO()
    width = 68 * mm
    normal = ParagraphStyle(
        "Ticket", fontName="Helvetica", fontSize=7, leading=9,
        spaceAfter=2, textColor=colors.black,
    )
    centered = ParagraphStyle("Centro", parent=normal, alignment=TA_CENTER)
    brand = ParagraphStyle(
        "Marca", parent=centered, fontName="Helvetica-Bold", fontSize=11, leading=14,
    )
    strong = ParagraphStyle("Destacado", parent=centered, fontName="Helvetica-Bold")
    right = ParagraphStyle("Cantidad", parent=normal, alignment=TA_RIGHT)
    heading = ParagraphStyle("Sección", parent=normal, fontName="Helvetica-Bold")

    def text(value, style=normal):
        return Paragraph(escape(str(value)), style)

    def rule():
        return HRFlowable(width="100%", thickness=.5, color=colors.black, dash=[2, 2], spaceBefore=4, spaceAfter=4)

    def fields(pairs):
        result = Table([[text(label), text(value or "-", right)] for label, value in pairs],
                       colWidths=[28 * mm, width - 28 * mm])
        result.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ]))
        return result

    def username(user):
        return (user.get_full_name() or user.get_username()) if user else "-"

    receta = dispensacion.receta
    fecha = timezone.localtime(dispensacion.entregado_en).strftime("%d/%m/%Y  %H:%M")
    rows = [[text("MEDICAMENTOS DISPENSADOS", heading)]]
    total = 0
    for uso in dispensacion.lotes_usados.all():
        medicamento = uso.linea.medicamento
        producto = " · ".join(filter(None, (
            medicamento.nombre, medicamento.concentracion, medicamento.forma_farmaceutica,
        )))
        detail = Paragraph(
            '<b>' + escape(producto) + '</b><br/>Cantidad entregada: '
            + str(uso.unidades) + '<br/><font size="6">Lote: '
            + escape(str(uso.lote.numero_lote)) + " · Vence: "
            + uso.lote.vence_el.strftime("%d/%m/%Y") + "</font>",
            normal,
        )
        rows.append([detail])
        total += uso.unidades
    table = Table(rows, colWidths=[width], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    folio = f"FT-{dispensacion.pk:08d}"
    document_number = "PREVIEW" if vista_previa else folio
    mark = Image(str(settings.BASE_DIR / "static" / "img" / "farmatef-mark.png"),
                 width=18 * mm, height=18 * mm, mask="auto")
    mark.hAlign = "CENTER"
    badge = Table([[text("VISTA PREVIA" if vista_previa else "DISPENSACIÓN SIMULADA", strong)]], colWidths=[width])
    badge.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .7, colors.black)]))
    barcode = Code128(document_number, barHeight=16 * mm, barWidth=.34 * mm)
    barcode.hAlign = "CENTER"
    qr = QrCodeWidget(document_number)
    x0, y0, x1, y1 = qr.getBounds()
    size = 27 * mm
    qr_drawing = Drawing(size, size, transform=[size/(x1-x0), 0, 0, size/(y1-y0), -x0, -y0])
    qr_drawing.add(qr)
    qr_drawing.hAlign = "CENTER"
    story = [
        mark,
        Spacer(1, 5 * mm),
        text("FARMATEF", brand),
        text("Simulación educativa · Técnico en Farmacia", centered),
        text("Boleta de dispensación" + (" (vista previa)" if vista_previa else ""), strong),
        rule(),
        fields([
            ("Fecha y hora", fecha), ("Documento", document_number),
            ("Receta", receta.numero),
            ("Estudiante", username(getattr(dispensacion, "entregado_por", None))),
            ("Docente", username(getattr(receta, "creado_por", None))),
        ]),
        rule(),
        text("PACIENTE FICTICIO", heading),
        fields([("Nombre", receta.persona_ficticia), ("RUT", "-"), ("Edad / Sexo", "- / -"), ("Diagnóstico", "-")]),
        rule(),
        table,
        rule(),
        fields([("Total de unidades", total), ("Observaciones", "-")]),
        KeepTogether([
            badge, Spacer(1, 2 * mm),
            fields([("Autorizado por", "-")]), rule(),
            barcode, text(document_number, brand), qr_drawing,
            Spacer(1, 2 * mm),
            text("Documento generado por FarmaTEF", centered),
            text("Simulación educativa · sin validez comercial", centered),
        ]),
    ]
    # Ajustar el papel al contenido y permitir continuación en entregas extensas.
    measured = [child for item in story for child in getattr(item, "_content", [item])]
    height = sum(item.wrap(width, 10000)[1] + item.getSpaceBefore() + item.getSpaceAfter() for item in measured)
    page_height = min(280 * mm, max(150 * mm, height + 25 * mm))
    document = SimpleDocTemplate(
        buffer, pagesize=(80 * mm, page_height), leftMargin=6 * mm, rightMargin=6 * mm,
        topMargin=7 * mm, bottomMargin=10 * mm,
        title=f"Comprobante de dispensación simulada {folio}", author="FarmaTEF",
    )

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 6)
        canvas.drawCentredString(40 * mm, 4 * mm, f"{folio} · Página {doc.page}")
        canvas.restoreState()

    document.build(story, onFirstPage=footer, onLaterPages=footer)
    buffer.seek(0)
    return buffer
