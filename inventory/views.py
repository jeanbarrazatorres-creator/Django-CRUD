from django.shortcuts import render
from django.urls import reverse_lazy 
from django.views.generic import ListView, UpdateView, CreateView, DeleteView 
from .models import Inventory 
from .forms import AddInventory 

class InventarioView(ListView):
    model = Inventory 
    template_name = "Inventory.html"
    context_object_name = "producto"

class AddInventarioView(CreateView):
    model = Inventory
    form_class = AddInventory 
    template_name = "AddInventory.html"
    success_url = reverse_lazy("inventario")

class UpDateInventarioView(UpdateView):
    model = Inventory
    template_name = "UpdateInventory.html"
    fields = ["name", "price", "stock", "description"]
    success_url = reverse_lazy("update")

class AdminUpDateView(ListView):
    model = Inventory
    template_name = "AdminUpdate.html"
    context_object_name = "productos"

class DeleteInventarioView(DeleteView):
    model = Inventory
    template_name = "DeleteInventory.html"
    success_url = reverse_lazy("delete")