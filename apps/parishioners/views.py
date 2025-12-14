from rest_framework import viewsets
from .models import Family, Parishioner
from .serializers import FamilySerializer, ParishionerSerializer

class FamilyViewSet(viewsets.ModelViewSet):
    queryset = Family.objects.all()
    serializer_class = FamilySerializer

class ParishionerViewSet(viewsets.ModelViewSet):
    serializer_class = ParishionerSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.roles.filter(name='Bishop').exists():
            return Parishioner.objects.all().order_by('last_name')
        
        if hasattr(user, 'parish') and user.parish:
            return Parishioner.objects.filter(parish=user.parish).order_by('last_name')
            
        return Parishioner.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        if hasattr(user, 'parish') and user.parish:
            serializer.save(parish=user.parish)
        else:
            serializer.save()
