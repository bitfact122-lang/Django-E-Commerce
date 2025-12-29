from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, OrderItem
from apps.cart.cart import Cart

def checkout(request):
    cart = Cart(request)
    if not cart:
        return redirect("products:list")

    if request.method == "POST":
        # ثبت سفارش
        ...
        return redirect("orders:user_orders")
    
    return render(request, "orders/checkout.html", {"cart": cart})

@login_required
def order_create(request):
    cart = Cart(request)

    if len(cart.cart) == 0:
        return redirect("products:list")

    if request.method == "POST":
        order = Order.objects.create(user=request.user)

        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item["product"],
                price=item["price"],
                quantity=item["quantity"],
            )

        cart.clear()
        return redirect("orders:success")

    return render(request, "orders/checkout.html", {"cart": cart})

@login_required
def order_success(request):
    return render(request, "orders/success.html")

@login_required
def user_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "orders/user_orders.html", {
        "orders": orders
    })

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "orders/order_detail.html", {
        "order": order
    })