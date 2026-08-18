from django.forms import ModelForm 
from django.contrib.auth.forms import UserCreationForm 
from .models import Usuarios


class UsuarioForm(UserCreationForm):
    class Meta: 
        model = Usuarios
        fields = ["username", "last_name", "email"]


