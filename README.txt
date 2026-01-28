Little Lemon Restaurant API
============================

Project Description:
-------------------
This is a Django REST Framework API for the Little Lemon restaurant.
It provides endpoints for menu management and table bookings.

Features:
---------
- User registration and authentication
- Menu management (CRUD operations)
- Table booking system
- Token-based authentication
- MySQL database integration
- Unit tests

API Endpoints:
--------------

Authentication:
- POST /auth/users/ - User registration
  Body: {"username": "user", "password": "pass", "email": "user@example.com"}
  
- POST /auth/token/login/ - User login (get authentication token)
  Body: {"username": "user", "password": "pass"}
  Returns: {"auth_token": "your_token_here"}
  
- POST /auth/token/logout/ - User logout
  Headers: Authorization: Token <your_token>

Menu Endpoints:
- GET /restaurant/api/menu/ - List all menu items
- POST /restaurant/api/menu/ - Create menu item (Admin only)
  Body: {"title": "Pizza", "price": "12.99", "inventory": 10}
  
- GET /restaurant/api/menu/{id}/ - Get specific menu item
- PUT /restaurant/api/menu/{id}/ - Update menu item (Admin only)
- DELETE /restaurant/api/menu/{id}/ - Delete menu item (Admin only)

Booking Endpoints (Requires Authentication):
- GET /restaurant/api/bookings/ - List all bookings
- POST /restaurant/api/bookings/ - Create booking
  Body: {"name": "John Doe", "no_of_guests": 4, "booking_date": "2026-02-15T18:00:00Z"}
  
- GET /restaurant/api/bookings/{id}/ - Get specific booking
- PUT /restaurant/api/bookings/{id}/ - Update booking
- DELETE /restaurant/api/bookings/{id}/ - Delete booking

Testing with Insomnia:
----------------------
1. Register a new user:
   POST http://127.0.0.1:8000/auth/users/
   Body: {"username": "testuser", "password": "testpass123", "email": "test@example.com"}

2. Login to get token:
   POST http://127.0.0.1:8000/auth/token/login/
   Body: {"username": "testuser", "password": "testpass123"}
   Copy the auth_token from response

3. Use token in subsequent requests:
   Add Header: Authorization: Token <paste_your_token_here>

4. Test menu endpoint:
   GET http://127.0.0.1:8000/restaurant/api/menu/

5. Create a booking:
   POST http://127.0.0.1:8000/restaurant/api/bookings/
   Headers: Authorization: Token <your_token>
   Body: {"name": "John Doe", "no_of_guests": 4, "booking_date": "2026-02-15T18:00:00Z"}

Installation:
-------------
1. Install dependencies: pip install -r requirements.txt
2. Create MySQL database: CREATE DATABASE littlelemon;
3. Update database credentials in settings.py
4. Run migrations: python manage.py migrate
5. Create superuser: python manage.py createsuperuser
6. Run tests: python manage.py test
7. Start server: python manage.py runserver

Technology Stack:
-----------------
- Django 6.0.1
- Django REST Framework 3.16.1
- MySQL with PyMySQL
- Djoser for authentication
- Token-based authentication

Database: MySQL
Framework: Django REST Framework
Python Version: 3.14