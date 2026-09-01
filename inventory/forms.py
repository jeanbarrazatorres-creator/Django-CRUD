from django.forms import ModelForm 
from django import forms 
from .models import Inventory 

class AddInventory(ModelForm):
    class Meta:
        model = Inventory 
        fields = ["name", "price", "stock", "description"]
        