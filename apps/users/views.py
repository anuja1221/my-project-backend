from .models import User
from rest_framework_simplejwt.views import TokenViewBase
from  rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers

class CustomTokenViewBase(TokenViewBase):
    """Custom token view base"""

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom token obtain pair serializer"""
    identifier = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)
    
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['email'] = user.email
        token['phone'] = user.phone
        return token
    
    def validate(self, attrs):
        identifier = (attrs.get('identifier') or "").strip()
        password = attrs.get('password')

        print("CHECK--", identifier)

        if not identifier or not password:
            raise serializers.ValidationError("Both identifier and password are required")

        if "@" in identifier:
            lookup = {"email": identifier.lower()}
        else:
            lookup = {"phone": identifier}

        try:
            user = User.objects.get(**lookup)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid email/phone or password")

        if not user.check_password(password):
            raise serializers.ValidationError("Invalid email/phone or password")

        if not user.is_active:
            raise serializers.ValidationError("User is not active")
        
        refresh = self.get_token(user)

        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": {
                "id": user.id,
                "email": user.email,
                "phone": user.phone,
            },
        }

class LoginView(CustomTokenViewBase):
    """Authenticate a user with a phone number"""
    serializer_class = CustomTokenObtainPairSerializer
