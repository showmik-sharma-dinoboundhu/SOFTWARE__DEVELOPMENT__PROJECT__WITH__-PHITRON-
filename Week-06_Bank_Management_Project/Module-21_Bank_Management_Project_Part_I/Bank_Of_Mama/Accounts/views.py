from django.shortcuts import render

# FormView:
from django.views.generic import FormView

# form_class:
from .forms import userRegistrationform

# login:
from django.contrib.auth import login


# Create your views here.
class userRegistrationView(FormView):
    template_name = ""
    form_class = userRegistrationform
    success_url = ""
    
    
    def form_valid(self, form):
        user = form.save()
        login(user)
        return super().form_valid(form) #form_valid fun call hobe jodi sob thik thake.