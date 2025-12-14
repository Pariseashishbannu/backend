from django.contrib import admin
from .models import PastoralReport

@admin.register(PastoralReport)
class PastoralReportAdmin(admin.ModelAdmin):
    list_display = ('parish', 'month', 'submitted_by', 'review_status', 'submitted_at')
    list_filter = ('review_status', 'month', 'parish')
    search_fields = ('parish__name', 'comments')
    readonly_fields = ('submitted_at',)
