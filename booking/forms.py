from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            "name",
            "pickup_location",
            "dropoff_location",
            "pickup_time",
            "cost"
        ]
        widgets = {
            "pickup_time": forms.DateTimeInput(attrs={"type": "datetime-local"})
        }
