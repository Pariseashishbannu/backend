from django.contrib import admin
from .models import Donation

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('parish', 'amount', 'method', 'purpose', 'received_at')
    list_filter = ('method', 'parish', 'received_at')
    search_fields = ('purpose', 'transaction_id', 'parish__name')
