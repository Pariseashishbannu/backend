from rest_framework import serializers
from .models import PastoralReport

class PastoralReportSerializer(serializers.ModelSerializer):
    parish_name = serializers.CharField(source='parish.name', read_only=True)
    submitted_by_name = serializers.CharField(source='submitted_by.username', read_only=True)

    class Meta:
        model = PastoralReport
        fields = '__all__'
        read_only_fields = ('parish', 'submitted_by', 'submitted_at', 'review_status')
