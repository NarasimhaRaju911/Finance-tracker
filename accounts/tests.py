from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountsAuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice",
            email="alice@example.com",
            password="StrongPassword123!",
            first_name="Alice",
        )

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, f"{reverse('accounts:login')}?next=/")

    def test_login_with_email(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"email_or_username": "alice@example.com", "password": "StrongPassword123!"},
        )
        self.assertRedirects(response, reverse("dashboard"))

    def test_duplicate_email_rejected_on_register(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "first_name": "Alice2",
                "last_name": "Test",
                "username": "alice2",
                "email": "alice@example.com",
                "password1": "StrongPassword123!",
                "password2": "StrongPassword123!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="alice2").exists())

    def test_logout_post(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("accounts:login"))
