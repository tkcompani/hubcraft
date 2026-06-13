from django.urls import path
from .views import (
    order_new_view, 
    OrderDetailView,
    order_edit,
    orders,
    OrderDeleteView,
)

urlpatterns = [
    #add, list, read
    path('new/<str:username>/', order_new_view, name="order_new"),
    path('<uuid:pk>/', OrderDetailView.as_view(), name="order_detail"),
    path('my_orders/', orders, name="orders"),

    #edit, delete
    path('edit/<uuid:pk>/', order_edit, name="order_edit"),
    path('delete/<uuid:pk>/', OrderDeleteView.as_view(), name="delete_order"),
]

