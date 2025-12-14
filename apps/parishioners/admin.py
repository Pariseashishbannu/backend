from django.contrib import admin
from .models import Parishioner, Family

@admin.register(Family)
class FamilyAdmin(admin.ModelAdmin):
    list_display = ('name', 'parish')
    search_fields = ('name',)

@admin.register(Parishioner)
class ParishionerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'parish', 'dob', 'status')
    list_filter = ('parish', 'status')
    search_fields = ('first_name', 'last_name', 'email')
