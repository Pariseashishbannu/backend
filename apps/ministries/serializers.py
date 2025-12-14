from rest_framework import serializers
from .models import Ministry
from apps.parishioners.models import Parishioner

class MinistrySerializer(serializers.ModelSerializer):
    member_count = serializers.IntegerField(source='members.count', read_only=True)
    
    class Meta:
        model = Ministry
        fields = '__all__'
        read_only_fields = ('parish', 'members') # Members managed via action or separate endpoint?

class AddMemberSerializer(serializers.Serializer):
    parishioner_id = serializers.IntegerField()
