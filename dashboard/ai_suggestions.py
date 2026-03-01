"""
AI Suggestions Engine - Generates personalized eco-friendly suggestions
based on user's tracked habits and patterns.
"""
import random
from django.db.models import Sum, Avg, Count
from tracker.models import TravelEntry, FoodEntry, EnergyEntry


class AISuggestionEngine:
    """Generates dynamic, personalized eco-friendly suggestions."""

    # Base suggestions by category
    TRAVEL_SUGGESTIONS = [
        {
            'title': 'Walk or bike for short trips',
            'description': 'For trips under 3 km, walking or biking produces zero CO2 emissions and improves your health.',
            'impact': 'Can save up to 0.63 kg CO2 per trip',
            'icon': '🚶',
            'category': 'travel',
        },
        {
            'title': 'Use public transit',
            'description': 'Buses and trains produce significantly less CO2 per person compared to driving alone.',
            'impact': 'Saves about 0.12 kg CO2 per km vs car',
            'icon': '🚌',
            'category': 'travel',
        },
        {
            'title': 'Carpool with colleagues',
            'description': 'Sharing rides cuts per-person emissions in half. Try organizing a carpool for your daily commute.',
            'impact': 'Reduces emissions by 50% per trip',
            'icon': '🚗',
            'category': 'travel',
        },
        {
            'title': 'Work from home when possible',
            'description': 'Remote work eliminates commute emissions entirely. Even 1-2 days per week makes a big impact.',
            'impact': 'Saves your full commute CO2 on WFH days',
            'icon': '🏠',
            'category': 'travel',
        },
        {
            'title': 'Consider an electric vehicle',
            'description': 'Electric cars produce about 75% less CO2 than gasoline cars over their lifetime.',
            'impact': 'Reduces travel emissions by up to 75%',
            'icon': '⚡',
            'category': 'travel',
        },
        {
            'title': 'Combine errands into one trip',
            'description': 'Planning your route to handle multiple tasks in one outing reduces total distance driven.',
            'impact': 'Can reduce weekly driving by 20-30%',
            'icon': '🗺️',
            'category': 'travel',
        },
    ]

    FOOD_SUGGESTIONS = [
        {
            'title': 'Replace beef with legumes 2 days a week',
            'description': 'Beef produces 6.6 kg CO2 per serving vs 0.16 kg for legumes. Small swaps make a huge difference.',
            'impact': 'Saves ~12.9 kg CO2 per week',
            'icon': '🥗',
            'category': 'food',
        },
        {
            'title': 'Try Meatless Mondays',
            'description': 'Going vegetarian one day a week reduces your food carbon footprint significantly.',
            'impact': 'Saves ~5 kg CO2 per week',
            'icon': '🌿',
            'category': 'food',
        },
        {
            'title': 'Choose seasonal and local produce',
            'description': 'Food transported long distances has a higher carbon footprint. Shop at local farmers markets.',
            'impact': 'Reduces food transport emissions by 50%',
            'icon': '🥕',
            'category': 'food',
        },
        {
            'title': 'Reduce food waste',
            'description': 'Plan meals ahead and use leftovers creatively. Food waste in landfills produces methane.',
            'impact': 'Average household can save 300 kg CO2/year',
            'icon': '♻️',
            'category': 'food',
        },
        {
            'title': 'Switch to plant-based milk',
            'description': 'Oat or soy milk produces about 70% less CO2 than dairy milk.',
            'impact': 'Saves ~0.7 kg CO2 per liter',
            'icon': '🥛',
            'category': 'food',
        },
        {
            'title': 'Grow your own herbs',
            'description': 'Growing herbs at home eliminates packaging and transport emissions for those items.',
            'impact': 'Zero transport emissions + fresher food',
            'icon': '🌱',
            'category': 'food',
        },
    ]

    ENERGY_SUGGESTIONS = [
        {
            'title': 'Turn off unused electronics',
            'description': 'Standby power accounts for 5-10% of residential energy use. Unplug devices when not in use.',
            'impact': 'Saves up to 100 kWh per year',
            'icon': '🔌',
            'category': 'energy',
        },
        {
            'title': 'Switch to LED bulbs',
            'description': 'LED bulbs use 75% less energy than incandescent bulbs and last 25 times longer.',
            'impact': 'Saves ~45 kg CO2 per bulb per year',
            'icon': '💡',
            'category': 'energy',
        },
        {
            'title': 'Lower thermostat by 1°C',
            'description': 'Reducing your heating by just 1 degree can cut your energy bill and CO2 by up to 10%.',
            'impact': 'Saves ~300 kg CO2 per year',
            'icon': '🌡️',
            'category': 'energy',
        },
        {
            'title': 'Use cold water for laundry',
            'description': 'Washing clothes in cold water saves energy used to heat water with no loss in cleaning.',
            'impact': 'Saves ~200 kg CO2 per year',
            'icon': '👕',
            'category': 'energy',
        },
        {
            'title': 'Take shorter showers',
            'description': 'Reducing shower time by 2 minutes saves significant water and the energy to heat it.',
            'impact': 'Saves ~70 kg CO2 per year',
            'icon': '🚿',
            'category': 'energy',
        },
        {
            'title': 'Use a smart power strip',
            'description': 'Smart power strips cut power to devices in standby mode, eliminating phantom loads.',
            'impact': 'Saves 5-10% on electricity bills',
            'icon': '🔋',
            'category': 'energy',
        },
    ]

    GENERAL_SUGGESTIONS = [
        {
            'title': 'Track your footprint daily',
            'description': 'Consistent tracking helps identify patterns and areas where you can reduce emissions the most.',
            'impact': 'Awareness leads to 10-15% reduction',
            'icon': '📊',
            'category': 'general',
        },
        {
            'title': 'Set weekly reduction goals',
            'description': 'Aim to reduce your CO2 by 5% each week. Small consistent improvements add up over time.',
            'impact': 'Compound reduction over time',
            'icon': '🎯',
            'category': 'general',
        },
        {
            'title': 'Share your journey',
            'description': 'Inspire friends and family by sharing your eco achievements on social media.',
            'impact': 'Multiplies impact through community',
            'icon': '📢',
            'category': 'general',
        },
    ]

    @classmethod
    def get_suggestions(cls, user, count=5):
        """Generate personalized suggestions based on user's tracked data."""
        suggestions = []

        # Analyze user patterns
        travel_data = cls._analyze_travel(user)
        food_data = cls._analyze_food(user)
        energy_data = cls._analyze_energy(user)

        # Priority-based suggestions
        if travel_data['high_car_usage']:
            suggestions.extend(random.sample(cls.TRAVEL_SUGGESTIONS[:4], min(2, len(cls.TRAVEL_SUGGESTIONS[:4]))))
        else:
            suggestions.append(random.choice(cls.TRAVEL_SUGGESTIONS))

        if food_data['high_meat_consumption']:
            suggestions.extend(random.sample(cls.FOOD_SUGGESTIONS[:4], min(2, len(cls.FOOD_SUGGESTIONS[:4]))))
        else:
            suggestions.append(random.choice(cls.FOOD_SUGGESTIONS))

        if energy_data['high_electricity']:
            suggestions.extend(random.sample(cls.ENERGY_SUGGESTIONS[:4], min(2, len(cls.ENERGY_SUGGESTIONS[:4]))))
        else:
            suggestions.append(random.choice(cls.ENERGY_SUGGESTIONS))

        # Add general suggestions
        suggestions.append(random.choice(cls.GENERAL_SUGGESTIONS))

        # Remove duplicates while preserving order
        seen = set()
        unique_suggestions = []
        for s in suggestions:
            if s['title'] not in seen:
                seen.add(s['title'])
                unique_suggestions.append(s)

        # Return requested count
        random.shuffle(unique_suggestions)
        return unique_suggestions[:count]

    @classmethod
    def _analyze_travel(cls, user):
        """Analyze user's travel patterns."""
        entries = TravelEntry.objects.filter(user=user)
        car_entries = entries.filter(travel_mode='car').count()
        total_entries = entries.count()

        return {
            'high_car_usage': total_entries > 0 and (car_entries / max(total_entries, 1)) > 0.5,
            'total_entries': total_entries,
            'avg_distance': entries.aggregate(avg=Avg('distance_km'))['avg'] or 0,
        }

    @classmethod
    def _analyze_food(cls, user):
        """Analyze user's food patterns."""
        entries = FoodEntry.objects.filter(user=user)
        meat_entries = entries.filter(food_category__in=['beef', 'lamb', 'pork']).count()
        total_entries = entries.count()

        return {
            'high_meat_consumption': total_entries > 0 and (meat_entries / max(total_entries, 1)) > 0.3,
            'total_entries': total_entries,
        }

    @classmethod
    def _analyze_energy(cls, user):
        """Analyze user's energy patterns."""
        entries = EnergyEntry.objects.filter(user=user)
        avg_electricity = entries.filter(energy_type='electricity').aggregate(avg=Avg('usage_amount'))['avg'] or 0

        return {
            'high_electricity': avg_electricity > 10,  # kWh threshold
            'total_entries': entries.count(),
        }
