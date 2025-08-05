# formapp/forms.py
from django import forms
from .models import FormSubmission


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = FormSubmission
        fields = ['name', 'age', 'gender', 'id_number', 'email', 'degree', 'phone_number']
        widgets = {
            'phone_number': forms.TextInput(attrs={
                'placeholder': '+254741504911',
                'pattern': '^\+254\d{9}$',
                'title': 'Kenyan format: +254 followed by 9 digits'
            }),
            'age': forms.NumberInput(attrs={'min': '1', 'max': '120'}),
        }

    def clean_phone_number(self):
        phone = self.cleaned_data['phone_number']
        if not phone.startswith('+254'):
            raise forms.ValidationError("Phone must start with +254")
        return phone