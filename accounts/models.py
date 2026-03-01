from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """Extended user profile with eco-friendly goals and preferences."""
    
    ECO_GOAL_CHOICES = [
        ('reduce_travel', 'Reduce Travel Emissions'),
        ('eat_green', 'Eat More Plant-Based'),
        ('save_energy', 'Save Energy at Home'),
        ('zero_waste', 'Achieve Zero Waste'),
        ('all_around', 'All-Around Eco Warrior'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(max_length=500, blank=True, default='')
    age = models.PositiveIntegerField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True, default='')
    eco_goal = models.CharField(max_length=20, choices=ECO_GOAL_CHOICES, default='all_around')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    date_joined_tracker = models.DateField(auto_now_add=True)
    total_co2_saved = models.FloatField(default=0.0)
    streak_days = models.IntegerField(default=0)
    last_activity_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    @property
    def eco_goal_display(self):
        return dict(self.ECO_GOAL_CHOICES).get(self.eco_goal, 'All-Around Eco Warrior')

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
