from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser, DesignerProfile, ClientProfile
from django import forms

class CustomUserCreationForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ['email', 'username', 'gender', 'account_type',]

class CustomUserChangeForm(UserChangeForm):

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'gender', 'account_type',]

class DesignerProfileForm(forms.ModelForm):

    class Meta:
        model = DesignerProfile
        fields = ('full_name', "brand_name", "profile_picture", "currency",)

class ClientProfileForm(forms.ModelForm):

    class Meta:
        model = ClientProfile
        fields = ("full_name", "currency", "profile_picture",)

