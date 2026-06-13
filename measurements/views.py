from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, ListView
from .forms import CreateMeasurementForm, ClientMeasurementForm
from .models import Measurement, ClientMeasurement
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required

@login_required
def measurement_new_view(request, username):
    client = get_object_or_404(get_user_model(), username=username)

    if request.method == 'POST': 
        form = CreateMeasurementForm(request.POST)
        if form.is_valid():
            measurement = form.save(commit=False)
            measurement.designer = request.user
            measurement.client = client
            measurement.save()
            return redirect('dashboard')
    else:
        form = CreateMeasurementForm()
    return render(request, "measurement/measurement_new.html", {"form": form})

@login_required
def measurements_view(request):
    measurements = Measurement.objects.filter(designer=request.user)
    total = measurements.count()
    return render(request, "measurement/m_list.html", {"measurements": measurements, "total": total})

@login_required
def client_measurement_new_view(request):

    if request.method == "POST":
        form = ClientMeasurementForm(request.POST)

        if form.is_valid():
            measurement = form.save(commit=False)
            measurement.user = request.user
            measurement.save()

            return redirect("measurements:user_list")
    
    else:
        form = ClientMeasurementForm()

    return render(request, "measurement/client_measurement.html", {"form": form})

@login_required
def client_measurements_view(request):
    c_measurements = ClientMeasurement.objects.filter(user=request.user)
    total = c_measurements.count()
    return render(request, "measurement/cm_list.html", {"measurements": c_measurements, "total": total})

