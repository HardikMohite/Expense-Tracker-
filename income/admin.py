from django.contrib import admin
from .models import Income


@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = ['business', 'source', 'amount', 'date']
    list_filter = ['date']
    search_fields = ['source']