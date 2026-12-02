from django.shortcuts import render
from . forms import RegisterForm
from django.contrib import messages


# Create your views here.
def home(request):
    # submit btn work:
    # Post hole:
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Submition messages color:
            messages.success(request, "Account Created Successfully")
            
            
            # Commanding Tags in forms will show after submit:
                # messages.success(request, "Account Created Successfully")
                # messages.warning(request, "Warning")
                # messages.info(request, "Information")
            
            form.save()
            # form.save(commit=False)
            print(form.cleaned_data)
            
    # Get btn hole:
    else:
        form = RegisterForm()
    
    
    
    # form register:
    # form = RegisterForm()
    
    return render(request, 'home.html', {"form" : form})




# signup page:
def signup(request):
    # submit btn work:
    # Post hole:
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Submition messages color:
            messages.success(request, "Account Created Successfully")
            
            
            # Commanding Tags in forms will show after submit:
                # messages.success(request, "Account Created Successfully")
                # messages.warning(request, "Warning")
                # messages.info(request, "Information")
            
            form.save()
            # form.save(commit=False)
            print(form.cleaned_data)
            
    # Get btn hole:
    else:
        form = RegisterForm()
    
    
    
    # form register:
    # form = RegisterForm()
    
    return render(request, 'signup.html', {"form" : form})