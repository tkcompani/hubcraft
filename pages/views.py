from django.shortcuts import redirect, render, get_object_or_404
from django.views.generic import TemplateView
from django.views.generic.edit import UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from measurements.models import ClientMeasurement, Measurement
from orders.models import Order
from django.urls import reverse_lazy
from users.models import (
    DesignerProfile,
    ClientProfile,
    DesignerProfilePreference,
    ClientProfilePreference,
)
from users.forms import DesignerProfileForm, ClientProfileForm
from works.models import Work
from works.forms import WorkForm
from django.contrib.auth import get_user_model
from reviews.models import Review
from django.db.models import Avg
from payments.models import Wallet, Transaction

#Home view
def homepage_view(request):
    works = Work.objects.filter(is_completed=True)

    return render(request, 'home.html', {"works": works})

#About site view
def about(request):

    return render(request, 'about.html')

#Dashboard views
@login_required
def dashboard_redirect(request):

    user = request.user

    if user.account_type == "DESIGNER":
        return redirect("designer_dashboard")

    elif user.account_type == "CLIENT":
        return redirect("client_dashboard")

    return redirect("home")

@login_required
def designer_dashboard(request):

    measurements = Measurement.objects.filter(designer=request.user)
    orders = Order.objects.filter(order_designer=request.user)
    wallet, _ = Wallet.objects.get_or_create(user=request.user)
    tx_withdraws = Transaction.objects.filter(user=request.user, tx_type="WITHDRAWAL")
    tx_deposits = Transaction.objects.filter(user=request.user, tx_type="DEPOSIT")

    return render(request, "designer_dashboard.html", {
            'measurements': measurements,
            'orders': orders,
            'wallet': wallet,
            'tx_withdraws': tx_withdraws,
            'tx_deposits': tx_deposits,
        }
        )

@login_required
def client_dashboard(request):

    user_measurements = ClientMeasurement.objects.filter(user=request.user)
    orders = Order.objects.filter(order_maker=request.user)
    wallet, _ = Wallet.objects.get_or_create(user=request.user)
    tx_deposits = Transaction.objects.filter(user=request.user, tx_type="DEPOSIT")
    tx_withdraws = Transaction.objects.filter(user=request.user, tx_type="WITHDRAWAL")
    tx_orders = Transaction.objects.filter(user=request.user, tx_type="PAY ORDER")

    return render(request, "client_dashboard.html", {
        "user_measurements": user_measurements,
        "orders": orders,
        "wallet": wallet,
        "tx_deposits": tx_deposits,
        "tx_withdraws": tx_withdraws,
        "tx_orders": tx_orders,
    }
    )

#Profile views
@login_required
def profile_redirect(request):

    user = request.user

    if user.account_type == "DESIGNER":
        return redirect('designer_profile')
    if user.account_type == "CLIENT":
        return redirect('client_profile')
        
    return redirect('home')

#client profile edit
@login_required
def client_profile_edit(request):

    #initializing vars to disable UnboundLocalError
    form = None
    profile, created = ClientProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":

        form = ClientProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            return redirect("client_profile")
        
    else:
        form = ClientProfileForm(instance=profile)

    return render(request, "client_profile_edit.html", {"form": form})
    

#designer profile edit
@login_required
def designer_profile_edit(request):

    #initializing vars to disable UnboundLocalError
    form = None
    profile, created = DesignerProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":

        form = DesignerProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            return redirect("designer_profile")

    else:
        form = DesignerProfileForm(instance=profile)

    return render(request, "designer_profile_edit.html", {"form": form})

#public designer profile view
@login_required
def public_designer_profile(request, username):
    designer = get_object_or_404(get_user_model(), username=username)
    designer_profile = get_object_or_404(DesignerProfile, user=designer)
    works = Work.objects.filter(owner=designer)

    reviews = Review.objects.filter(designer=designer)

    average_rating = reviews.aggregate(
        Avg("rating")
    )["rating__avg"]

    return render(
        request, 
        'public_designer_profile.html', 
        {
            "profile": designer_profile, 
            "works": works,
            "reviews": reviews,
            "average_rating": average_rating
        }
    )

#public client profile
@login_required
def public_client_profile(request, username):
    client = get_object_or_404(get_user_model(), username=username)
    client_profile = get_object_or_404(ClientProfile, user=client)
    measurements = ClientMeasurement.objects.filter(user=client)

    return render(
        request,
        "public_client_profile.html",
        {
            "profile": client_profile,
            "measurements": measurements,
        }
    )

#designer personal profile
@login_required
def designer_personal_profile(request):
    
    works = Work.objects.filter(owner=request.user)

    return render(request, "designer_profile.html", {"works": works})

#client personal profile
def client_personal_profile(request):

    return render(request, "client_profile.html")

#list of customers
@login_required
def clients(request):
    orders = Order.objects.filter(order_designer=request.user)
    total_orders = orders.count()

    #get clients total [no duplicates]
    clients = []
    for client in orders:
        clients.append(client.order_maker.username)

    #Remove duplicates
    all_clients = set(clients)
    total_clients = len(all_clients)

    return render(request, "my_clients.html", {
        "all_clients": all_clients, 
        "total_orders": total_orders,
        "total_clients": total_clients,
        }
        )

#list of designers
@login_required
def designers(request):
    orders = Order.objects.filter(order_maker=request.user)
    total_orders = orders.count()

    #get clients total [no duplicates]
    designers = []
    for designer in orders:
        designers.append(designer.order_designer.username)

    #Remove duplicates
    all_designers = set(designers)
    total_designers = len(all_designers)

    return render(request, "my_designers.html", {
        "all_designers": all_designers, 
        "total_orders": total_orders,
        "total_designers": total_designers,
        }
        )
    
