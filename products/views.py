from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Comment

# Create your views here.



def products(request):

    context = {
        
        'products' : Product.objects.all(),

    }

    return render(request, 'products/products.html', context)
# Create your views here.


def product_detail(request, slug):

    product = get_object_or_404(Product, slug=slug)

    if request.method == "POST":

        if request.user.is_authenticated:

            comment_text = request.POST.get("comment_text", "").strip()

            if comment_text:
                Comment.objects.create(
                    user=request.user,
                    product=product,
                    text=comment_text
                )

            return redirect("product_detail", slug=slug)

        else:
            return redirect("login")

    comments = Comment.objects.filter(product=product)

    context = {
        "product_name": product.name,
        "product_image": product.image,
        "product_price": product.price,
        "product_description": product.description,
        "comments": comments,
    }

    return render(request, "products/product_detail.html", context)

    
     
    