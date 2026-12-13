from django import forms
from .models import ParkingSpace


class ParkingSpaceForm(forms.ModelForm):
    class Meta:
        model = ParkingSpace
        fields = [
            'title',
            'address',
            'description',
            'price_per_hour',
            'available_spaces',
            'image',
        ]