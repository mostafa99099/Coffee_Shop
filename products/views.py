from django.shortcuts import render
from .models import Product
# Create your views here.



def products(request):

    context = {
        
        'products' : Product.objects.all(),

    }

    return render(request, 'products/products.html', context)
# Create your views here.


def product_detail(request, slug):

    context = {
        "products" : Product
    }

    return render(request, 'products/products.html', context)
