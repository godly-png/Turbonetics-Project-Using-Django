from django import forms
from .models import Vehicle, Booking, ForumPost

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        exclude = ['user']

class BookingForm(forms.ModelForm):
    booking_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    
    class Meta:
        model = Booking
        fields = ['booking_date']  # only user enters this

class ForumForm(forms.ModelForm):
    class Meta:
        model = ForumPost
        fields = ['title', 'content']
