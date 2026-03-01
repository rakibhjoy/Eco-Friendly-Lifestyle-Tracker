"""
Management command to seed initial badges and challenges.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from gamification.models import Badge, Challenge


class Command(BaseCommand):
    help = 'Seed initial badges and challenges for the EcoTracker app'

    def handle(self, *args, **options):
        self.seed_badges()
        self.seed_challenges()
        self.stdout.write(self.style.SUCCESS('✅ Successfully seeded badges and challenges!'))

    def seed_badges(self):
        badges = [
            {
                'name': 'First Step',
                'description': 'You logged your very first eco entry! Every journey begins with a single step.',
                'icon': '🌱',
                'tier': 'bronze',
                'requirement_description': 'Log your first entry',
                'requirement_key': 'first_entry',
                'requirement_value': 1,
                'points': 10,
            },
            {
                'name': 'Green Beginner',
                'description': 'A full week of tracking and at least 5 entries. You are building a great habit!',
                'icon': '🌿',
                'tier': 'bronze',
                'requirement_description': '7 days tracking + 5 entries',
                'requirement_key': 'green_beginner',
                'requirement_value': 7,
                'points': 25,
            },
            {
                'name': 'Eco Explorer',
                'description': 'You have logged 25 entries across all categories. Keep exploring greener choices!',
                'icon': '🔍',
                'tier': 'silver',
                'requirement_description': 'Log 25 total entries',
                'requirement_key': 'eco_explorer',
                'requirement_value': 25,
                'points': 50,
            },
            {
                'name': 'Eco Hero',
                'description': 'Tracked your footprint for 30 unique days. You are a true eco hero!',
                'icon': '🦸',
                'tier': 'gold',
                'requirement_description': 'Track for 30 unique days',
                'requirement_key': 'eco_hero',
                'requirement_value': 30,
                'points': 100,
            },
            {
                'name': 'Planet Protector',
                'description': '100 entries logged! Your dedication to the planet is inspiring.',
                'icon': '🌍',
                'tier': 'platinum',
                'requirement_description': 'Log 100 total entries',
                'requirement_key': 'planet_protector',
                'requirement_value': 100,
                'points': 200,
            },
            {
                'name': 'Bike Champion',
                'description': 'You chose to bike or walk at least 10 times. Healthy for you and the planet!',
                'icon': '🚴',
                'tier': 'silver',
                'requirement_description': '10 bike/walk trips',
                'requirement_key': 'bike_champion',
                'requirement_value': 10,
                'points': 40,
            },
            {
                'name': 'Vegan Warrior',
                'description': 'You logged 20 vegan or plant-based meals. Plants for the win!',
                'icon': '🥗',
                'tier': 'silver',
                'requirement_description': '20 vegan/plant meals',
                'requirement_key': 'vegan_warrior',
                'requirement_value': 20,
                'points': 40,
            },
            {
                'name': 'Energy Saver',
                'description': 'You tracked your energy usage 15 times. Awareness is the first step to saving!',
                'icon': '💡',
                'tier': 'silver',
                'requirement_description': '15 energy entries',
                'requirement_key': 'energy_saver',
                'requirement_value': 15,
                'points': 40,
            },
            {
                'name': 'Consistent Tracker',
                'description': 'Tracked for 14 unique days. Consistency is key!',
                'icon': '📅',
                'tier': 'bronze',
                'requirement_description': 'Track for 14 unique days',
                'requirement_key': 'consistent_tracker',
                'requirement_value': 14,
                'points': 30,
            },
            {
                'name': 'Carbon Conscious',
                'description': 'You have 50+ entries and are truly carbon-conscious.',
                'icon': '🧠',
                'tier': 'gold',
                'requirement_description': '50+ entries with CO₂ data',
                'requirement_key': 'carbon_conscious',
                'requirement_value': 50,
                'points': 75,
            },
            {
                'name': 'Streak Master',
                'description': 'Maintained a 7-day tracking streak. Keep the momentum going!',
                'icon': '🔥',
                'tier': 'silver',
                'requirement_description': '7-day tracking streak',
                'requirement_key': 'streak_master',
                'requirement_value': 7,
                'points': 50,
            },
            {
                'name': 'Eco Legend',
                'description': '200+ entries and 60+ unique days. You are an eco legend!',
                'icon': '👑',
                'tier': 'platinum',
                'requirement_description': '200 entries + 60 unique days',
                'requirement_key': 'eco_legend',
                'requirement_value': 200,
                'points': 300,
            },
        ]

        created_count = 0
        for badge_data in badges:
            _, created = Badge.objects.get_or_create(
                requirement_key=badge_data['requirement_key'],
                defaults=badge_data
            )
            if created:
                created_count += 1

        self.stdout.write(f'  Badges: {created_count} created, {len(badges) - created_count} already existed')

    def seed_challenges(self):
        today = timezone.now().date()
        challenges = [
            {
                'title': 'Car-Free Week',
                'description': 'Avoid using a car for an entire week. Use public transit, bike, or walk instead!',
                'icon': '🚶',
                'target_value': 10.0,
                'points_reward': 75,
                'start_date': today,
                'end_date': today + timedelta(days=7),
            },
            {
                'title': 'Meatless Month',
                'description': 'Go vegetarian or vegan for all meals this month. Your planet will thank you!',
                'icon': '🥬',
                'target_value': 50.0,
                'points_reward': 150,
                'start_date': today,
                'end_date': today + timedelta(days=30),
            },
            {
                'title': 'Energy Saver Sprint',
                'description': 'Reduce your electricity usage by tracking and optimizing for 2 weeks.',
                'icon': '⚡',
                'target_value': 20.0,
                'points_reward': 100,
                'start_date': today,
                'end_date': today + timedelta(days=14),
            },
            {
                'title': 'Track Everything',
                'description': 'Log at least one entry in travel, food, and energy every day for a week.',
                'icon': '📋',
                'target_value': 15.0,
                'points_reward': 80,
                'start_date': today,
                'end_date': today + timedelta(days=7),
            },
            {
                'title': 'Green Commuter',
                'description': 'Use eco-friendly transport (bike, walk, bus, train) for all trips for 10 days.',
                'icon': '🚲',
                'target_value': 5.0,
                'points_reward': 60,
                'start_date': today,
                'end_date': today + timedelta(days=10),
            },
        ]

        created_count = 0
        for challenge_data in challenges:
            _, created = Challenge.objects.get_or_create(
                title=challenge_data['title'],
                defaults=challenge_data
            )
            if created:
                created_count += 1

        self.stdout.write(f'  Challenges: {created_count} created, {len(challenges) - created_count} already existed')
