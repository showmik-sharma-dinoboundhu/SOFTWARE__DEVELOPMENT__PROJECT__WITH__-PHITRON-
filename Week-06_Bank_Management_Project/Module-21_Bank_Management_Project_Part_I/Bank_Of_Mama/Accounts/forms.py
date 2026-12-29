from django.contrib.auth.forms import UserCreationForm
from .constants import ACCOUNT_TYPE, GENDER_TYPE
from django import forms
from django.contrib.auth.models import User
from .models import userBankaccounts, userAddress




class userRegistrationform(UserCreationForm):
    birth_date = forms.DateField(widget=forms.DateInput(attrs={"type" : "date"}))
    gender = forms.CharField(max_length=10, choices=GENDER_TYPE)
    street_address = forms.CharField(max_length=100)
    city = forms.CharField(max_length=100)
    postal_code = forms.IntegerField()
    country = forms.CharField(max_length=100)
    
    # User model Form:
    class Meta:
        model = User
        fields = ["username", "password1", "password2", "first_name", "last_name", "email", "account_type", "birth_date", "gender", "postal_code", "city", "street_address", "country"]
    
    
    # data jate bhinno bhinno fun e store na kore ekta fun e store tai:
    def save(self, commit=True):
        user = super().save(commit=False)
        if commit == True:
            user.save()     #user model e data save korlam
            
            
            # baki 2 model gulo te data save korbo:
            account_type = self.cleaned_data.get("account_type")
            gender = self.cleaned_data.get("gender")
            postal_code = self.cleaned_data.get("postal_code")
            country = self.cleaned_data.get("country")
            birth_date = self.cleaned_data.get("birth_date")
            city = self.cleaned_data.get("city")
            street_address = self.cleaned_data.get("street_address")
            
            
            
            userAddress.objects.create(
                user = user,
                postal_code = postal_code,
                country = country,
                city = city,
                street_address = street_address
            )
            
            
            userBankaccounts.objects.create(
                user = user,
                account_type = account_type,
                gender = gender,
                birth_date = birth_date,
                account_no = 1000000002 + user.id,
            )
        return user