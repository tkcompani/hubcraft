from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order
from .forms import OrderForm
from django.views.generic import DetailView, ListView
from django.views.generic.edit import DeleteView
from django.contrib.auth import get_user_model
from django.urls import reverse_lazy

#Add orders view
@login_required
def order_new_view(request, username):
    designer = get_object_or_404(get_user_model(), username=username)

    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            order.order_maker = request.user
            order.order_designer = designer
            order.save()
            return redirect("dashboard")

    else:
        form = OrderForm()
    
    return render(request, "order/order_new.html", {"form": form})

#orders detail view
class OrderDetailView(DetailView):
    model = Order
    context_object_name = "order"
    template_name = "order/order_detail.html"

#user orders
@login_required
def orders(request):

    USER = request.user
    
    if USER.account_type == "CLIENT":
        orders = Order.objects.filter(order_maker=request.user)
    elif USER.account_type == "DESIGNER":
        orders = Order.objects.filter(order_designer=request.user)

    return render(request, "order/orders.html", {"orders": orders})


#Eidt orders
def order_edit(request, pk):

    order, created = Order.objects.get_or_create(pk=pk)

    if request.method == "POST":
        if request.user == order.order_maker:
            form = OrderForm(request.POST, instance=order)

            if form.is_valid():
                form.save()
                return redirect("order_detail", order.pk)
        else:
            return redirect("orders")
    else:
        form = OrderForm(instance=order)
    return render(request, "order/order_edit.html", {"form": form, "order": order})

#delete orders
class OrderDeleteView(DeleteView):

    model = Order
    success_url = reverse_lazy('orders')
    template_name = "order/order_delete.html"

