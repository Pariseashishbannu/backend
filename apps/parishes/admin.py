from django.contrib import admin
from .models import Diocese, Deanery, Parish

@admin.register(Diocese)
class DioceseAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')

@admin.register(Deanery)
class DeaneryAdmin(admin.ModelAdmin):
    list_display = ('name', 'diocese')
    list_filter = ('diocese',)

@admin.register(Parish)
class ParishAdmin(admin.ModelAdmin):
    list_display = ('name', 'deanery', 'address')
    list_filter = ('deanery',)
    search_fields = ('name', 'address')
