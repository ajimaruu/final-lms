from django.test import TestCase, Client
from .models import User, Course, Category

class LMSApiTests(TestCase):
    def setUp(self):
        """Setup awal sebelum test dijalankan. Kita buat 1 user dummy."""
        self.client = Client()
        self.student = User.objects.create_user(
            username='student_test', 
            password='testpassword123', 
            email='student@test.com', 
            role='student'
        )

    def test_login_success(self):
        """Test apakah login berhasil dan mengembalikan access_token"""
        response = self.client.post(
            '/api/auth/login', 
            data={"username": "student_test", "password": "testpassword123"}, 
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('access_token', response.json())

    def test_login_failed(self):
        """Test apakah login gagal jika password salah"""
        response = self.client.post(
            '/api/auth/login', 
            data={"username": "student_test", "password": "salahpassword"}, 
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 401)

    def test_get_public_courses(self):
        """Test apakah endpoint list course bisa diakses publik (tanpa token)"""
        response = self.client.get('/api/courses')
        self.assertEqual(response.status_code, 200)