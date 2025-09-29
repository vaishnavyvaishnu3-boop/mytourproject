from django import forms
from . models import *

class TourismForm(forms.ModelForm):
    class Meta:
        model = Tourism
        fields = '__all__'