from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
# Create your models here.


class Product(models.Model):

    image = models.ImageField(upload_to="products/")
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField(max_length=300) 
    created_at = models.DateTimeField(auto_now_add=True)
    stock = models.PositiveIntegerField(default=0)
    slug = models.SlugField(max_length=250, unique=True, blank=True)


    def save(self, *args, **kwargs):
    
     if not self.slug:
         base_slug = slugify(self.name, allow_unicode=True)
         self.slug = base_slug
    
         count = 2
    
         while Product.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
             self.slug = f"{base_slug}-{count}"
             count += 1
    
     return super().save(*args, **kwargs)
    def __str__(self):
        return self.name


class Comment(models.Model):

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    text = models.TextField(max_length=300,)

    def __str__(self):   
        return self.text[:30] + ("..." if len(self.text) > 30 else "")


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    class  Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'product'],
                name="constraints_like"
            )
        ]
    def __str__(self):
        return super().__str__()