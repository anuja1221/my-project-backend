from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient


class LoginViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.User = get_user_model()
        self.password = "TestPass123!"

    def test_login_accepts_email_identifier(self):
        user = self.User.objects.create_user(
            email="emailuser@example.com",
            password=self.password,
        )

        response = self.client.post(
            "/api/v1/login",
            {"identifier": "emailuser@example.com", "password": self.password},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)
        self.assertEqual(response.data["user"]["id"], user.id)

    def test_login_accepts_post_with_phone(self):
        user = self.User.objects.create_user(
            phone="8210449862",
            password=self.password,
        )
        response = self.client.post(
            "/api/v1/login",
            {"identifier": "8210449862", "password": self.password},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["user"]["phone"], "8210449862")
        self.assertEqual(response.data["user"]["id"], user.id)

    def test_login_rejects_invalid_identifier(self):
        response = self.client.post(
            "/api/v1/login",
            {"identifier": "unknown@example.com", "password": self.password},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
