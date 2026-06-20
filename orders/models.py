import uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from .services import generate_order_id

#order model
class Order(models.Model):
    #lists
    ORDER_STATUS = (
        ('PENDING', 'pending'),
        ('PROCESSING', 'processing'),
        ('DELIVERED', 'delivered'),
        ('CANCELLED', 'cancelled'),
    )
    #vars
    orderID = uuid.uuid4
    #user linking
    order_maker = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='order_maker'
    )
    order_designer = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='order_designers',
    )
    #other fields
    id = models.UUIDField(
        primary_key=True,
        default=orderID,
        editable=False,
    )
    order_id = models.CharField(default=generate_order_id(), editable=False)
    order_item_name = models.CharField(null=True, blank=True, max_length=50)
    order_item_description = models.TextField(max_length=500, null=True, blank=True)
    is_paid = models.BooleanField(default=False)
    order_status = models.CharField(choices=ORDER_STATUS, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.order_id

    def get_absolute_url(self):
        return reverse('orders')

class OrderPayment(models.Model):
    STATUS = (
        ("PAID", "paid"),
        ("PENDING", "pending"),
    )

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="pay_order",
    )

    price = models.DecimalField(decimal_places=2, max_digits=9)
    status = models.CharField(choices=STATUS)


