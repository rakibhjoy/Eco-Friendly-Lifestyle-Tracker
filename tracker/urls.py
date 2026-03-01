from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    # Travel
    path('travel/', views.travel_list, name='travel_list'),
    path('travel/add/', views.travel_add, name='travel_add'),
    path('travel/<int:pk>/edit/', views.travel_edit, name='travel_edit'),
    path('travel/<int:pk>/delete/', views.travel_delete, name='travel_delete'),
    # Food
    path('food/', views.food_list, name='food_list'),
    path('food/add/', views.food_add, name='food_add'),
    path('food/<int:pk>/edit/', views.food_edit, name='food_edit'),
    path('food/<int:pk>/delete/', views.food_delete, name='food_delete'),
    # Energy
    path('energy/', views.energy_list, name='energy_list'),
    path('energy/add/', views.energy_add, name='energy_add'),
    path('energy/<int:pk>/edit/', views.energy_edit, name='energy_edit'),
    path('energy/<int:pk>/delete/', views.energy_delete, name='energy_delete'),
]
