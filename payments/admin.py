from django.contrib import admin
from .models import OrderPayment, Transaction

admin.site.register(OrderPayment)
admin.site.register(Transaction)

