from io import BytesIO

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

NAVY = HexColor("#15354f")
PALE_NAVY = HexColor("#2d4d69")
LINE = HexColor("#e5e5e5")
INSTRUCTOR = "Course Instructor"  # change to the real name


def build_certificate_pdf(certificate):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=landscape(A4))

    def text(value, x, y, size=11, font="Helvetica", color=black, max_width=540):
        while size > 7 and stringWidth(value, font, size) > max_width:
            size -= 1
        pdf.setFont(font, size)
        pdf.setFillColor(color)
        pdf.drawCentredString(x, y, value)

    def rule(x1, x2, y):
        pdf.setStrokeColor(LINE)
        pdf.setLineWidth(2)
        pdf.line(x1, y, x2, y)

    # Left panel with graphic
    pdf.setFillColor(NAVY)
    pdf.rect(0, 0, 154, 595, fill=1, stroke=0)
    text("</>", 77, 150, 80, "Courier-Bold", PALE_NAVY, 150)

    # Slim QR code, directly on the panel
    qr = QrCodeWidget(certificate.code, barFillColor=white, barBorder=0,
                      qrVersion=5, barLevel="M")
    x1, y1, x2, y2 = qr.getBounds()
    drawing = Drawing(73, 73,
                      transform=[73 / (x2 - x1), 0, 0, 73 / (y2 - y1), 0, 0])
    drawing.add(qr)
    renderPDF.draw(drawing, pdf, 40.5, 487)

    # Header
    text("Python Adaptive Learning", 485, 544, 12)
    text("Learn Python at your own pace", 485, 528, 12, color=NAVY)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(2)
    pdf.circle(762, 537, 25)
    text("Py", 762, 530, 22, "Times-Bold", NAVY)

    # Main text
    text("PYTHON PROGRAMMING CERTIFICATE", 485, 465, 29, "Times-Bold", NAVY)
    rule(213, 759, 453)
    text("This is presented to", 485, 399, 15, color=NAVY)
    text(certificate.user.username, 490, 347, 38, "Times-Bold")
    text("In honor of successful completion of", 485, 300, 15, color=NAVY)
    text(certificate.topic.title.upper(), 485, 268, 23, "Times-Bold")
    rule(383, 588, 253)
    text("An adaptive online course in Python programming,", 495, 230)
    text("with lessons and quizzes at the student's own pace.", 495, 213)

    # Three detail columns
    columns = [
        (315, certificate.issued_at.strftime("%d/%m/%Y"), "Issuing Date"),
        (481, str(len(certificate.topic.lessons)), "Lessons Completed"),
        (670, certificate.topic.level.title(), "Level"),
    ]
    for x, value, label in columns:
        text(value, x, 158, 12, "Helvetica-Bold", max_width=150)
        text(label, x, 138, 12)

    # Signature and certificate ID
    rule(293, 475, 57)
    text(INSTRUCTOR, 384, 40, 12)
    text(certificate.code, 600, 62, 10, max_width=200)
    text("Certificate ID Code", 600, 40, 12)

    pdf.save()
    buffer.seek(0)
    return buffer