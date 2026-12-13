from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout

# Create your views here.
def home(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            messages.success(request,"Account Created Successfully")
            form.save()
            print(form.cleaned_data)
            
    else:
        form = RegistrationForm()    
    
    return render(request, "home.html", {"form" : form})


def signup(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            messages.success(request,"Account Created Successfully")
            form.save()
            print(form.cleaned_data)
            
    else:
        form = RegistrationForm()    
    
    return render(request, "signup.html", {"form" : form})


def userlogin(request):
    if request.method == "POST":
        form = AuthenticationForm(request=request, data = request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            userpass = form.cleaned_data['password']
            user = AuthenticationForm(username = username, userpass = userpass)
            if username is not None:
                login(request, user) # type: ignore
            return redirect("profile")
        
    else:
        form = AuthenticationForm()
        return render(request, "login.html", {"form" : form})


def profile(request):
    return render(request, "profile.html", {"user" : request.user})