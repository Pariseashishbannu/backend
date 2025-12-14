from rest_framework import serializers
from .models import Family, Parishioner

class FamilySerializer(serializers.ModelSerializer):
    class Meta:
        model = Family
        fields = '__all__'

class ParishionerSerializer(serializers.ModelSerializer):
    family_name = serializers.CharField(source='family.name', read_only=True)
    
    class Meta:
        model = Parishioner
        fields = '__all__'
        read_only_fields = ('parish',)
