from django.contrib import admin
from .models import TravelEntry, FoodEntry, EnergyEntry


@admin.register(TravelEntry)
class TravelEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'travel_mode', 'distance_km', 'co2_emission')
    list_filter = ('travel_mode', 'date')
    search_fields = ('user__username', 'notes')
    date_hierarchy = 'date'


@admin.register(FoodEntry)
class FoodEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'meal_type', 'food_category', 'servings', 'co2_emission')
    list_filter = ('food_category', 'meal_type', 'date')
    search_fields = ('user__username', 'notes')
    date_hierarchy = 'date'


@admin.register(EnergyEntry)
class EnergyEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'energy_type', 'usage_amount', 'co2_emission')
    list_filter = ('energy_type', 'date')
    search_fields = ('user__username', 'notes')
    date_hierarchy = 'date'
