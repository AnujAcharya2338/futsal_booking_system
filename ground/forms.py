from django import forms
from .models import Ground

class GroundForm(forms.ModelForm):
    class Meta:
        model = Ground
        fields = ['name', 'location', 'price_per_hour', 'description', 'image']
