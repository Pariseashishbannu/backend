from rest_framework import viewsets
from .models import Sacrament
from .serializers import SacramentSerializer
from .tasks import generate_certificate_task

class SacramentViewSet(viewsets.ModelViewSet):
    serializer_class = SacramentSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.roles.filter(name='Bishop').exists():
            return Sacrament.objects.all().order_by('-date')
        
        if hasattr(user, 'parish') and user.parish:
            return Sacrament.objects.filter(parish=user.parish).order_by('-date')
            
        return Sacrament.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        if hasattr(user, 'parish') and user.parish:
            sacrament = serializer.save(parish=user.parish, officiant=user)
        else:
            sacrament = serializer.save(officiant=user)
        
        # generate_certificate_task.delay(sacrament.id) # Commented out until Celery is fully set up
