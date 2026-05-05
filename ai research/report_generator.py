from docx import Document
from docx.shared import Pt, RGBColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import textwrap

def create_docx(text, topic="Research Report"):
    doc = Document()

  
    title = doc.add_heading("AI Research Report", 0)
    title.runs[0].font.color.rgb = RGBColor(15, 52, 96)

  
    doc.add_heading(topic, level=1)

   
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("##") or line.startswith("#"):
            heading_text = line.replace("#", "").strip()
            doc.add_heading(heading_text, level=2)
        elif line.startswith("•") or line.startswith("-"):
            p = doc.add_paragraph(style="List Bullet")
            p.add_run(line.replace("•", "").replace("-", "").strip())
        else:
            doc.add_paragraph(line)

    file_name = "report.docx"
    doc.save(file_name)
    return file_name


def create_pdf(text, topic="Research Report"):
    file_name = "report.pdf"
    c = canvas.Canvas(file_name, pagesize=letter)

    width, height = letter
    y = height - 50

    
    c.setFont("Helvetica-Bold", 18)
    c.setFillColorRGB(0.06, 0.2, 0.38)
    c.drawString(40, y, "AI Research Report")
    y -= 30

    # Topic
    c.setFont("Helvetica-Bold", 13)
    c.setFillColorRGB(0.1, 0.1, 0.1)
    c.drawString(40, y, topic)
    y -= 25

    # Divider
    c.setStrokeColorRGB(0.8, 0.8, 0.8)
    c.line(40, y, width - 40, y)
    y -= 20

    # Content
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            y -= 8
            continue

        # Headings
        if line.startswith("##") or line.startswith("#"):
            heading_text = line.replace("#", "").strip()
            c.setFont("Helvetica-Bold", 12)
            c.setFillColorRGB(0.06, 0.2, 0.38)
            y -= 10
            if y < 50:
                c.showPage()
                y = height - 50
            c.drawString(40, y, heading_text)
            y -= 18

        # Bullets
        elif line.startswith("•") or line.startswith("-"):
            c.setFont("Helvetica", 10)
            c.setFillColorRGB(0.2, 0.2, 0.2)
            bullet_text = "• " + line.replace("•", "").replace("-", "").strip()
            wrapped = textwrap.wrap(bullet_text, width=85)
            for w in wrapped:
                if y < 50:
                    c.showPage()
                    y = height - 50
                c.drawString(50, y, w)
                y -= 15

        # Normal text
        else:
            c.setFont("Helvetica", 10)
            c.setFillColorRGB(0.2, 0.2, 0.2)
            wrapped = textwrap.wrap(line, width=90)
            for w in wrapped:
                if y < 50:
                    c.showPage()
                    y = height - 50
                c.drawString(40, y, w)
                y -= 15

    c.save()
    return file_name