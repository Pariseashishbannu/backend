from rest_framework import serializers
from .models import Sacrament

class SacramentSerializer(serializers.ModelSerializer):
    parishioner_name = serializers.CharField(source='parishioner.first_name', read_only=True)
    officiant_name = serializers.CharField(source='officiant.username', read_only=True)
    
    class Meta:
        model = Sacrament
        fields = '__all__'
        read_only_fields = ('certificate_file', 'parish')
