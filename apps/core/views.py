from django.shortcuts import render, get_object_or_404
from apps.products.models import Product, Category
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

def home(request):
    # گرفتن همه محصولات فعال
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()

    # Pagination
    paginator = Paginator(products, 9)  # 9 محصول در هر صفحه
    page_number = request.GET.get('page')
    try:
        products_page = paginator.page(page_number)
    except PageNotAnInteger:
        products_page = paginator.page(1)
    except EmptyPage:
        products_page = paginator.page(paginator.num_pages)

    return render(request, "core/home.html", {
        "products": products_page,
        "categories": categories,
    })


def contact_view(request):
    """Contact Us page"""
    return render(request, "core/contact.html")


def faq_view(request):
    """Frequently Asked Questions (FAQ) page"""
    return render(request, "core/faq.html")
