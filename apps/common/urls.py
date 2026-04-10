from django.urls import path
from apps.common.views import test_health, check_health_auth

urlpatterns = [
    path('health/', test_health),
    path('auth-health/', check_health_auth),
]