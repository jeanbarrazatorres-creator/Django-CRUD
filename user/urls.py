from django.urls import path 
from .views import UsuarioCreateView

urlpatterns = [
path("Usuarios/",UsuarioCreateView.as_view(), name = "Usuarios"), 
]