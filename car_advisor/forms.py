from django import forms
from car_advisor.models import ContactMessage

# Legacy forms, not currently used in project
class LogMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ("message",)