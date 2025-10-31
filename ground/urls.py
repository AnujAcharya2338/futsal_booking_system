from django.urls import path
from . import views

app_name = 'ground'


urlpatterns = [
    path('', views.ground_list, name='grounds_list'),
    path('<int:ground_id>/', views.ground_detail, name='book_ground'),
    path('add/', views.add_ground, name='add_ground'),
    path('edit/<int:pk>/', views.edit_ground, name='edit_ground'),
    path('delete/<int:pk>/', views.delete_ground, name='delete_ground'),
]
