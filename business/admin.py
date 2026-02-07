from django.contrib import admin
from .models import Business


@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ['business_name', 'owner_name', 'business_type', 'contact_number']
    search_fields = ['business_name', 'owner_name']
    list_filter = ['business_type', 'created_at']
    readonly_fields = ['created_at']