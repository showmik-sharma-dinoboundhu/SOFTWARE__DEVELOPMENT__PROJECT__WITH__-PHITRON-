from django import forms
# from .models import author
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, UserChangeForm



# Before Built-In Function:
# class authorForm(forms.ModelForm):
#     class Meta:
#         model = author
#         fields = '__all__'


# After Built-In Functions:
class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(widget=forms.TextInput(attrs={'id' :'required' }))
    last_name = forms.CharField(widget=forms.TextInput(attrs={'id' :'required' }))
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']



# User Change Form:
class ChangeUserForm(UserChangeForm):
    password = None
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']