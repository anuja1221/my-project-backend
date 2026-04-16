from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.base_user import BaseUserManager



# Create your models here.

class CustomeUserManager(BaseUserManager):
    """Define a model manager for User model with phone field authentication."""
    use_in_migrations = True

    def _create_user(self, password=None, **extra_fields):
        phone = extra_fields.get("phone")
        email = extra_fields.get("email")

        if not phone and not email:
            raise ValueError("Either phone or email must be set")

        if phone:
            extra_fields["phone"] = phone.strip()
        if email:
            extra_fields["email"] = self.normalize_email(email)

        user = self.model(**extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_user(self, phone=None, password=None, **extra_fields):
        """Create and save a regular User with phone or email and password."""
        if phone is not None:
            extra_fields.setdefault("phone", phone)
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(password, **extra_fields)

    def create_superuser(self, phone=None, password=None, **extra_fields):
        if phone is not None:
            extra_fields.setdefault("phone", phone)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        if not extra_fields.get("phone") and not extra_fields.get("email"):
            raise ValueError("Superuser must have either phone or email.")

        return self._create_user(password, **extra_fields)






class User(AbstractUser):
    username = None
    phone = models.CharField(max_length=10, unique=True, null=True, blank=True)
    email = models.EmailField(null=True, blank=True, unique=True)
    first_name = models.CharField(null=True, max_length=100)
    last_name = models.CharField(null=True, max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = []

    objects = CustomeUserManager()

    def __str__(self):
        return self.email or self.phone
