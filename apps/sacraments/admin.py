from django.contrib import admin
from .models import Sacrament

@admin.register(Sacrament)
class SacramentAdmin(admin.ModelAdmin):
    list_display = ('parishioner', 'type', 'date', 'parish', 'officiant', 'certificate_file')
    list_filter = ('type', 'parish', 'date')
    search_fields = ('parishioner__first_name', 'parishioner__last_name', 'parish__name')
    readonly_fields = ('certificate_file', 'created_at')
