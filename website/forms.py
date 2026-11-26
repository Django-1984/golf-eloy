from django import forms
from .models import Inquiry

class InquiryForm(forms.ModelForm):
    consent = forms.BooleanField(label='He leído la información de privacidad y acepto que se responda a mi consulta.')
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'message']
        widgets = {'name': forms.TextInput(attrs={'autocomplete': 'name', 'placeholder': 'Tu nombre'}), 'email': forms.EmailInput(attrs={'autocomplete': 'email', 'placeholder': 'tu@email.com'}), 'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Cuéntame qué te gustaría mejorar…'})}

    def clean_website(self):
        if self.cleaned_data.get('website'):
            raise forms.ValidationError('No se ha podido enviar la solicitud.')
        return ''
