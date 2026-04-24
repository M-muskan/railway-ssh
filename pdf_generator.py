from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(details, file):
    doc = SimpleDocTemplate(file)
    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("Railway Ticket", styles['Title']))
    content.append(Spacer(1,10))

    for d in details:
        content.append(Paragraph(d, styles['Normal']))
        content.append(Spacer(1,5))

    doc.build(content)