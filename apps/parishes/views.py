from rest_framework import viewsets, permissions
from .models import Diocese, Deanery, Parish
from .serializers import DioceseSerializer, DeanerySerializer, ParishSerializer

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and (request.user.is_superuser or request.user.roles.filter(name='Bishop').exists())

class DioceseViewSet(viewsets.ModelViewSet):
    queryset = Diocese.objects.all()
    serializer_class = DioceseSerializer
    permission_classes = [IsAdminOrReadOnly]

class DeaneryViewSet(viewsets.ModelViewSet):
    queryset = Deanery.objects.all()
    serializer_class = DeanerySerializer
    permission_classes = [IsAdminOrReadOnly]

class ParishViewSet(viewsets.ModelViewSet):
    queryset = Parish.objects.all()
    serializer_class = ParishSerializer
    permission_classes = [IsAdminOrReadOnly]
