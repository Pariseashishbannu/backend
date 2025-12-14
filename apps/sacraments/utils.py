import os
from django.conf import settings
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

def generate_pdf_certificate(sacrament):
    """
    Generates a PDF certificate for the given sacrament.
    Returns the relative path to the generated file.
    """
    # Create the directory if it doesn't exist
    directory = os.path.join(settings.MEDIA_ROOT, 'certificates', str(sacrament.parish.id))
    os.makedirs(directory, exist_ok=True)

    filename = f"sacrament_{sacrament.id}_{sacrament.type}.pdf"
    file_path = os.path.join(directory, filename)

    c = canvas.Canvas(file_path, pagesize=letter)
    width, height = letter

    # Draw Border
    c.setLineWidth(5)
    c.rect(0.5*inch, 0.5*inch, width-1*inch, height-1*inch)

    # Header
    c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(width/2, height - 2*inch, "Certificate of Sacrament")

    # Subheader / Details
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2, height - 3*inch, f"This is to certify that")

    # Name
    name = str(sacrament.parishioner) if sacrament.parishioner else "Unknown"
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height - 3.8*inch, name)

    # Sacrament Type
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2, height - 5*inch, f"has received the sacrament of")
    
    sacrament_type = sacrament.get_type_display()
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height - 5.8*inch, sacrament_type)

    # Date
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2, height - 7*inch, f"on {sacrament.date}")

    # Parish
    c.setFont("Helvetica", 16)
    c.drawCentredString(width/2, height - 8*inch, f"at {sacrament.parish.name}")

    # Officiant
    if sacrament.officiant:
        c.drawCentredString(width/2, height - 9*inch, f"Officiated by {sacrament.officiant}")

    # Signature line
    c.line(width/2 - 2*inch, 1.5*inch, width/2 + 2*inch, 1.5*inch)
    c.setFont("Helvetica", 12)
    c.drawCentredString(width/2, 1.2*inch, "Signature")

    c.save()

    # Return relative path for storage in DB
    return os.path.join('certificates', str(sacrament.parish.id), filename)
