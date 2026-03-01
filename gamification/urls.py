from django.urls import path
from . import views

app_name = 'gamification'

urlpatterns = [
    path('badges/', views.badges_view, name='badges'),
    path('challenges/', views.challenges_view, name='challenges'),
    path('challenges/<int:pk>/join/', views.join_challenge, name='join_challenge'),
    path('leaderboard/', views.leaderboard_view, name='leaderboard'),
]
