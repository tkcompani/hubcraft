from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404

from .models import OrderPayment, Wallet, Transaction
from orders.models import Order
from .services import (
    initialize_paystack_payment,
    verify_paystack_payment,
    payment_reference_generator,
)


def payment_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    payment = OrderPayment.objects.create(
        order=order,
        amount=int(order.price * 100) if order.price is not None else 0,
        reference=payment_reference_generator(),
        status="PENDING",
    )

    init_pay = initialize_paystack_payment(
        email=order.order_maker.email,
        amount=payment.amount / 100,
        reference=payment.reference,
    )

    if init_pay and init_pay.get("status") is True:
        payment.status = "PENDING"
        payment.save(update_fields=["status"])
        return redirect(init_pay["data"]["authorization_url"])

    payment.status = "FAILED"
    payment.save(update_fields=["status"])
    return render(request, "payments/payment_failed.html", {"message": "Payment Initialization failed!"})

#verify payment
def paystack_callback(request):
    reference = request.GET.get("reference")
    payment = get_object_or_404(OrderPayment, reference=reference)

    verify_pay = verify_paystack_payment(reference=reference)

    if verify_pay.get('data', {}).get('status') == "success":
        payment.status = "SUCCESS"
        payment.order.is_paid = True
        payment.order.order_status = "PROCESSING"

        payment.order.save()
        payment.save()

        designer_wallet, _ = Wallet.objects.get_or_create(user=payment.order.order_designer)
        current_balance = Decimal(str(designer_wallet.pending_balance))
        designer_wallet.pending_balance = current_balance + (Decimal(payment.amount) / Decimal(100))
        designer_wallet.save(update_fields=["pending_balance"])

        #create transaction history obj
        Transaction.objects.create(
            user=payment.order.order_maker,
            tx_type="PAY ORDER",
            amount=Decimal(payment.amount) / Decimal(100),
            status="APPROVED",
        )

        return redirect('payment_success')

    payment.status = "FAILED"
    payment.save()

    return redirect("payment_failed")

#confirm to payment
def confirm_to_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST":
        return redirect("pay_order", order_id=order.id)

    # Render the payment page with the order payment details
    return render(request, 'payments/payment_page.html', {'order': order})

#shows payment was successful
def payment_success(request):
    return render(request, "payments/payment_success.html")



