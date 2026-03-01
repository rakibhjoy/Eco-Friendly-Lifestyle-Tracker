from django import forms
from .models import TravelEntry, FoodEntry, EnergyEntry


INPUT_CLASS = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent'
SELECT_CLASS = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent bg-white'


class TravelEntryForm(forms.ModelForm):
    """Form for logging travel entries."""
    class Meta:
        model = TravelEntry
        fields = ('date', 'travel_mode', 'distance_km', 'notes')
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': INPUT_CLASS,
            }),
            'travel_mode': forms.Select(attrs={
                'class': SELECT_CLASS,
            }),
            'distance_km': forms.NumberInput(attrs={
                'class': INPUT_CLASS,
                'placeholder': 'Distance in km',
                'step': '0.1',
                'min': '0',
            }),
            'notes': forms.Textarea(attrs={
                'class': INPUT_CLASS,
                'rows': 2,
                'placeholder': 'Optional notes...',
            }),
        }

    def clean_distance_km(self):
        distance = self.cleaned_data.get('distance_km')
        if distance is not None and distance <= 0:
            raise forms.ValidationError('Distance must be a positive number.')
        return distance


class FoodEntryForm(forms.ModelForm):
    """Form for logging food entries."""
    class Meta:
        model = FoodEntry
        fields = ('date', 'meal_type', 'food_category', 'servings', 'notes')
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': INPUT_CLASS,
            }),
            'meal_type': forms.Select(attrs={
                'class': SELECT_CLASS,
            }),
            'food_category': forms.Select(attrs={
                'class': SELECT_CLASS,
            }),
            'servings': forms.NumberInput(attrs={
                'class': INPUT_CLASS,
                'placeholder': 'Number of servings',
                'step': '0.5',
                'min': '0.5',
                'value': '1',
            }),
            'notes': forms.Textarea(attrs={
                'class': INPUT_CLASS,
                'rows': 2,
                'placeholder': 'Optional notes...',
            }),
        }

    def clean_servings(self):
        servings = self.cleaned_data.get('servings')
        if servings is not None and servings <= 0:
            raise forms.ValidationError('Servings must be a positive number.')
        return servings


class EnergyEntryForm(forms.ModelForm):
    """Form for logging energy entries."""
    class Meta:
        model = EnergyEntry
        fields = ('date', 'energy_type', 'usage_amount', 'notes')
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': INPUT_CLASS,
            }),
            'energy_type': forms.Select(attrs={
                'class': SELECT_CLASS,
            }),
            'usage_amount': forms.NumberInput(attrs={
                'class': INPUT_CLASS,
                'placeholder': 'Amount of energy used',
                'step': '0.1',
                'min': '0',
            }),
            'notes': forms.Textarea(attrs={
                'class': INPUT_CLASS,
                'rows': 2,
                'placeholder': 'Optional notes...',
            }),
        }

    def clean_usage_amount(self):
        amount = self.cleaned_data.get('usage_amount')
        if amount is not None and amount <= 0:
            raise forms.ValidationError('Usage amount must be a positive number.')
        return amount
