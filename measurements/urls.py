from django.urls import path
from .views import (
    measurement_new_view, 
    client_measurement_new_view, 
    measurements_view, 
    client_measurements_view,
)

app_name = "measurements"

urlpatterns = [
    path('new/<str:username>/', measurement_new_view, name="add_measurement"),
    path('user/new/', client_measurement_new_view, name="add_cm"),
    path('designer/', measurements_view, name="m_list"),
    path('userList/', client_measurements_view, name="user_list"),
]

