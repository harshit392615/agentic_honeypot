from django.urls import path
from .views import honeypot_api

urlpatterns = [
    path("honeypot/", honeypot_api),
]
