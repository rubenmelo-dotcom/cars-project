from django import forms
from .models import Car


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = 'model', 'brand', 'factory_year', \
            'model_year', 'plate', 'value', 'photo', \
            'bio',

    def clean_value(self):
        value = self.cleaned_data.get('value')
        if value is None:
            self.add_error('value', 'Insira um valor para anunciar.')
        return value
    
