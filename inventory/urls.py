from django.urls import path 
from .views import InventarioView, AddInventarioView,UpDateInventarioView, AdminUpDateView, DeleteInventarioView

urlpatterns = [
    path("catalogo/",InventarioView.as_view(), name = "catalogo"),
    path("inventario/",AddInventarioView.as_view(), name = "inventario"), 
    path("editar/<int:pk>/",UpDateInventarioView.as_view(), name = "editar"), 
    path("editar/", AdminUpDateView.as_view(), name = "update"),
    path("delate/<int:pk>/", DeleteInventarioView.as_view(), name = "delate"),
]