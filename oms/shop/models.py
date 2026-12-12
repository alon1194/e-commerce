from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
from userauth.models import Custumer
from django.utils import timezone





class Address(models.Model):
    Address_ID = models.AutoField(primary_key=True)
    Street = models.CharField(max_length = 50)
    City = models.CharField(max_length = 50 )
    State = models.CharField(max_length = 50)
    Zip_code = models.CharField(max_length = 10)
    Country = models.CharField()
    Custumer = models.ForeignKey(
    Custumer,
    on_delete=models.CASCADE,
    related_name="addresses",
    null=True,
    blank=True
)



    def __str__(self): 
        return f"{self.Street},{self.City} {self.Country}"
    
    class meta: 
        ordering = [ 'City']
        

class Category(models.Model): 
    id = models.AutoField(primary_key = True)
    category_name = models.CharField(max_length = 150, unique = True ,
    verbose_name = "category name ", 
    null=True,
    blank=True)
    category_slug = models.SlugField(unique = True, max_length = 150,  null=True,
    blank=True  )

    def __str__(self): 
        return self.category_name
    def save (self, *args, **kwargs):
        self.category_slug = slugify (self.category_name)
        return super().save(*args, **kwargs)

class Product(models.Model):
    product_id = models.AutoField(primary_key = True)   
    product_name = models.CharField(max_length = 150 , unique = True,   null=True,
    blank=True) 
    product_slug = models.SlugField(max_length = 150, unique = True , blank = True,   null=True)
    category = models.ForeignKey(Category, on_delete = models.CASCADE, related_name = 'products')
    description = models.TextField(blank = True )
    Image = models.ImageField( upload_to='profile_image/',null = True, blank = True)
    price = models.DecimalField(max_digits = 10 , decimal_places = 3)
    stock = models.IntegerField()
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    def save (self, *args, **kwargs):
        self.product_slug = slugify(self.product_name)
        return super().save(*args, **kwargs)
    def __str__(self):
        return self.product_name


class ProductColor(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="colors"
    )
    color = models.CharField(max_length=50)
    swatch_image = models.ImageField(
        upload_to="color_swatches/",
        null=True,
        blank=True
    )
   
    def __str__(self):
        return f"{self.product.product_name} - {self.color}"
    
    
#for adding multiple image for same color
class ProductColorImage(models.Model):
    product_color = models.ForeignKey(
        ProductColor,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return f"{self.product_color} - Image {self.pk}"
    
    
        
    
    
    
    
    
    
    
    
class ProductVariant(models.Model):
    product_color = models.ForeignKey(
        ProductColor,
        on_delete=models.CASCADE,
        related_name="variants"
    )

    size = models.CharField(max_length=10)
    stock = models.PositiveIntegerField()
    def __str__(self):
        return f"{self.product_color.product.product_name} - {self.product_color.color} - {self.size}"
    
    
    
class Product_images(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="varaint_images"
    )
 
    variant_image = models.ImageField(upload_to="variant_products_images/")
    def __str__(self):
        return f"{self.product.product_name}"
    
    