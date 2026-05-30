from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

# ---------------------------------
# PDF GENERATOR
# ---------------------------------

def generate_pdf_report(data):

    pdf_file = "reports/grc_report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    elements = []

    # ---------------------------------
    # TITLE
    # ---------------------------------

    title = Paragraph(
        "PrivoraX Enterprise GRC Report",
        styles['Title']
    )

    elements.append(title)

    elements.append(Spacer(1, 20))

    # ---------------------------------
    # REPORT CONTENT
    # ---------------------------------

    for item in data:

        paragraph = Paragraph(
            item,
            styles['BodyText']
        )

        elements.append(paragraph)

        elements.append(Spacer(1, 10))

    # ---------------------------------
    # BUILD PDF
    # ---------------------------------

    doc.build(elements)

    return pdf_file