from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase

from orders.models import Order
from payments.models import OrderPayment
from payments.views import payment_view


class PaymentViewTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = get_user_model().objects.create_user(
            username="buyer",
            email="buyer@example.com",
            password="testpass123",
        )
        self.order = Order.objects.create(
            order_maker=self.user,
            order_item_name="Custom shirt",
            price=2500,
        )

    @patch("payments.views.initialize_paystack_payment")
    def test_payment_view_creates_pending_payment_and_redirects(self, mock_init):
        mock_init.return_value = {
            "status": True,
            "data": {"authorization_url": "https://paystack.test/checkout"},
        }

        request = self.factory.post("/payments/pay/", {})
        response = payment_view(request, self.order.id)

        self.assertEqual(response.status_code, 302)
        payment = OrderPayment.objects.get(order=self.order)
        self.assertEqual(payment.status, "PENDING")
        self.assertEqual(payment.amount, 250000)
