from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.db.models import Sum
from django.db.models.functions import TruncDate, TruncWeek, TruncMonth
from django.utils import timezone
from datetime import timedelta
import json

from tracker.models import TravelEntry, FoodEntry, EnergyEntry
from gamification.models import UserBadge, UserChallenge, Challenge
from gamification.badge_engine import check_and_award_badges, get_user_points
from .ai_suggestions import AISuggestionEngine


@login_required
def home(request):
    """Main dashboard with overview of all metrics."""
    user = request.user
    today = timezone.now().date()

    # Check and award badges
    newly_awarded = check_and_award_badges(user)

    # Date ranges
    week_start = today - timedelta(days=today.weekday())
    month_start = today.replace(day=1)

    # --- CO2 summaries ---
    def co2_sum(model, start_date=None, end_date=None):
        qs = model.objects.filter(user=user)
        if start_date:
            qs = qs.filter(date__gte=start_date)
        if end_date:
            qs = qs.filter(date__lte=end_date)
        return round(qs.aggregate(s=Sum('co2_emission'))['s'] or 0, 2)

    # Today
    travel_today = co2_sum(TravelEntry, today, today)
    food_today = co2_sum(FoodEntry, today, today)
    energy_today = co2_sum(EnergyEntry, today, today)
    total_today = round(travel_today + food_today + energy_today, 2)

    # This week
    travel_week = co2_sum(TravelEntry, week_start, today)
    food_week = co2_sum(FoodEntry, week_start, today)
    energy_week = co2_sum(EnergyEntry, week_start, today)
    total_week = round(travel_week + food_week + energy_week, 2)

    # This month
    travel_month = co2_sum(TravelEntry, month_start, today)
    food_month = co2_sum(FoodEntry, month_start, today)
    energy_month = co2_sum(EnergyEntry, month_start, today)
    total_month = round(travel_month + food_month + energy_month, 2)

    # All time
    travel_all = co2_sum(TravelEntry)
    food_all = co2_sum(FoodEntry)
    energy_all = co2_sum(EnergyEntry)
    total_all = round(travel_all + food_all + energy_all, 2)

    # Entry counts
    total_entries = (
        TravelEntry.objects.filter(user=user).count() +
        FoodEntry.objects.filter(user=user).count() +
        EnergyEntry.objects.filter(user=user).count()
    )

    # Gamification
    user_badges = UserBadge.objects.filter(user=user).select_related('badge')[:6]
    user_points = get_user_points(user)
    active_challenges = UserChallenge.objects.filter(
        user=user, is_completed=False
    ).select_related('challenge')[:3]

    # AI Suggestions
    suggestions = AISuggestionEngine.get_suggestions(user, count=4)

    # Recent entries
    recent_travel = TravelEntry.objects.filter(user=user)[:5]
    recent_food = FoodEntry.objects.filter(user=user)[:5]
    recent_energy = EnergyEntry.objects.filter(user=user)[:5]

    context = {
        # CO2 data
        'travel_today': travel_today, 'food_today': food_today,
        'energy_today': energy_today, 'total_today': total_today,
        'travel_week': travel_week, 'food_week': food_week,
        'energy_week': energy_week, 'total_week': total_week,
        'travel_month': travel_month, 'food_month': food_month,
        'energy_month': energy_month, 'total_month': total_month,
        'travel_all': travel_all, 'food_all': food_all,
        'energy_all': energy_all, 'total_all': total_all,
        'total_entries': total_entries,
        # Gamification
        'user_badges': user_badges,
        'user_points': user_points,
        'active_challenges': active_challenges,
        'newly_awarded': newly_awarded,
        # AI
        'suggestions': suggestions,
        # Recent
        'recent_travel': recent_travel,
        'recent_food': recent_food,
        'recent_energy': recent_energy,
    }
    return render(request, 'dashboard/home.html', context)


