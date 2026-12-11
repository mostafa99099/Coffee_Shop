from django.urls import path
from . import views


urlpatterns = [
    path("", views.products, name="products"),
    path("product/<str:slug>/", views.product_detail, name="product_detail"),
    path('like_product/<str:slug>/', views.like_product, name="like_product")
]