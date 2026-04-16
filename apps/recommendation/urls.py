from django.urls import path
from .views import ListCategories, RecommendationList

urlpatterns = [
    path("categories", ListCategories.as_view()),
    path("recommendations", RecommendationList.as_view()),
]
