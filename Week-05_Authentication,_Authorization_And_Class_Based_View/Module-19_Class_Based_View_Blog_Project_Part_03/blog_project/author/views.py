from django.shortcuts import render, redirect
from .import forms
# an authentication form import:
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth import authenticate, login, logout
# import messages:
from django.contrib import messages
# import login_required:
from django.contrib.auth.decorators import login_required
# Password hash type:
from django.contrib.auth import update_session_auth_hash
# Profile e post:
from posts.models import posts

# Class base view to LoginView:
from django.contrib.auth.views import LoginView

# reverse_lazy() import:
from django.urls import reverse_lazy

# Clas Base View To LogoutView:
from django.contrib.auth.views import LogoutView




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
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, "Logged in Successfully")
                return redirect('profile')

            messages.warning(request, "Login Information Incorrect")

        else:
            messages.warning(request, "Login Information Incorrect")

    return render(request, 'register.html', {
        'form': form,
        'type': 'Login'
    })




# Class base view to Login Work:
class userLoginview(LoginView):
    template_name = 'register.html'
    # success_url = reverse_lazy('profile')
    
    # Another:
    def get_success_url(self):
        return reverse_lazy('profile')

    # jodi form valid hoy:
    def form_valid(self, form):
        messages.success(self.request, 'Logged In Successful')
        return super().form_valid(form)
    
    # Jodi Fomr Invalid Hoy:
    def form_invalid(self, form):
        messages.success(self.request, 'Logged In Information Incorrect')
        return super().form_invalid(form)
    
    # data type will get:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] = 'Login'
        return context




# profile page:
@login_required
def profile(request):
    # if request.method == "POST":
    #     profileForm = forms.ChangeUserForm(request.POST, instance = request.user)
    #     if profileForm.is_valid():
    #         profileForm.save()
    #         messages.success(request, "Profile Created Successfully")
    #         return redirect('profile')
        
    # # GET request hole:
    # else:
    #    profileForm = forms.ChangeUserForm(instance = request.user)              
             
    # return render(request, 'profile.html', {'form' : profileForm, 'type' : 'profile'}) 
    
    
    
    # Post seen in profile page:
    data = posts.objects.filter(author = request.user)
    
    
    # after edit profile:
    return render(request, 'profile.html', {"data" : data}) 
    
    

# Pass Change Page:
def passChange(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Password Updated Successfully")
            
            # Password Hash: 
            update_session_auth_hash(request, form.user)
            return redirect('profile')
        
    # GET request hole:
    else:
        form = PasswordChangeForm(user=request.user)


    return render(request, 'pass_change.html', {'form' : form}) 
    
    


# Edit profile page:
@login_required
def editProfile(request):
    if request.method == "POST":
        profileForm = forms.ChangeUserForm(request.POST, instance = request.user)
        if profileForm.is_valid():
            profileForm.save()
            messages.success(request, "Profile Edited Successfully")
            return redirect('profile')
        
    # GET request hole:
    else:
       profileForm = forms.ChangeUserForm(instance = request.user)              
             
    return render(request, 'update_profile.html', {'form' : profileForm, 'type' : 'profile'}) 






# Work of Logout:
def userLogout(request):
    logout(request)
    return redirect("userLogin")