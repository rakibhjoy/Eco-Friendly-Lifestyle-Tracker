from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import TravelEntry, FoodEntry, EnergyEntry
from .forms import TravelEntryForm, FoodEntryForm, EnergyEntryForm


# ─────────────────────────────────────────────
# TRAVEL TRACKER VIEWS
# ─────────────────────────────────────────────

@login_required
def travel_list(request):
    """List all travel entries with search and filter."""
    entries = TravelEntry.objects.filter(user=request.user)

    # Search
    query = request.GET.get('q', '')
    if query:
        entries = entries.filter(
            Q(travel_mode__icontains=query) |
            Q(notes__icontains=query)
        )

    # Filter by mode
    mode_filter = request.GET.get('mode', '')
    if mode_filter:
        entries = entries.filter(travel_mode=mode_filter)

    paginator = Paginator(entries, 10)
    page = request.GET.get('page')
    entries = paginator.get_page(page)

    context = {
        'entries': entries,
        'query': query,
        'mode_filter': mode_filter,
        'travel_modes': TravelEntry.TRAVEL_MODE_CHOICES,
    }
    return render(request, 'tracker/travel_list.html', context)


@login_required
def travel_add(request):
    """Add a new travel entry."""
    if request.method == 'POST':
        form = TravelEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, f'Travel entry added! CO2: {entry.co2_emission} kg 🚗')
            return redirect('tracker:travel_list')
    else:
        form = TravelEntryForm()
    return render(request, 'tracker/travel_form.html', {'form': form, 'title': 'Log Travel'})


@login_required
def travel_edit(request, pk):
    """Edit an existing travel entry."""
    entry = get_object_or_404(TravelEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TravelEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Travel entry updated! ✅')
            return redirect('tracker:travel_list')
    else:
        form = TravelEntryForm(instance=entry)
    return render(request, 'tracker/travel_form.html', {'form': form, 'title': 'Edit Travel Entry'})


@login_required
def travel_delete(request, pk):
    """Delete a travel entry."""
    entry = get_object_or_404(TravelEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Travel entry deleted. 🗑️')
        return redirect('tracker:travel_list')
    return render(request, 'tracker/confirm_delete.html', {'entry': entry, 'type': 'Travel'})


# ─────────────────────────────────────────────
# FOOD TRACKER VIEWS
# ─────────────────────────────────────────────

@login_required
def food_list(request):
    """List all food entries with search and filter."""
    entries = FoodEntry.objects.filter(user=request.user)

    query = request.GET.get('q', '')
    if query:
        entries = entries.filter(
            Q(food_category__icontains=query) |
            Q(meal_type__icontains=query) |
            Q(notes__icontains=query)
        )

    category_filter = request.GET.get('category', '')
    if category_filter:
        entries = entries.filter(food_category=category_filter)

    paginator = Paginator(entries, 10)
    page = request.GET.get('page')
    entries = paginator.get_page(page)

    context = {
        'entries': entries,
        'query': query,
        'category_filter': category_filter,
        'food_categories': FoodEntry.FOOD_CATEGORY_CHOICES,
    }
    return render(request, 'tracker/food_list.html', context)


@login_required
def food_add(request):
    """Add a new food entry."""
    if request.method == 'POST':
        form = FoodEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, f'Food entry added! CO2: {entry.co2_emission} kg 🍽️')
            return redirect('tracker:food_list')
    else:
        form = FoodEntryForm()
    return render(request, 'tracker/food_form.html', {'form': form, 'title': 'Log Food'})


@login_required
def food_edit(request, pk):
    """Edit an existing food entry."""
    entry = get_object_or_404(FoodEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        form = FoodEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Food entry updated! ✅')
            return redirect('tracker:food_list')
    else:
        form = FoodEntryForm(instance=entry)
    return render(request, 'tracker/food_form.html', {'form': form, 'title': 'Edit Food Entry'})


@login_required
def food_delete(request, pk):
    """Delete a food entry."""
    entry = get_object_or_404(FoodEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Food entry deleted. 🗑️')
        return redirect('tracker:food_list')
    return render(request, 'tracker/confirm_delete.html', {'entry': entry, 'type': 'Food'})


# ─────────────────────────────────────────────
# ENERGY TRACKER VIEWS
# ─────────────────────────────────────────────

@login_required
def energy_list(request):
    """List all energy entries with search and filter."""
    entries = EnergyEntry.objects.filter(user=request.user)

    query = request.GET.get('q', '')
    if query:
        entries = entries.filter(
            Q(energy_type__icontains=query) |
            Q(notes__icontains=query)
        )

    type_filter = request.GET.get('type', '')
    if type_filter:
        entries = entries.filter(energy_type=type_filter)

    paginator = Paginator(entries, 10)
    page = request.GET.get('page')
    entries = paginator.get_page(page)

    context = {
        'entries': entries,
        'query': query,
        'type_filter': type_filter,
        'energy_types': EnergyEntry.ENERGY_TYPE_CHOICES,
    }
    return render(request, 'tracker/energy_list.html', context)


@login_required
def energy_add(request):
    """Add a new energy entry."""
    if request.method == 'POST':
        form = EnergyEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, f'Energy entry added! CO2: {entry.co2_emission} kg ⚡')
            return redirect('tracker:energy_list')
    else:
        form = EnergyEntryForm()
    return render(request, 'tracker/energy_form.html', {'form': form, 'title': 'Log Energy Usage'})


@login_required
def energy_edit(request, pk):
    """Edit an existing energy entry."""
    entry = get_object_or_404(EnergyEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        form = EnergyEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Energy entry updated! ✅')
            return redirect('tracker:energy_list')
    else:
        form = EnergyEntryForm(instance=entry)
    return render(request, 'tracker/energy_form.html', {'form': form, 'title': 'Edit Energy Entry'})


@login_required
def energy_delete(request, pk):
    """Delete an energy entry."""
    entry = get_object_or_404(EnergyEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Energy entry deleted. 🗑️')
        return redirect('tracker:energy_list')
    return render(request, 'tracker/confirm_delete.html', {'entry': entry, 'type': 'Energy'})
