from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Product, Category


def product_list(request, category_slug=None):
    products_qs = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    category = None
    query = request.GET.get("q")

    # ===== Category filter =====
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products_qs = products_qs.filter(category=category)

    # ===== Search =====
    if query:
        products_qs = products_qs.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    # ===== Pagination (ONLY on home page) =====
    if category_slug is None:
        paginator = Paginator(products_qs, 2)  # تعداد محصول در هر صفحه
        page_number = request.GET.get("page")
        products = paginator.get_page(page_number)
        is_paginated = True
    else:
        products = products_qs
        is_paginated = False

    return render(
        request,
        "products/product_list.html",
        {
            "products": products,
            "categories": categories,
            "category": category,
            "query": query,
            "is_paginated": is_paginated,
        }
    )


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    return render(
        request,
        "products/detail.html",
        {
            "product": product,
        }
    )