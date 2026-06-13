from django.urls import path
from .views import review_new

urlpatterns = [
    path("new/<str:designer_username>/", review_new, name="review_new"),
]
