from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Event

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('is_organizer', 'is_participant')

    def clean(self):
        cleaned_data = super().clean()
        is_organizer = cleaned_data.get('is_organizer')
        is_participant = cleaned_data.get('is_participant')

        if not is_organizer and not is_participant:
            raise forms.ValidationError("You must select at least one role (Organizer or Participant).")
        return cleaned_data

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'time', 'location', 'event_type']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }
