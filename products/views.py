from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product

def product_list(request):
    query = request.GET.get('q')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    available = request.GET.get('available')

    products = Product.objects.all()

    # Search
    if query:
        products = products.filter(Q(name__icontains=query) | Q(brand__icontains=query))

    # Price filter
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Availability filter
    if available in ['true', 'false']:
        products = products.filter(is_available=(available == 'true'))

    # Pagination
    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'total_results': products.count(),
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
        'available': available,
    }
    return render(request, 'products/product_list.html', context)
