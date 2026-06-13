from django.db import models
from django.contrib.auth import get_user_model

class Subscription(models.Model):
    #list
    CYCLES = (
        ('1 Month', 'Monthly'),
        ('1 Year', 'Annually')
    )

    PRICES = (
        ('300.00', '300 GH per month'),
        ('3250.00', '3250 GH per year')
    )
    #linking user model
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="subscriber"
    )
    #other fields
    subscription_type = models.CharField(choices=CYCLES)
    recurring_amount = models.CharField(choices=PRICES)
    expired = models.BooleanField(default=False)
    subscribed_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subscription_type



