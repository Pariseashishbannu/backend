from rest_framework import viewsets, permissions
from django.db.models import Q
from .models import Announcement
from .serializers import AnnouncementSerializer

class AnnouncementViewSet(viewsets.ModelViewSet):
    serializer_class = AnnouncementSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = Announcement.objects.all().order_by('-created_at')
        
        if user.is_superuser or user.roles.filter(name='Bishop').exists():
            return qs
        
        # Standard users see Diocese-wide (parish=None) AND their own parish
        if hasattr(user, 'parish') and user.parish:
            return qs.filter(Q(parish=user.parish) | Q(parish__isnull=True))
            
        # Users without parish see only global
        return qs.filter(parish__isnull=True)

    def perform_create(self, serializer):
        user = self.request.user
        parish = None
        
        # If user has parish, link it. If Bishop/Admin wants to post global, they might need a flag?
        # For simplicity: If user has parish -> link it. If not (and authorized) -> Global.
        # But wait, a Bishop might be linked to a Cathedral parish but want to post GLOBAL.
        # Let's assume for now: Bishop = Global if they choose? 
        # Actually, simpler: If user.parish, assign it. Unless user is Bishop, then maybe allow Null?
        # Let's stick to: Auto-assign parish if exists.
        
        if hasattr(user, 'parish') and user.parish:
            parish = user.parish
            
        serializer.save(author=user, parish=parish)
