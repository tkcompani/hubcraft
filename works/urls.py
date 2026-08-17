from django.urls import path
from .views import (
        work_new, 
        work_detail,
        public_work_detail,
        work_edit,
        works,
    )

urlpatterns = [
    path('new/', work_new, name="work_new"),
    path('detail/<int:pk>/', work_detail, name="work_detail"),#only work owner sees this
    path('pub_detail/<int:pk>/', public_work_detail, name="public_work_detail"),#what every one sees
    path('edit/<int:pk>/', work_edit, name="work_edit"),
    path('all/', works, name="work_list"),
]

