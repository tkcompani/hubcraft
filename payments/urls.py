from django.urls import path
from .views import payment_view, paystack_callback, confirm_to_payment, payment_success

urlpatterns = [
    path("pay-order/<uuid:order_id>/", payment_view, name="pay_order"),
    path("paystack-callback/", paystack_callback, name="paystack_callback"),
    path("proceed-to-pay/<uuid:order_id>/", confirm_to_payment, name="confirm_to_payment"),
    path("payment-success/", payment_success, name="payment_success"),
]

