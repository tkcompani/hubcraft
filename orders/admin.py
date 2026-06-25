from django.contrib import admin
from .models import Order

class OrderAdmin(admin.ModelAdmin):
    model = Order
    list_display = ('order_id', 'order_item_name', 'price', 'is_paid', 'order_status')

#register model
admin.site.register(Order, OrderAdmin)

