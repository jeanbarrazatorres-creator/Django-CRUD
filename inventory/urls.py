from django.urls import path 
from .views import InventarioView

urlpatterns = [
    path("catalogo/",InventarioView.as_view(), name = "catalogo")
]