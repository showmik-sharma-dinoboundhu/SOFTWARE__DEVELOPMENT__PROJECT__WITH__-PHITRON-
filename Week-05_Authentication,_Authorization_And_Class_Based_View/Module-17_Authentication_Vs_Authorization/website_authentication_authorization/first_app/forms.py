from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegisterForm(UserCreationForm):
    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']