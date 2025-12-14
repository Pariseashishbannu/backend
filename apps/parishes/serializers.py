from rest_framework import serializers
from .models import Diocese, Deanery, Parish

class DioceseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diocese
        fields = '__all__'

class DeanerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Deanery
        fields = '__all__'

class ParishSerializer(serializers.ModelSerializer):
    deanery_name = serializers.CharField(source='deanery.name', read_only=True)
    
    class Meta:
        model = Parish
        fields = '__all__'
