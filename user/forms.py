from django.forms import ModelForm 
from django import forms 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Usuarios


class UsuarioForm(UserCreationForm):
    class Meta: 
        model = Usuarios
        fields = ["username", "last_name", "email"]

class UsuarioStaff(UserCreationForm):
    class Meta:
        model = Usuarios
        fields = ["username", "last_name", 'email']


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label = "Usuario",
        widget = forms.TextInput(attrs = {
            "class": "form-control",
            "placeholder": "Usuario"
        })
    )
    password = forms.CharField(
        label = "Contraseña",
        widget = forms.PasswordInput(attrs= {
            "class": "form-control",
            "placeholder": "Contraseña"
        })
    )


