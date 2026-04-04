from django import forms
from .models import VoleyPlayerList

class VoleyPlayerListForm(forms.ModelForm):
    date_joined = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'placeholder': 'YYYY-MM-DD (e.g., 2026-03-05)',
            'class': 'form-control'
        }),
        help_text='Enter date in YYYY-MM-DD format'
    )
    
    class Meta:
        model = VoleyPlayerList
        fields = ['name', 'date_joined', 'position', 'salary', 'contact_person']
