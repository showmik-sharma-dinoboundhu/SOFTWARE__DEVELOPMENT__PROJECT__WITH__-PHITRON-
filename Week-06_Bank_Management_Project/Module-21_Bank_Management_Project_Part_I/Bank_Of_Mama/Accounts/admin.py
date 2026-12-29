from django.contrib import admin
from .models import userBankaccounts, userAddress

# Register your models here.
admin.site.register(userBankaccounts)
admin.site.register(userAddress)