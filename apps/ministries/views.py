from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Ministry
from .serializers import MinistrySerializer, AddMemberSerializer
from apps.parishioners.models import Parishioner

class MinistryViewSet(viewsets.ModelViewSet):
    serializer_class = MinistrySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return Ministry.objects.all()
        # Filter by user's parish
        if hasattr(user, 'parish') and user.parish:
            return Ministry.objects.filter(parish=user.parish)
        return Ministry.objects.none()

    def perform_create(self, serializer):
        if hasattr(self.request.user, 'parish') and self.request.user.parish:
            serializer.save(parish=self.request.user.parish)
        else:
            # Handle case where user has no parish (e.g. Admin creating for a parish? 
            # For simplicity, require parish link or handle admin logic separately if needed)
            pass 

    @action(detail=True, methods=['post'])
    def add_member(self, request, pk=None):
        ministry = self.get_object()
        parishioner_id = request.data.get('parishioner_id')
        if not parishioner_id:
            return Response({'error': 'parishioner_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        parishioner = get_object_or_404(Parishioner, pk=parishioner_id)
        
        # Verify parishioner belongs to same parish
        if parishioner.parish != ministry.parish:
            return Response({'error': 'Parishioner belongs to different parish'}, status=status.HTTP_400_BAD_REQUEST)
            
        ministry.members.add(parishioner)
        return Response({'status': 'Member added'})
