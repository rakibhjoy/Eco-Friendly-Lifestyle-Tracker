"""
Badge Engine - Checks and awards badges to users based on their activity.
"""
from django.utils import timezone
from django.db.models import Sum, Count
from .models import Badge, UserBadge
from tracker.models import TravelEntry, FoodEntry, EnergyEntry


def check_and_award_badges(user):
    """Evaluate all badge conditions for a user and award any earned badges."""
    awarded = []

    # Gather user stats
    total_travel = TravelEntry.objects.filter(user=user).count()
    total_food = FoodEntry.objects.filter(user=user).count()
    total_energy = EnergyEntry.objects.filter(user=user).count()
    total_entries = total_travel + total_food + total_energy

    total_co2 = 0
    travel_co2 = TravelEntry.objects.filter(user=user).aggregate(s=Sum('co2_emission'))['s'] or 0
    food_co2 = FoodEntry.objects.filter(user=user).aggregate(s=Sum('co2_emission'))['s'] or 0
    energy_co2 = EnergyEntry.objects.filter(user=user).aggregate(s=Sum('co2_emission'))['s'] or 0
    total_co2 = travel_co2 + food_co2 + energy_co2

    # Count eco-friendly actions
    eco_travel = TravelEntry.objects.filter(user=user, travel_mode__in=['bike', 'walk']).count()
    vegan_meals = FoodEntry.objects.filter(user=user, food_category__in=['vegan_meal', 'vegetables', 'legumes', 'fruits']).count()

    # Days tracking
    profile = user.profile
    days_tracking = 0
    if profile.date_joined_tracker:
        days_tracking = (timezone.now().date() - profile.date_joined_tracker).days

    # Unique dates tracked
    travel_dates = set(TravelEntry.objects.filter(user=user).values_list('date', flat=True))
    food_dates = set(FoodEntry.objects.filter(user=user).values_list('date', flat=True))
    energy_dates = set(EnergyEntry.objects.filter(user=user).values_list('date', flat=True))
    unique_days = len(travel_dates | food_dates | energy_dates)

    # Badge criteria
    badge_checks = {
        'first_entry': total_entries >= 1,
        'green_beginner': days_tracking >= 7 and total_entries >= 5,
        'eco_explorer': total_entries >= 25,
        'eco_hero': unique_days >= 30,
        'planet_protector': total_entries >= 100,
        'bike_champion': eco_travel >= 10,
        'vegan_warrior': vegan_meals >= 20,
        'energy_saver': total_energy >= 15,
        'consistent_tracker': unique_days >= 14,
        'carbon_conscious': total_co2 > 0 and total_entries >= 50,
        'streak_master': profile.streak_days >= 7,
        'eco_legend': total_entries >= 200 and unique_days >= 60,
    }

    for key, condition in badge_checks.items():
        if condition:
            try:
                badge = Badge.objects.get(requirement_key=key)
                _, created = UserBadge.objects.get_or_create(user=user, badge=badge)
                if created:
                    awarded.append(badge)
            except Badge.DoesNotExist:
                pass

    return awarded


def get_user_points(user):
    """Calculate total points for a user from earned badges and challenges."""
    from .models import UserChallenge
    badge_points = UserBadge.objects.filter(user=user).select_related('badge').aggregate(
        total=Sum('badge__points')
    )['total'] or 0
    challenge_points = UserChallenge.objects.filter(
        user=user, is_completed=True
    ).select_related('challenge').aggregate(
        total=Sum('challenge__points_reward')
    )['total'] or 0
    return badge_points + challenge_points
