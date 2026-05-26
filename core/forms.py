from django import forms
from .models import ContactMessage, VisitSchedule

class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'id': 'name',
                'placeholder': 'Your Name...',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'id': 'email',
                'placeholder': 'Your E-mail...',
                'pattern': '[^ @]*@[^ @]*',
                'required': True
            }),
            'subject': forms.TextInput(attrs={
                'id': 'subject',
                'placeholder': 'Subject...',
            }),
            'message': forms.Textarea(attrs={
                'id': 'message',
                'placeholder': 'Your Message'
            }),
        }


class VisitScheduleForm(forms.ModelForm):
    class Meta:
        model = VisitSchedule
        fields = ['property', 'name', 'email', 'phone', 'visit_date', 'message']
        widgets = {
            'property': forms.Select(attrs={
                'class': 'form-select',
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name...',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Email Address...',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Phone Number...',
                'required': True
            }),
            'visit_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any additional message...'
            }),
        }
