from django.urls import path
from .views import HomeView, AdminView

urlpatterns = [
    path("", HomeView.as_view(), name = "home"),
    path("Admin/",AdminView.as_view(), name = "admin"),
]