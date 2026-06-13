from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def client_settings(request):

    return render(request, 'settings/client_settings.html')

@login_required
def designer_settings(request):

    return render(request, 'settings/designer_settings.html')

