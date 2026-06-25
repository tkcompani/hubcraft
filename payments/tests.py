from decimal import Decimal
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase

from orders.models import Order
from payments.models import OrderPayment, Wallet
from payments.views import paystack_callback, payment_view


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

    @patch("payments.views.verify_paystack_payment")
    def test_paystack_callback_credits_designer_wallet_on_success(self, mock_verify):
        designer = get_user_model().objects.create_user(
            username="designerpay",
            email="designerpay@example.com",
            password="testpass123",
        )
        self.order.order_designer = designer
        self.order.save(update_fields=["order_designer"])

        payment = OrderPayment.objects.create(
            order=self.order,
            amount=250000,
            reference="test-ref-123",
            status="PENDING",
        )
        mock_verify.return_value = {"data": {"status": "success"}}

        request = self.factory.get("/payments/paystack-callback/", {"reference": payment.reference})
        response = paystack_callback(request)

        self.assertEqual(response.status_code, 302)
        wallet = Wallet.objects.get(user=designer)
        self.assertEqual(wallet.balance, Decimal("2500.00"))
