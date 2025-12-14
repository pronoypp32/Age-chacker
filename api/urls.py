from django.urls import path
from .views import check_age

urlpatterns = [
    path("check-age/", check_age),
]