@login_required
def chart_data_api(request):
    """API endpoint to serve chart data for dynamic graphs."""
    user = request.user
    today = timezone.now().date()
    period = request.GET.get('period', 'week')  # week, month, year

    if period == 'week':
        start_date = today - timedelta(days=6)
    elif period == 'month':
        start_date = today - timedelta(days=29)
    else:  # year
        start_date = today - timedelta(days=364)

    # Daily aggregation for charts
    def get_daily_data(model, start, end):
        return list(
            model.objects.filter(user=user, date__gte=start, date__lte=end)
            .annotate(day=TruncDate('date'))
            .values('day')
            .annotate(total=Sum('co2_emission'))
            .order_by('day')
        )

    travel_data = get_daily_data(TravelEntry, start_date, today)
    food_data = get_daily_data(FoodEntry, start_date, today)
    energy_data = get_daily_data(EnergyEntry, start_date, today)

    # Build date-indexed data
    def build_series(data_list, start, end):
        date_map = {d['day'].isoformat(): round(d['total'], 2) for d in data_list}
        result = []
        current = start
        while current <= end:
            result.append({
                'date': current.isoformat(),
                'value': date_map.get(current.isoformat(), 0)
            })
            current += timedelta(days=1)
        return result

    response_data = {
        'travel': build_series(travel_data, start_date, today),
        'food': build_series(food_data, start_date, today),
        'energy': build_series(energy_data, start_date, today),
    }

    # Also build total series
    all_dates = set()
    for series in [travel_data, food_data, energy_data]:
        for d in series:
            all_dates.add(d['day'])

    total_series = []
    current = start_date
    while current <= today:
        t = next((d['total'] for d in travel_data if d['day'] == current), 0)
        f = next((d['total'] for d in food_data if d['day'] == current), 0)
        e = next((d['total'] for d in energy_data if d['day'] == current), 0)
        total_series.append({
            'date': current.isoformat(),
            'value': round(t + f + e, 2)
        })
        current += timedelta(days=1)

    response_data['total'] = total_series

    # Category breakdown for pie chart
    travel_total = sum(d.get('total', 0) for d in travel_data)
    food_total = sum(d.get('total', 0) for d in food_data)
    energy_total = sum(d.get('total', 0) for d in energy_data)

    response_data['breakdown'] = {
        'labels': ['Travel', 'Food', 'Energy'],
        'values': [round(travel_total, 2), round(food_total, 2), round(energy_total, 2)]
    }

    return JsonResponse(response_data)


@login_required
def reports_view(request):
    """Weekly/monthly reports with comparison."""
    user = request.user
    today = timezone.now().date()

    # Monthly data for the last 6 months
    months_data = []
    for i in range(5, -1, -1):
        month_start = (today.replace(day=1) - timedelta(days=30 * i)).replace(day=1)
        if month_start.month == 12:
            month_end = month_start.replace(year=month_start.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            month_end = month_start.replace(month=month_start.month + 1, day=1) - timedelta(days=1)

        t = TravelEntry.objects.filter(user=user, date__gte=month_start, date__lte=month_end).aggregate(s=Sum('co2_emission'))['s'] or 0
        f = FoodEntry.objects.filter(user=user, date__gte=month_start, date__lte=month_end).aggregate(s=Sum('co2_emission'))['s'] or 0
        e = EnergyEntry.objects.filter(user=user, date__gte=month_start, date__lte=month_end).aggregate(s=Sum('co2_emission'))['s'] or 0

        months_data.append({
            'month': month_start.strftime('%b %Y'),
            'travel': round(t, 2),
            'food': round(f, 2),
            'energy': round(e, 2),
            'total': round(t + f + e, 2),
        })

    # Comparison with previous month
    current_month = months_data[-1] if months_data else {'total': 0}
    prev_month = months_data[-2] if len(months_data) > 1 else {'total': 0}

    if prev_month['total'] > 0:
        change_pct = round(((current_month['total'] - prev_month['total']) / prev_month['total']) * 100, 1)
    else:
        change_pct = 0

    context = {
        'months_data': months_data,
        'months_data_json': json.dumps(months_data),
        'current_month': current_month,
        'prev_month': prev_month,
        'change_pct': change_pct,
    }
    return render(request, 'dashboard/reports.html', context)


@login_required
def export_report_pdf(request):
    """Export monthly report as PDF."""
    from io import BytesIO
    from xhtml2pdf import pisa
    from django.template.loader import get_template

    user = request.user
    today = timezone.now().date()
    month_start = today.replace(day=1)

    t_co2 = TravelEntry.objects.filter(user=user, date__gte=month_start).aggregate(s=Sum('co2_emission'))['s'] or 0
    f_co2 = FoodEntry.objects.filter(user=user, date__gte=month_start).aggregate(s=Sum('co2_emission'))['s'] or 0
    e_co2 = EnergyEntry.objects.filter(user=user, date__gte=month_start).aggregate(s=Sum('co2_emission'))['s'] or 0

    context = {
        'user': user,
        'month': today.strftime('%B %Y'),
        'travel_co2': round(t_co2, 2),
        'food_co2': round(f_co2, 2),
        'energy_co2': round(e_co2, 2),
        'total_co2': round(t_co2 + f_co2 + e_co2, 2),
        'travel_entries': TravelEntry.objects.filter(user=user, date__gte=month_start),
        'food_entries': FoodEntry.objects.filter(user=user, date__gte=month_start),
        'energy_entries': EnergyEntry.objects.filter(user=user, date__gte=month_start),
    }

    template = get_template('dashboard/report_pdf.html')
    html = template.render(context)

    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode('utf-8')), result)

    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="eco_report_{today.strftime("%Y_%m")}.pdf"'
        return response
    return HttpResponse('Error generating PDF', status=500)
