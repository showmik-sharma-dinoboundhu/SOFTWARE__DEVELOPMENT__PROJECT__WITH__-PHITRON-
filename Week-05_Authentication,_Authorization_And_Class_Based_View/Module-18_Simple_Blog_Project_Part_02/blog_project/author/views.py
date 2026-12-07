from django.shortcuts import render, redirect
from .import forms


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
def register(request):
    # Backend work ----> Author er form er data save
    # POST request hole:
    if request.method == "POST":
        registerForm = forms.RegistrationForm(request.POST)
        if registerForm.is_valid():
            registerForm.save()
            return redirect('register')
    
    # GET request hole:
    else:
       registerForm = forms.RegistrationForm()    
       
         
    return render(request, 'register.html', {'form' : registerForm}) 