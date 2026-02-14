from django import forms
from .models import *
from django.utils import timezone

class Create_Form(forms.ModelForm):
    class Meta:
        model=Task
        fields='__all__'
        widgets={
            'due_date': forms.DateInput(attrs={
                'type': 'date',
                'min': timezone.now().date()
            })
        }
