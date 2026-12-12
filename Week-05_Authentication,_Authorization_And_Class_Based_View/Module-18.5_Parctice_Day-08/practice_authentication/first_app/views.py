from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistrationForm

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
