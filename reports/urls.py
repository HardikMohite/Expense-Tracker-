from django.urls import path
from . import views

urlpatterns = [
    path('summary/', views.summary_report, name='report_summary'),
    path('monthly/', views.monthly_report, name='report_monthly'),
]
