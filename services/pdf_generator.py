from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter

import os

def create_pdf(company, report):

    os.makedirs("generated_reports", exist_ok=True)

    filename = f"generated_reports/{company}_audit.pdf"

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    elements = []

    # TITLE
    title = Paragraph(
        f"<b>{company} - AI Business Audit Report</b>",
        styles['Title']
    )

    elements.append(title)
    elements.append(Spacer(1, 20))

    # REPORT CONTENT
    paragraphs = report.split("\n")

    for para in paragraphs:

        para = para.strip()

        if para:

            p = Paragraph(
                para.replace("\n", "<br/>"),
                styles['BodyText']
            )

            elements.append(p)
            elements.append(Spacer(1, 12))

    doc.build(elements)

    return filename