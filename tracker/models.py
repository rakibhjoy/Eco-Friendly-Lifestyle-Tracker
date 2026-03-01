from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class TravelEntry(models.Model):
    """Track travel-related CO2 emissions."""
    
    TRAVEL_MODE_CHOICES = [
        ('car', 'Car'),
        ('bus', 'Bus'),
        ('train', 'Train'),
        ('bike', 'Bicycle'),
        ('walk', 'Walking'),
        ('plane', 'Airplane'),
        ('electric_car', 'Electric Car'),
        ('motorcycle', 'Motorcycle'),
        ('carpool', 'Carpool'),
    ]

    # CO2 emission factors in kg CO2 per km
    CO2_FACTORS = {
        'car': 0.21,
        'bus': 0.089,
        'train': 0.041,
        'bike': 0.0,
        'walk': 0.0,
        'plane': 0.255,
        'electric_car': 0.053,
        'motorcycle': 0.103,
        'carpool': 0.105,
    }

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='travel_entries')
    date = models.DateField(default=timezone.now)
    travel_mode = models.CharField(max_length=20, choices=TRAVEL_MODE_CHOICES)
    distance_km = models.FloatField(help_text='Distance in kilometers')
    co2_emission = models.FloatField(editable=False, default=0.0)
    notes = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        """Auto-calculate CO2 emission before saving."""
        factor = self.CO2_FACTORS.get(self.travel_mode, 0.0)
        self.co2_emission = round(self.distance_km * factor, 3)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.travel_mode} - {self.distance_km}km ({self.date})"

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = 'Travel Entry'
        verbose_name_plural = 'Travel Entries'


class FoodEntry(models.Model):
    """Track food-related CO2 emissions."""
    
    FOOD_CATEGORY_CHOICES = [
        ('beef', 'Beef'),
        ('lamb', 'Lamb'),
        ('pork', 'Pork'),
        ('chicken', 'Chicken'),
        ('fish', 'Fish'),
        ('dairy', 'Dairy Products'),
        ('eggs', 'Eggs'),
        ('vegetables', 'Vegetables'),
        ('fruits', 'Fruits'),
        ('grains', 'Grains & Rice'),
        ('legumes', 'Legumes & Beans'),
        ('vegan_meal', 'Full Vegan Meal'),
        ('vegetarian_meal', 'Vegetarian Meal'),
    ]

    MEAL_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]

    # CO2 emission factors in kg CO2 per serving
    CO2_FACTORS = {
        'beef': 6.61,
        'lamb': 5.84,
        'pork': 1.72,
        'chicken': 1.26,
        'fish': 1.34,
        'dairy': 1.05,
        'eggs': 0.53,
        'vegetables': 0.17,
        'fruits': 0.22,
        'grains': 0.51,
        'legumes': 0.16,
        'vegan_meal': 0.45,
        'vegetarian_meal': 0.85,
    }

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_entries')
    date = models.DateField(default=timezone.now)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPE_CHOICES)
    food_category = models.CharField(max_length=20, choices=FOOD_CATEGORY_CHOICES)
    servings = models.FloatField(default=1.0, help_text='Number of servings')
    co2_emission = models.FloatField(editable=False, default=0.0)
    notes = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        """Auto-calculate CO2 emission before saving."""
        factor = self.CO2_FACTORS.get(self.food_category, 0.0)
        self.co2_emission = round(self.servings * factor, 3)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.food_category} ({self.meal_type}) - {self.date}"

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = 'Food Entry'
        verbose_name_plural = 'Food Entries'


class EnergyEntry(models.Model):
    """Track energy usage CO2 emissions."""
    
    ENERGY_TYPE_CHOICES = [
        ('electricity', 'Electricity'),
        ('natural_gas', 'Natural Gas'),
        ('water', 'Water'),
        ('heating_oil', 'Heating Oil'),
        ('propane', 'Propane'),
    ]

    # CO2 factors: electricity (kg CO2/kWh), gas (kg CO2/m³), water (kg CO2/m³)
    CO2_FACTORS = {
        'electricity': 0.233,       # kg CO2 per kWh (world average)
        'natural_gas': 2.0,         # kg CO2 per m³
        'water': 0.344,             # kg CO2 per m³
        'heating_oil': 2.68,        # kg CO2 per liter
        'propane': 1.51,            # kg CO2 per liter
    }

    UNIT_LABELS = {
        'electricity': 'kWh',
        'natural_gas': 'm³',
        'water': 'm³',
        'heating_oil': 'liters',
        'propane': 'liters',
    }

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='energy_entries')
    date = models.DateField(default=timezone.now)
    energy_type = models.CharField(max_length=20, choices=ENERGY_TYPE_CHOICES)
    usage_amount = models.FloatField(help_text='Amount of energy used')
    co2_emission = models.FloatField(editable=False, default=0.0)
    notes = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        """Auto-calculate CO2 emission before saving."""
        factor = self.CO2_FACTORS.get(self.energy_type, 0.0)
        self.co2_emission = round(self.usage_amount * factor, 3)
        super().save(*args, **kwargs)

    @property
    def unit_label(self):
        return self.UNIT_LABELS.get(self.energy_type, 'units')

    def __str__(self):
        return f"{self.user.username} - {self.energy_type} - {self.usage_amount} ({self.date})"

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = 'Energy Entry'
        verbose_name_plural = 'Energy Entries'
