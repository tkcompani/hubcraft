from django import forms
from .models import Subscription

class SubscriptionForm(forms.ModelForm):

    class Meta:
        model = Subscription
        fields = ['subscription_type', 'recurring_amount',]

