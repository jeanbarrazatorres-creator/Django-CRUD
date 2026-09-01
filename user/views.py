from django.shortcuts import render
from django.views import View 
from django.views.generic import CreateView
from django.urls import reverse_lazy 
from .models import Usuarios 
from .forms import UsuarioForm, LoginForm, UsuarioStaff
from django.contrib.auth.views import LoginView
from django.contrib.auth import login

class UsuarioCreateView(CreateView):
    model = Usuarios
    form_class = UsuarioForm
    template_name = "registrarte.html"
    success_url = reverse_lazy("home")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response
    
class UserLoginView(LoginView):
    template_name = "Login.html"
    authentication_form = LoginForm

class UserStaffView(CreateView):
    model = Usuarios
    form_class = UsuarioStaff
    template_name = "staff.html"
    success_url = reverse_lazy("admin")

    def form_valid(self, form):
        user = form.save(commit = False)
        user.is_staff = True
        user.save()
        return super().form_valid(form)

    
    

