from django import forms
from .models import StudModel
class StudForm(forms.ModelForm):
    class Meta:
        model=StudModel
        fields='__all__'
