from django.urls import path
from . import views

app_name = "cart"

urlpatterns = [
    path("", views.cart_page, name="detail"),
    path("items/", views.cart_items, name="items"),
    path("add/", views.add_to_cart, name="add"),
    path("remove/", views.remove_from_cart, name="remove"),

    path("checkout/", views.checkout_page, name="checkout"),
    path("create-order/", views.create_order, name="create_order"),
    path("success/", views.order_success, name="order_success"),
]