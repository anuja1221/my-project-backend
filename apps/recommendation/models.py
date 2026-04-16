from django.db import models

class Category(models.Model):
    categories = models.CharField(max_length=150)

    class Meta:
        db_table = "user_categories"


class User_Preferences(models.Model):
    user_id = models.ForeignKey("users.User", on_delete=models.CASCADE)
    category_id = models.ForeignKey("recommendation.Category", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
