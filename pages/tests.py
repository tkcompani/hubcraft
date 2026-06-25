from django.test import TestCase
from django.contrib.auth import get_user_model
from payments.models import Wallet
from orders.models import Order


class DashboardWalletTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="walletuser",
            email="wallet@example.com",
            password="password123",
            account_type="CLIENT",
        )

    def test_client_dashboard_creates_wallet_for_user(self):
        self.client.force_login(self.user)
        response = self.client.get("/client/dashboard/")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Wallet.objects.filter(user=self.user).exists())

    def test_designer_dashboard_shows_order_sections(self):
        designer = get_user_model().objects.create_user(
            username="designerorders",
            email="designerorders@example.com",
            password="password123",
            account_type="DESIGNER",
        )
        Order.objects.create(
            order_maker=self.user,
            order_designer=designer,
            order_item_name="Tailored jacket",
            order_status="PENDING",
        )

        self.client.force_login(designer)
        response = self.client.get("/designer/dashboard/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Orders to serve")
        self.assertContains(response, "Order history")
