"""Orden de laboratorio educativa basada en el catálogo y la selección emitida."""
from collections import defaultdict
from io import BytesIO
from xml.sax.saxutils import escape

from django.conf import settings
from django.utils import timezone
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Flowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .catalogo_laboratorio import OPCIONES_SIM, catalogo_del_caso


AZUL = colors.HexColor("#2563C5")
AZUL_PROFUNDO = colors.HexColor("#163D7B")
TINTA = colors.HexColor("#212E42")
MUTED = colors.HexColor("#536379")
LINEA = colors.HexColor("#D7E0EC")


class CasillaExamen(Flowable):
    def __init__(self, seleccionada):
        super().__init__()
        self.width = self.height = 11
        self.seleccionada = seleccionada

    def draw(self):
        self.canv.setStrokeColor(AZUL)
        self.canv.setLineWidth(0.8)
        self.canv.roundRect(0.5, 0.5, 10, 10, 1)
        if self.seleccionada:
            self.canv.setLineWidth(1.7)
            self.canv.lines([(2.5, 5.5, 4.5, 3.2), (4.5, 3.2, 8.8, 8.8)])


def opciones_por_muestra(orden):
    opciones = catalogo_del_caso(orden.caso)
    elegidos = {}
    for examen in orden.examenes:
        identificador = str(examen.get("id") or (examen.get("examen"), examen.get("muestra"), examen.get("tubo")))
        elegidos[identificador] = examen
    opciones.update(elegidos)
    grupos = defaultdict(list)
    paneles = {str(examen["id"]) for examen in OPCIONES_SIM}
    opciones_educativas = []
    for identificador, examen in opciones.items():
        if identificador in paneles:
            opciones_educativas.append((examen, identificador in elegidos))
            continue
        muestra = examen.get("muestra") or "Muestra sin especificar"
        grupos[muestra].append((examen, identificador in elegidos))
    if opciones_educativas:
        grupos["Paneles educativos"].extend(opciones_educativas)
    return grupos


