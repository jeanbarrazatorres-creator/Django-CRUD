from django.shortcuts import render
from django.views import View 
from django.views.generic import CreateView
from django.urls import reverse_lazy 
from .models import Usuarios 
from .forms import UsuarioForm

class UsuarioCreateView(CreateView):
    model = Usuarios
    form_class = UsuarioForm
    template_name = "registrarte.html"
    success_url = reverse_lazy("home")
    

