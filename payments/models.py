from .services import account_reference_generator

from django.db import models
from django.contrib.auth import get_user_model

class Wallet(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="wallet_owner",
    )

    balance = models.DecimalField(decimal_places=2, max_digits=9, default=0.00)
    date_added = models.DateTimeField(auto_now_add=True)

class ReservedAccount(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="account_reserve",
    )

    account_reference = account_reference_generator() #use method from services
    account_name = models.CharField(max_length=100)
    currency_code = models.CharField(max_length=4, default="GHS")
    customer_email = models.EmailField(unique=True)
    customer_name = models.CharField(max_length=100)