def generar_orden_laboratorio(orden, operador):
    archivo = BytesIO()
    documento = SimpleDocTemplate(
        archivo, pagesize=A4, leftMargin=38, rightMargin=38,
        topMargin=104, bottomMargin=42, title=f"Orden de laboratorio {orden.codigo}",
    )
    ancho = documento.width - 12
    estilos = getSampleStyleSheet()
    estilos.add(ParagraphStyle(name="CampoLab", fontName="Helvetica", fontSize=10, leading=14, textColor=TINTA))
    estilos.add(ParagraphStyle(name="DetalleLab", fontName="Helvetica", fontSize=9.5, leading=13, textColor=TINTA))
    estilos.add(ParagraphStyle(name="SeccionLab", fontName="Helvetica-Bold", textColor=AZUL_PROFUNDO, fontSize=12, leading=16, spaceAfter=7))
    estilos.add(ParagraphStyle(name="GrupoLab", fontName="Helvetica-Bold", textColor=colors.white, fontSize=10, leading=13))

    def campo(etiqueta, valor):
        texto = escape(str(valor if valor not in (None, "") else "—"))
        return Paragraph(f'<font color="#536379" size="8">{etiqueta}</font><br/>{texto}', estilos["CampoLab"])

    paciente = orden.caso
    identidad = Table([
        [campo("Nombres y apellidos", paciente.paciente_nombre), campo("Fecha de emisión", timezone.localtime(orden.emitida_en).strftime("%d/%m/%Y %H:%M"))],
        [campo("Identificación SIM", paciente.paciente_codigo), campo("Edad", f"{paciente.paciente_edad} años" if paciente.paciente_edad is not None else None)],
        [campo("Operador de simulación", operador), campo("Prioridad", orden.get_prioridad_display())],
        [campo("Folio de orden", orden.codigo), campo("Exámenes solicitados", len(orden.examenes))],
    ], colWidths=[ancho * .58, ancho * .42])
    identidad.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), .55, LINEA),
    ]))
    contenido = [
        Paragraph("Datos del paciente", estilos["SeccionLab"]),
        identidad,
        Spacer(1, 12),
        Paragraph("Exámenes de laboratorio", estilos["SeccionLab"]),
    ]
    for muestra, opciones in opciones_por_muestra(orden).items():
        filas = [[Paragraph(escape(muestra), estilos["GrupoLab"]), "", "", ""]]
        for inicio in range(0, len(opciones), 2):
            fila = []
            for examen, seleccionado in opciones[inicio:inicio + 2]:
                nombre = escape(examen["examen"])
                if seleccionado:
                    nombre = f"<b>{nombre}</b>"
                    if examen.get("tubo"):
                        nombre += f'<br/><font color="#536379" size="8">{escape(examen["tubo"])}</font>'
                fila.extend([CasillaExamen(seleccionado), Paragraph(nombre, estilos["DetalleLab"])])
            fila.extend([""] * (4 - len(fila)))
            filas.append(fila)
        tabla = Table(filas, colWidths=[19, ancho / 2 - 19] * 2, repeatRows=1)
        tabla.setStyle(TableStyle([
            ("SPAN", (0, 0), (-1, 0)),
            ("BACKGROUND", (0, 0), (-1, 0), AZUL_PROFUNDO),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LINEBELOW", (0, 1), (-1, -1), .35, LINEA),
        ]))
        contenido.extend([tabla, Spacer(1, 8)])

    tubos = dict.fromkeys((examen.get("tubo"), examen.get("muestra")) for examen in orden.examenes if examen.get("tubo"))
    if tubos:
        contenido.append(Paragraph("Orden de los tubos", estilos["SeccionLab"]))
        for posicion, (tubo, muestra) in enumerate(tubos, 1):
            contenido.append(Paragraph(f"{posicion}. {escape(tubo)} · {escape(muestra or '')}", estilos["DetalleLab"]))
    contenido.extend([
        Spacer(1, 12),
        Paragraph("Observaciones", estilos["SeccionLab"]),
        Paragraph(escape(orden.observaciones or "Sin observaciones").replace("\n", "<br/>"), estilos["DetalleLab"]),
    ])

    def membrete(papel, doc):
        ancho_pagina, alto = A4
        izquierda = doc.leftMargin + 6
        derecha = ancho_pagina - doc.rightMargin - 6
        papel.setFillColor(AZUL)
        papel.rect(0, alto - 6, ancho_pagina, 6, fill=1, stroke=0)
        papel.drawImage(str(settings.BASE_DIR / "static" / "img" / "clinitens-mark.png"),
                        izquierda, alto - 75, 46, 46, mask="auto", preserveAspectRatio=True)
        papel.setFillColor(AZUL_PROFUNDO)
        papel.setFont("Helvetica-Bold", 24)
        papel.drawString(izquierda + 54, alto - 49, "CliniTENS")
        papel.setFont("Helvetica", 10)
        papel.drawString(izquierda + 54, alto - 65, "Laboratorio Clínico")
        papel.setFont("Helvetica-Bold", 15)
        papel.drawRightString(derecha, alto - 46, "ORDEN DE EXÁMENES")
        papel.setFillColor(MUTED)
        papel.setFont("Helvetica", 9)
        papel.drawRightString(derecha, alto - 63, "Solicitud de laboratorio")
        papel.setStrokeColor(AZUL)
        papel.setLineWidth(.9)
        papel.line(izquierda, alto - 88, derecha, alto - 88)
        papel.line(izquierda, 31, derecha, 31)
        papel.setFillColor(AZUL_PROFUNDO)
        papel.setFont("Helvetica-Bold", 8)
        papel.drawString(izquierda, 18, "SIMULACIÓN EDUCATIVA · SIN VALIDEZ CLÍNICA")
        papel.drawRightString(derecha, 18, f"Página {doc.page}")

    documento.build(contenido, onFirstPage=membrete, onLaterPages=membrete)
    return archivo.getvalue()
