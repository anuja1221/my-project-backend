from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User
from rest_framework_simplejwt.views import TokenViewBase
from  rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenViewBase(TokenViewBase):
    """Custom token view base"""

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom token obtain pair serializer"""
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['phone'] = user.phone
        return token

        
class login(CustomTokenViewBase):
    """Authenticate a user with a phone number"""
    serializer_class = CustomTokenObtainPairSerializer