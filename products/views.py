from django.shortcuts import render, get_object_or_404
from .models import Product

# Create your views here.



def products(request):

    context = {
        
        'products' : Product.objects.all(),

    }

    return render(request, 'products/products.html', context)
# Create your views here.


def product_detail(request, slug):

    product = get_object_or_404(Product.objects,slug=slug)
    
    context = {
        "product_name" : product.name,
        "product_image" : product.image, 
        "product_price" : product.price, 
        "product_description" : product.description,

    }        
    return render(request, 'products/product_detail.html', context)
    
    
     
    