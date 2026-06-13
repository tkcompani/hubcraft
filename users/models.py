from django.db import models
from django.contrib.auth.models import AbstractUser
from django.urls import reverse

#user model
class CustomUser(AbstractUser):
    #lists
    GENDERS = (
        ('MALE', 'male'),
        ('FEMALE', 'female')
    )
    TYPE = (
        ('CLIENT', 'client'),
        ('DESIGNER', 'designer')
    )
    
    #other fields
    gender = models.CharField(choices=GENDERS)
    account_type = models.CharField(choices=TYPE)

#designer profile
class DesignerProfile(models.Model):
    #lists
    CURRENCIES = (
        ('GHS', 'Ghana Cedis'),
        ('USD', 'US Dollars'),
        ('NGN', 'Nigeria Naira'),
        ('GBP', 'British Pound'),
        ('EUR', 'Euro')
    )
    #user linking
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="designer_profile"
    )
    #other fields
    brand_name = models.CharField(max_length=200, null=True, blank=True)
    profile_picture = models.ImageField(upload_to="user_profiles/", null=True, blank=True)
    balance = models.DecimalField(default=0, decimal_places=2, max_digits=12)
    full_name = models.CharField(max_length=150)
    verified = models.BooleanField(default=False)
    pending_balance = models.DecimalField(default=0, decimal_places=2, max_digits=12)
    currency = models.CharField(choices=CURRENCIES, default="GHS", null=True, blank=True)
    is_subscribed_user = models.BooleanField(default=False)

    def get_absolute_url(self):
        return reverse("designer_profile", args=[str(self.id)])

#designer preference
class DesignerProfilePreference(models.Model):
    #lists
    LEVELS = (
        ('BEGINNER', 'beginner'),
        ('INTERMEDIATE', 'intermediate'),
        ('PROFESSIONAL', 'professional')
    )

    #user linking
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="designer_pref"
    )
    #other fields
    bio = models.TextField(max_length=900)
    experience_level = models.CharField(choices=LEVELS)
    country = models.CharField(max_length=100, default='Ghana')
    location = models.CharField(max_length=100)

#client profile
class ClientProfile(models.Model):
    #lists
    CURRENCIES = (
        ('GHS', 'Ghana Cedis'),
        ('USD', 'US Dollars'),
        ('NGN', 'Nigeria Naira'),
        ('GBP', 'British Pound'),
        ('EUR', 'Euro')
    )
    #linking user
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="client_profile"
    )

    #other fields
    profile_picture = models.ImageField(upload_to="user_profile/", null=True)
    balance = models.DecimalField(decimal_places=2, max_digits=12, default=0)
    full_name = models.CharField(max_length=200)
    currency = models.CharField(choices=CURRENCIES, default="GHS")

    def get_absolute_url(self):
        return reverse("client_profile", args=[str(self.id)])

#client preferences
class ClientProfilePreference(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="client_pref"
    )
    #other fields
    country = models.CharField(max_length=100)
    location = models.CharField(max_length=150)
    profession = models.CharField(null=True, blank=True)

