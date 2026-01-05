from django import forms
from .models_payment_methods import Card, BankAccount
from django.core.validators import MinLengthValidator, MaxLengthValidator
import re

class CardForm(forms.ModelForm):
    class Meta:
        model = Card
        fields = ['card_holder', 'card_type', 'last4', 'expiry_month', 'expiry_year', 'is_default']
        widgets = {
            'expiry_month': forms.NumberInput(attrs={'placeholder': 'MM', 'min': 1, 'max': 12}),
            'expiry_year': forms.NumberInput(attrs={'placeholder': 'YYYY', 'min': 2024, 'max': 2040}),
            'last4': forms.TextInput(attrs={'placeholder': 'Last 4 digits'}),
        }
    
    def clean_last4(self):
        last4 = self.cleaned_data.get('last4')
        if not re.match(r'^\d{4}$', str(last4)):
            raise forms.ValidationError("Please enter the last 4 digits of your card.")
        return last4

class BankAccountForm(forms.ModelForm):
    class Meta:
        model = BankAccount
        fields = ['account_holder', 'bank_name', 'account_type', 'last4', 'routing_number', 'iban', 'is_default']
        widgets = {
            'last4': forms.TextInput(attrs={'placeholder': 'Last 4 digits'}),
            'routing_number': forms.TextInput(attrs={'placeholder': 'Optional'}),
            'iban': forms.TextInput(attrs={'placeholder': 'Optional for international accounts'}),
        }
