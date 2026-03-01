from django.contrib import admin
from .models import Badge, UserBadge, Challenge, UserChallenge


@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'tier', 'requirement_key', 'points')
    list_filter = ('tier',)


@admin.register(UserBadge)
class UserBadgeAdmin(admin.ModelAdmin):
    list_display = ('user', 'badge', 'earned_at')
    list_filter = ('badge__tier',)


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'target_value', 'start_date', 'end_date', 'is_active', 'points_reward')
    list_filter = ('is_active',)


@admin.register(UserChallenge)
class UserChallengeAdmin(admin.ModelAdmin):
    list_display = ('user', 'challenge', 'progress', 'is_completed')
    list_filter = ('is_completed',)
