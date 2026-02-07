from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),           
    path('dashboard/', include('dashboard.urls')),  
    path('business/', include('business.urls')),
    path('expense/', include('expense.urls')),
    path('income/', include('income.urls')),
    path('reports/', include('reports.urls')),
]
