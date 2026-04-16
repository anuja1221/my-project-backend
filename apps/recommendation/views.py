from django.contrib.auth import get_user_model
from .models import Category
from .models import User_Preferences
from .serializer import CategorySerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status


User = get_user_model()


class ListCategories(APIView):

    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)


class RecommendationList(APIView):
    def _resolve_user(self, request):
        if request.user and request.user.is_authenticated:
            return request.user
        return User.objects.order_by("-id").first()

    def get(self, request):
        user = self._resolve_user(request)
        if not user:
            return Response([])

        preferences = (
            User_Preferences.objects.select_related("category_id")
            .filter(user_id=user)
            .order_by("-id")
        )

        data = [
            {
                "id": preference.id,
                "category": preference.category_id.categories,
            }
            for preference in preferences
        ]
        return Response(data)

    def post(self, request):
        user = self._resolve_user(request)
        if not user:
            return Response(
                {"detail": "No user available to create recommendation."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        category_id = request.data.get("category_id")
        if not category_id:
            return Response(
                {"detail": "category_id is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return Response(
                {"detail": "Category not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        preference = User_Preferences.objects.create(user_id=user, category_id=category)
        return Response(
            {
                "id": preference.id,
                "category": category.categories,
            },
            status=status.HTTP_201_CREATED,
        )
