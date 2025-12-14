from rest_framework import viewsets, permissions
from .models import Donation
from .serializers import DonationSerializer

class DonationViewSet(viewsets.ModelViewSet):
    serializer_class = DonationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.roles.filter(name='Bishop').exists():
            return Donation.objects.all().order_by('-received_at')
        
        if hasattr(user, 'parish') and user.parish:
            return Donation.objects.filter(parish=user.parish).order_by('-received_at')
            
        return Donation.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        if hasattr(user, 'parish') and user.parish:
            serializer.save(parish=user.parish)
        else:
            serializer.save()
