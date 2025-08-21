# ...existing code...
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.contrib.auth.models import User
from .models import Book

class BookAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user', password='pass')
        self.admin = User.objects.create_superuser(username='admin', password='adminpass')
        self.client = APIClient()
        self.book = Book.objects.create(title='Test Book', author='Author', published_date='2020-01-01')

    def test_get_books(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_single_book(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-detail', args=[self.book.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_book(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-list')
        data = {'title': 'New Book', 'author': 'New Author', 'published_date': '2021-01-01'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_book(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-detail', args=[self.book.id])
        data = {'title': 'Updated Book', 'author': 'Author', 'published_date': '2020-01-01'}
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_book_unauth(self):
        url = reverse('v1:book-detail', args=[self.book.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_delete_book_non_admin(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-detail', args=[self.book.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_book_admin(self):
        self.client.force_authenticate(user=self.admin)
        url = reverse('v1:book-detail', args=[self.book.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_throttling(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-list')
        for _ in range(5):
            self.client.get(url)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_versioning_url(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('v1:book-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_versioning_query(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-list') + '?version=1'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_versioning_header(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-list')
        response = self.client.get(url, HTTP_X_API_VERSION='1')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
