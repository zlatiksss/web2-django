from django.urls import path
from . import views

app_name = "store"
urlpatterns = [
    path("", views.home_list, name="home"),
    path("carts/", views.carts_list, name="carts_list"),
]



