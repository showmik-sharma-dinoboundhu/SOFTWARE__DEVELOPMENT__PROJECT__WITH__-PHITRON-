
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('signup/', views.signup, name='signup'),
    path('profile/', views.profile, name='profile'),
    path('login/', views.userLogin, name="login"),
    path('logout/', views.userLogout, name="logout"),
    path('passchange/', views.passChange, name="passchange"),
    path('passchange/', views.passChange, name="passchange"),
    path('passchangewithout/', views.passChangewithout, name="passchangewithout"),
]