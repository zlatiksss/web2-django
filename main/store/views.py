from django.shortcuts import render
from .models import Cart


def home_list(request):
    return render(request,'store/home.html')

def carts_list(request):
    carts = Cart.objects.select_related("customer").prefetch_related("products").order_by("-created_at")
    return render(request, "store/partials/carts.html", {"carts": carts})
    

    