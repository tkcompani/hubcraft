from django.urls import path
from .views import client_settings, designer_settings

urlpatterns = [
    path('designer/', designer_settings, name="designer_settings"),
    path('client/', client_settings, name="client_settings"),
]

