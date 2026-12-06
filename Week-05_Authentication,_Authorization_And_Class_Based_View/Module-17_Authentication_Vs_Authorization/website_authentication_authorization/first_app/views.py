from django.shortcuts import render, redirect
from . forms import RegisterForm, ChangeUserData
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, SetPasswordForm
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash # type: ignore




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
    # Authenticate user direct go to profile page not Signup page:
    # jodi authinticate na hoy:
    if not request.user.is_authenticated: 
        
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
    
    # ar jodi authenticate hoy:
    else:
        return redirect('profile')
    
    


# login page:
def userLogin(request):
    # Authenticate user direct go to profile page not login page:
    # Jodi authenticate na hoy:
    if not request.user.is_authenticated:   
        
        # Login Page Form:
        if request.method == "POST":
            form = AuthenticationForm(request=request, data = request.POST)
            if form.is_valid():
                username = form.cleaned_data['username']
                userpass = form.cleaned_data['password']
                user = authenticate(username = username, password = userpass) # check kortechi user DB te  ache ki na
                if username is not None:
                    login(request, user) # type: ignore
                    return redirect('profile') #profile page e redirect korbe
                    
        else:
            form = AuthenticationForm()
            
        return render(request, 'login.html', {"form" : form})
    
    # Ar jodi authenticate hoy:
    else:
        return redirect('profile')
    




# profile page
def profile(request):
    # Only for profile:
        # if request.user.is_authenticated:
        #     return render(request, 'profile.html', {'user' : request.user})
        # else:
        #     return redirect('login')
    
    
    
# User Data Change/ Update on Profile:
    # Authenticate user direct go to profile page not Signup page:
        # jodi authinticate hoy:
        if request.user.is_authenticated: 
            
            # submit btn work:
            # Post hole:
            if request.method == "POST":
                form = ChangeUserData(request.POST, instance = request.user)
                if form.is_valid():
                    # Submition messages color:
                    messages.success(request, "Account Updated Successfully")
                    
                    
                    # Commanding Tags in forms will show after submit:
                        # messages.success(request, "Account Created Successfully")
                        # messages.warning(request, "Warning")
                        # messages.info(request, "Information")
                    
                    form.save()
                    # form.save(commit=False)
                    # print(form.cleaned_data)
                    return redirect('profile')
                    
            # Get btn hole:
            else:
                form = ChangeUserData(instance = request.user)
            
            
            
            # form register:
            # form = RegisterForm()
            
            return render(request, 'profile.html', {"form" : form})
        
        # ar jodi authenticate na hoy:
        else:
            return redirect('profile')


        


# Logout button work:
def userLogout(request):
    logout(request)
    return redirect('login')






# Change Password:
def passChange(request):
    # Authenticate user direct go to profile-->change_Password page not login page:
    # Jodi authenticate hoy:
    if request.user.is_authenticated:   
        if request.method == "POST":
            form = PasswordChangeForm(user=request.user, data = request.POST)
            if form.is_valid():
                form.save()
                # update_session_auth_hash(request, form.cleaned_data['user'])  #Password Update korbe
                
                # only data:
                update_session_auth_hash(request, request.user)    #Password Update Korbe.
                return redirect('profile')
        
        else:
            form = PasswordChangeForm(user=request.user)
        return render(request, "passchange.html", {"form" : form})
    
    # ar jodi authenticate na hoy:
    else:
        return redirect('login')



# Change Password Without Old Password:
def passChangewithout(request):
    # Authenticate user direct go to profile page not login page:
    # Jodi authenticate hoy:
    if request.user.is_authenticated:   
        if request.method == "POST":
            form = SetPasswordForm(user=request.user, data = request.POST)
            if form.is_valid():
                form.save()
                # update_session_auth_hash(request, form.cleaned_data['user'])  #Password Update korbe
                
                # only data:
                update_session_auth_hash(request, request.user)    #Password Update Korbe.
                return redirect('profile')
        
        else:
            form = SetPasswordForm(user=request.user)
        return render(request, "passchange.html", {"form" : form})
    
    # ar jodi authenticate na hoy:
    else:
        return redirect("login")
    
    
    
    
    
# Change/ Update user data:
def changeUserdata(request):
    # Authenticate user direct go to profile page not Signup page:
    # jodi authinticate hoy:
    if request.user.is_authenticated: 
        
        # submit btn work:
        # Post hole:
        if request.method == "POST":
            form = ChangeUserData(request.POST, instance = request.user)
            if form.is_valid():
                # Submition messages color:
                messages.success(request, "Account Updated Successfully")
                
                
                # Commanding Tags in forms will show after submit:
                    # messages.success(request, "Account Created Successfully")
                    # messages.warning(request, "Warning")
                    # messages.info(request, "Information")
                
                form.save()
                # form.save(commit=False)
                print(form.cleaned_data)
                
        # Get btn hole:
        else:
            form = ChangeUserData()
        
        
        
        # form register:
        # form = RegisterForm()
        
        return render(request, 'signup.html', {"form" : form})
    
    # ar jodi authenticate na hoy:
    else:
        return redirect('signup')