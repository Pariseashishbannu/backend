from rest_framework import serializers
from .models import Donation

class DonationSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source='donor.first_name', read_only=True)
    
    class Meta:
        model = Donation
        fields = '__all__'
        read_only_fields = ('parish', 'received_at')
