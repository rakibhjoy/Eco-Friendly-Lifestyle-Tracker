from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'location', 'eco_goal', 'total_co2_saved', 'streak_days')
    list_filter = ('eco_goal', 'location')
    search_fields = ('user__username', 'user__email', 'location')
