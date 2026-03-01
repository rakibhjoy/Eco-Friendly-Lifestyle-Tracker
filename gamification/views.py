from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum
from django.utils import timezone
from .models import Badge, UserBadge, Challenge, UserChallenge
from .badge_engine import check_and_award_badges, get_user_points


@login_required
def badges_view(request):
    """Display all badges and user's earned badges."""
    # Check for new badges
    newly_awarded = check_and_award_badges(request.user)
    for badge in newly_awarded:
        messages.success(request, f'🎉 Congratulations! You earned the "{badge.name}" badge!')

    all_badges = Badge.objects.all()
    user_badge_ids = UserBadge.objects.filter(user=request.user).values_list('badge_id', flat=True)
    user_points = get_user_points(request.user)

    context = {
        'all_badges': all_badges,
        'user_badge_ids': set(user_badge_ids),
        'user_points': user_points,
    }
    return render(request, 'gamification/badges.html', context)


@login_required
def challenges_view(request):
    """Display active challenges and user participation."""
    active_challenges = Challenge.objects.filter(
        is_active=True,
        end_date__gte=timezone.now().date()
    )
    user_challenge_ids = UserChallenge.objects.filter(user=request.user).values_list('challenge_id', flat=True)
    user_challenges = UserChallenge.objects.filter(user=request.user).select_related('challenge')

    context = {
        'active_challenges': active_challenges,
        'user_challenge_ids': set(user_challenge_ids),
        'user_challenges': user_challenges,
    }
    return render(request, 'gamification/challenges.html', context)


@login_required
def join_challenge(request, pk):
    """Join an active challenge."""
    challenge = get_object_or_404(Challenge, pk=pk, is_active=True)
    _, created = UserChallenge.objects.get_or_create(user=request.user, challenge=challenge)
    if created:
        messages.success(request, f'You joined the "{challenge.title}" challenge! 🎯')
    else:
        messages.info(request, "You're already participating in this challenge.")
    return redirect('gamification:challenges')


@login_required
def leaderboard_view(request):
    """Display leaderboard based on user points and CO2 tracking."""
    from tracker.models import TravelEntry, FoodEntry, EnergyEntry

    users = User.objects.filter(is_active=True, is_staff=False)
    leaderboard_data = []

    for user in users:
        travel_co2 = TravelEntry.objects.filter(user=user).aggregate(s=Sum('co2_emission'))['s'] or 0
        food_co2 = FoodEntry.objects.filter(user=user).aggregate(s=Sum('co2_emission'))['s'] or 0
        energy_co2 = EnergyEntry.objects.filter(user=user).aggregate(s=Sum('co2_emission'))['s'] or 0

        points = get_user_points(user)
        badges_count = UserBadge.objects.filter(user=user).count()
        total_entries = (
            TravelEntry.objects.filter(user=user).count() +
            FoodEntry.objects.filter(user=user).count() +
            EnergyEntry.objects.filter(user=user).count()
        )

        leaderboard_data.append({
            'user': user,
            'total_co2': round(travel_co2 + food_co2 + energy_co2, 2),
            'points': points,
            'badges_count': badges_count,
            'total_entries': total_entries,
        })

    leaderboard_data.sort(key=lambda x: x['points'], reverse=True)

    # Add rank
    for i, entry in enumerate(leaderboard_data, 1):
        entry['rank'] = i

    context = {
        'leaderboard': leaderboard_data,
    }
    return render(request, 'gamification/leaderboard.html', context)
