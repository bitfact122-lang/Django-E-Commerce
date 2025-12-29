from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("create/", views.order_create, name="create"), 
    path("checkout/", views.order_create, name="checkout"),  
    path("success/", views.order_success, name="success"),  
    path("my/", views.user_orders, name="user_orders"),  
    path("<int:order_id>/", views.order_detail, name="detail"),  
]
