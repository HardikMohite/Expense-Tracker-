from django.contrib import admin
from .models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['date', 'category', 'amount', 'business', 'description']
    list_filter = ['date', 'category', 'business']
    search_fields = ['category', 'description']
    date_hierarchy = 'date'