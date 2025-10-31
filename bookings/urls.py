from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('book/', views.booking_page, name='booking_page'),
    path('success/', views.booking_success, name='booking_success'),
    path('book/<int:ground_id>/', views.create_booking, name='create_booking'),
    path('<int:ground_id>/', views.booking_page, name='book_ground'),
    path('grounds/', views.grounds_list, name='grounds_list'),
]
