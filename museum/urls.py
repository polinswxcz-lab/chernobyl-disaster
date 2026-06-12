from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('accident/', views.accident, name='accident'),
    path('nature/', views.nature, name='nature'),
    path('myths/', views.myths, name='myths'),
]