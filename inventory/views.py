from django.shortcuts import render
from django.urls import reverse_lazy 
from django.views.generic import ListView
from .models import Inventory 

class InventarioView(ListView):
    model = Inventory 
    template_name = "Inventory.html"
    context_object_name = "producto"

