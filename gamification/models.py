from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Badge(models.Model):
    """Badges awarded for eco-friendly achievements."""
    
    BADGE_TIER_CHOICES = [
        ('bronze', 'Bronze'),
        ('silver', 'Silver'),
        ('gold', 'Gold'),
        ('platinum', 'Platinum'),
    ]

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='🏅')  # Emoji or icon class
    tier = models.CharField(max_length=10, choices=BADGE_TIER_CHOICES, default='bronze')
    requirement_description = models.CharField(max_length=200)
    requirement_key = models.CharField(max_length=50, unique=True)  # e.g., 'first_week', 'eco_hero'
    requirement_value = models.IntegerField(default=1)
    points = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.icon} {self.name} ({self.tier})"

    class Meta:
        ordering = ['tier', 'points']


class UserBadge(models.Model):
    """Track which badges each user has earned."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='badges')
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE, related_name='holders')
    earned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'badge')
        ordering = ['-earned_at']

    def __str__(self):
        return f"{self.user.username} earned {self.badge.name}"


class Challenge(models.Model):
    """Weekly/monthly eco challenges for users."""
    
    CHALLENGE_STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('expired', 'Expired'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='🎯')
    target_value = models.FloatField(help_text='Target CO2 reduction in kg')
    points_reward = models.IntegerField(default=50)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def status(self):
        today = timezone.now().date()
        if today > self.end_date:
            return 'expired'
        elif today >= self.start_date:
            return 'active'
        return 'upcoming'

    @property
    def days_remaining(self):
        today = timezone.now().date()
        remaining = (self.end_date - today).days
        return max(0, remaining)

    class Meta:
        ordering = ['-start_date']


class UserChallenge(models.Model):
    """Track user participation in challenges."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='challenges')
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='participants')
    progress = models.FloatField(default=0.0)
    is_completed = models.BooleanField(default=False)
    joined_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('user', 'challenge')
        ordering = ['-joined_at']

    @property
    def progress_percent(self):
        if self.challenge.target_value <= 0:
            return 100
        pct = (self.progress / self.challenge.target_value) * 100
        return min(round(pct, 1), 100)

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title} ({self.progress_percent}%)"
