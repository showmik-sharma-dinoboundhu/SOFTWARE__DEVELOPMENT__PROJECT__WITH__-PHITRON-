from django.shortcuts import render, redirect
from .import forms
# an authentication form import:
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login
# import messages:
from django.contrib import messages


# Before Built-In Functions:
# Create your views here.
# def add_author(request):
#     # author_form = forms.authorForm()
#     # return render(request, 'add_author.html', {'form' : author_form})
    
    
    
    
    
    
#     # Backend work ----> Author er form er data save
#     # POST request hole:
#     if request.method == "POST":
#         author_form = forms.authorForm(request.POST)
#         if author_form.is_valid():
#             author_form.save()
#             return redirect('add_author')
    
#     # GET request hole:
#     else:
#        author_form = forms.authorForm()    
       
         
#     return render(request, 'add_author.html', {'form' : author_form}) 




# After Built-In Functions:
# Page Registration:
def register(request):
    # Backend work ----> Author er form er data save
    # POST request hole:
    if request.method == "POST":
        registerForm = forms.RegistrationForm(request.POST)
        if registerForm.is_valid():
            registerForm.save()
            messages.success(request, "Account Created Successfully")
            return redirect('register')
    
    # GET request hole:
    else:
       registerForm = forms.RegistrationForm()    
       
         
    return render(request, 'register.html', {'form' : registerForm, 'type' : 'Register'}) 


# Login Page:
def userLoging(request):
    if request.method == "POST":
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            usserpass = form.cleaned_data['userpass']
            
            # user j name & pass dichhe ta authenticate ki na ta check:
            user = authenticate(username = username, usserpass = usserpass)
            
            if user is not None:
                messages.success(request, "Logged in Successfully")
                login(request, user)
                return redirect('profile')
            else:
                return redirect('register')
    
    else:
        messages.warning(request, "Login Information Incorrect")
        form = AuthenticationForm()
        return render(request, 'register.html', {'form' : form, 'type' : 'Login'})