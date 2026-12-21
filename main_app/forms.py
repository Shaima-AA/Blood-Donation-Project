from django import forms
from .models import Announcement, DonationRequest , Blood_Types

class AnnouncementForm(forms.ModelForm):
    blood_type = forms.MultipleChoiceField(
        choices=Blood_Types,
        widget=forms.CheckboxSelectMultiple,
        label='Accepted blood types',
    )

    class Meta:
        model = Announcement
        fields = ['title', 'description', 'blood_type', 'urgency', 'date', 'is_open']
        labels = {'date': 'Donation date'}
        widgets = {'date': forms.DateInput(attrs={'type': 'date'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.initial['blood_type'] = self.instance.blood_type.split(',')

    def clean_blood_type(self):
        return ','.join(self.cleaned_data['blood_type'])
class DonationRequestForm(forms.ModelForm):
    class Meta:
        model = DonationRequest
        fields = ['blood_type', 'contact_number']
        