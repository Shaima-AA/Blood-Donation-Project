from django import forms
from .models import Announcement, DonationRequest

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['title', 'description', 'blood_type', 'urgency', 'date', 'is_open']
        labels = {'date': 'Donation date'}
        widgets = {'date': forms.DateInput(attrs={'type': 'date'})}

class DonationRequestForm(forms.ModelForm):
    class Meta:
        model = DonationRequest
        fields = ['blood_type', 'contact_number']
        