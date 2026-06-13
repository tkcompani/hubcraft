from django.urls import path
from .views import (
        work_new, 
        work_detail,
        work_edit,
    )

urlpatterns = [
    path('new/', work_new, name="work_new"),
    path('detail/<int:pk>/', work_detail, name="work_detail"),
    path('edit/<int:pk>/', work_edit, name="work_edit"),
]

