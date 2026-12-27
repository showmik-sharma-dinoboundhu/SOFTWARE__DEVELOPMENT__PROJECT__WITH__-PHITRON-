from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("getCookies/", views.getCookies),
    path("deleteCookies/", views.deleteCookies),
]
