from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Menu, Booking
from datetime import datetime


class MenuViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        # Create test menu items
        Menu.objects.create(title="Pizza", price=12.99, inventory=10)
        Menu.objects.create(title="Burger", price=8.99, inventory=15)
        
    def test_get_all_menu_items(self):
        """Test retrieving all menu items"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/restaurant/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)


class BookingViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
    def test_create_booking(self):
        """Test creating a new booking"""
        self.client.force_authenticate(user=self.user)
        data = {
            'name': 'John Doe',
            'no_of_guests': 4,
            'booking_date': '2026-02-15T18:00:00Z'
        }
        response = self.client.post('/restaurant/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(Booking.objects.get().name, 'John Doe')