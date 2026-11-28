from django.shortcuts import render
from . forms import RegisterForm

# Create your views here.
def home(request):
    # submit btn work:
    # Post hole:
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save(commit=False)
            
    # Get btn hole:
    else:
        form = RegisterForm()
    
    
    
    # form register:
    # form = RegisterForm()
    
    return render(request, 'home.html', {"form" : form})