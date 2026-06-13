from django.urls import path
from .views import (
    homepage_view,
    about, 
    dashboard_redirect, 
    designer_dashboard,
    client_dashboard,
    profile_redirect,
    designer_profile_edit,
    client_profile_edit,
    public_client_profile,
    public_designer_profile,
    designer_personal_profile,
    client_personal_profile,
    clients,
    designers,
) 

urlpatterns = [
    path('', homepage_view, name='home'),
    path('about/', about, name='about'),
    #dashboard
    path('dashboard/', dashboard_redirect, name="dashboard"),
    path('designer/dashboard/', designer_dashboard, name="designer_dashboard"),
    path('client/dashboard/', client_dashboard, name="client_dashboard"),
    #profile
    path('profile/', profile_redirect, name="profile"),

    path("clients/profile/<str:username>/", public_client_profile, name="public_client_profile"),
    path('designers/profile/<str:username>/', public_designer_profile, name="public_designer_profile"),
    path('designer/profile/', designer_personal_profile, name="designer_profile"),
    path('client/profile/', client_personal_profile, name="client_profile"),

    path('designer/profile_edit/', designer_profile_edit, name="designer_profile_edit"),
    path('client/profile_edit/', client_profile_edit, name="client_profile_edit"),

    path('clients/', clients, name="my_clients"),
    path('designers/', designers, name="my_designers"),
]

