from django.db import models

# Create your models here.


class User(models.Model):
    phone = models.CharField(max_length=10)
    email = models.EmailField(default='', unique=True)
    first_name = models.CharField(null=True, max_length=100)
    last_name = models.CharField(null=True, max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone']

    def __str__(self):
        return self.phone
