from .services import account_reference_generator
from .services import payment_reference_generator
from orders.models import Order

from django.db import models
from django.contrib.auth import get_user_model

#wallet model
class Wallet(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="wallet",
    )

    balance = models.DecimalField(decimal_places=2, max_digits=12, default=0.00)
    pending_balance = models.DecimalField(decimal_places=2, max_digits=12, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)

#reserved / virtual account model
class ReservedAccount(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="account_reserve",
    )

    account_reference = models.CharField(default=account_reference_generator()) #use method from services
    account_name = models.CharField(max_length=100)
    currency_code = models.CharField(max_length=4, default="GHS")
    customer_email = models.EmailField()
    customer_name = models.CharField(max_length=100)

    def __str__(self):
        return self.account_name

#payment model for orders
class OrderPayment(models.Model):
    STATUS = (
        ("CREATED", "created"),
        ("PENDING", "pending"),
        ("PROCESSING", "processing"),
        ("SUCCESS", "success"),
        ("FAILED", "failed"),
        ("REFUNDED", "refunded"),
    )

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="order_to_pay4"
    )

    reference = models.CharField(max_length=50, default=payment_reference_generator())
    amount = models.IntegerField()
    status = models.CharField(choices=STATUS)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.reference

#transaction model for payments
class Transaction(models.Model):
    TYPES = (
        ("DEPOSIT", "deposit"),
        ("WITHDRAWAL", "withdrawal"),
        ("PAY ORDER", "pay order"),
    )

    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)

    tx_type = models.CharField(max_length=10, choices=TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(
        max_length=10,
        choices=(('PENDING','Pending'),('APPROVED','Approved'))
    )
    created_at = models.DateTimeField(auto_now_add=True)

