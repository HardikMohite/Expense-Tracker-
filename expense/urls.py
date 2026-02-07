from django.urls import path
from .views import expense_list, expense_add

urlpatterns = [
    path('', expense_list, name='expense_list'),
    path('add/', expense_add, name='expense_add'),
]