from django.test import TestCase
from django.urls import reverse
from accounts.models import User
from .models import Board

class DashboardTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.client.login(username='testuser', password='password123')

    def test_dashboard_status_code(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_content(self):
        board = Board.objects.create(title='Test Board', owner=self.user)
        response = self.client.get(reverse('dashboard'))
        self.assertContains(response, 'Test Board')
        self.assertContains(response, 'My Boards')

    def test_dashboard_access_denied_anonymous(self):
        self.client.logout()
        response = self.client.get(reverse('dashboard'))
        self.assertNotEqual(response.status_code, 200)
        self.assertEqual(response.status_code, 302) # Should redirect to login
