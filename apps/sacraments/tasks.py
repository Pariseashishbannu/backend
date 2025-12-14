from celery import shared_task
from .models import Sacrament
from .utils import generate_pdf_certificate
import logging

logger = logging.getLogger(__name__)

@shared_task
def generate_certificate_task(sacrament_id):
    try:
        sacrament = Sacrament.objects.get(id=sacrament_id)
        file_path = generate_pdf_certificate(sacrament)
        
        # Update the model with the file path
        # We use update() to avoid triggering signals or save overrides if any
        Sacrament.objects.filter(id=sacrament_id).update(certificate_file=file_path)
        
        logger.info(f"Certificate generated for Sacrament {sacrament_id} at {file_path}")
        return file_path
    
    except Sacrament.DoesNotExist:
        logger.error(f"Sacrament {sacrament_id} not found.")
    except Exception as e:
        logger.error(f"Error generating certificate for Sacrament {sacrament_id}: {e}")
        raise
