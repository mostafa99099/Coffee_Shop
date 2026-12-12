from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Comment, Like

# Create your views here.



def products(request):

    context = {
        
        'products' : Product.objects.all(),

    }

    return render(request, 'products/products.html', context)
# Create your views here.


def product_detail(request, slug):


    product = get_object_or_404(Product, slug=slug)
    likes_count = Like.objects.filter(product=product).count()
    product_url = request.build_absolute_uri()   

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
        "product_slug": product.slug,
        "likes_count": likes_count,
        "product_url": product_url,
        'product_created_at':product.created_at,
        'product_stock':product.stock,
        }

    return render(request, "products/product_detail.html", context)
def like_product(request, slug):

    product = get_object_or_404(Product, slug=slug)

    if request.method == 'POST':

        if request.user.is_authenticated:

            like, created = Like.objects.get_or_create(
                product=product,
                user=request.user
            )

            if not created:
                like.delete()

            return redirect('product_detail', slug=slug)

        else:
            return redirect('login')

    return redirect('product_detail', slug=slug)