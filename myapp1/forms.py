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
    
    position = forms.ChoiceField(
        choices=VoleyPlayerList.POSITION_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        }),
        help_text='Select player position'
    )
    
    salary = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            'type': 'number',
            'step': '0.01',
            'placeholder': '10000.00',
            'class': 'form-control'
        }),
        help_text='Enter salary amount in dollars (e.g., 10000.00)'
    )
    
    class Meta:
        model = VoleyPlayerList
        fields = ['name', 'date_joined', 'position', 'salary', 'contact_person']
