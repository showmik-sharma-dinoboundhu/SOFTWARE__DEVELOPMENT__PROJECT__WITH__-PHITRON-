from django.db import models
from django.contrib.auth.models import User
from .constants import ACCOUNT_TYPE, GENDER_TYPE

# Create your models here.

# Accounts Models:
# # Constants:
# # choices type:
# ACCOUNT_TYPE = (
#     # ("user", "backend") 
#     ("Savings", "Savings"),
#     ("Current", "Current"),
# )

# # gender type:
# GENDER_TYPE = (
#     ("Male", "Male"),
#     ("Female", "Female"),
# )


class userBankaccounts(models.Model):
    user = models.OneToOneField(User, related_name="Account", on_delete=models.CASCADE)
    account_type = models.CharField(max_length=10, choices=ACCOUNT_TYPE)
    account_no = models.IntegerField(unique=True)
    birth_date = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_TYPE)
    initial_deposite_date = models.DateField(auto_now=True)
    balance = models.DecimalField(default=0, max_digits=12, decimal_places=2)
    
    
    # for name show:
    def __str__(self):
        return str(self.account_no)
    
    
    
# address handle
class userAddress(models.Model):
    user = models.OneToOneField(User, related_name="Address", on_delete=models.CASCADE)
    street_address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    postal_code = models.IntegerField()
    country = models.CharField(max_length=100)
    
    # for name show:
    def __str__(self):
        return self.user.email
    