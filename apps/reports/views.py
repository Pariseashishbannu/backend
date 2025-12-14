from rest_framework import viewsets, permissions
from .models import PastoralReport
from .serializers import PastoralReportSerializer

class PastoralReportViewSet(viewsets.ModelViewSet):
    serializer_class = PastoralReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # If user is Bishop or Admin, see all reports
        if user.is_superuser or user.roles.filter(name='Bishop').exists():
            return PastoralReport.objects.all().order_by('-month')
        
        # Otherwise, only see reports from their own parish
        if hasattr(user, 'parish') and user.parish:
            return PastoralReport.objects.filter(parish=user.parish).order_by('-month')
        
        return PastoralReport.objects.none()

    def perform_create(self, serializer):
        # Auto-assign parish and submitter
        user = self.request.user
        if hasattr(user, 'parish') and user.parish:
            serializer.save(submitted_by=user, parish=user.parish)
        else:
            # Fallback or error if user has no parish (should handle gracefully)
            serializer.save(submitted_by=user)
