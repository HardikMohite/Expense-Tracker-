from django.urls import path
from .views import business_list, business_add

urlpatterns = [
    path('', business_list, name='business_list'),
    path('add/', business_add, name='business_add'),
]