from django.urls import path 
from .views import UsuarioCreateView, UserLoginView, UserStaffView
from django.contrib.auth.views import LogoutView

urlpatterns = [
path("Usuarios/",UsuarioCreateView.as_view(), name = "registrarte"),
path("Login/", UserLoginView.as_view(), name = "login"),
path("logout/", LogoutView.as_view(), name = "logout"),
path("staff/", UserStaffView.as_view(), name = "staff"),
]