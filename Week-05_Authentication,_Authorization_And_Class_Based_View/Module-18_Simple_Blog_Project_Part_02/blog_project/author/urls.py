from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.userLoging, name='userLogin'),
    path('profile/', views.profile, name='profile'),
    path('profile/editProfile/', views.editProfile, name='editProfile'),  
    path('profile/editProfile/passChange/', views.passChange, name='passChange'),  
    path('logout/', views.userLogout, name='userLogout'),

]