from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100,blank=True)
    description = models.TextField()
    parent_category = models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True,related_name='subcategories')
    
    def __str__(self):
        return self.name
    
class Tag(models.Model):
    CHOICES = [
        ('TRENDING','trending'),
        ('BESTSELLER','bestseller'),
        ('ECO-FRIENDLY','eco-friendly')
    ] 
    
    name = models.CharField(max_length=100,choices=CHOICES,unique=True)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name    
    
 
class Product(models.Model):
     category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products')
     name = models.CharField(max_length=100)
     price = models.DecimalField(max_digits=10,decimal_places=2)
     description = models.TextField()
     tag = models.ManyToManyField(Tag,through='ProductTag',related_name='products')
     related_products = models.ManyToManyField('self', blank=True)
     
     @property
     def primary_image_url(self):
         image = self.productimage.filter(is_primary=True).first() or self.productimage.first()
         
         if image:
             return image.image_url
         return None
     
     def __str__(self):
         return self.name
     
      
class ProductDetail(models.Model):
    product = models.OneToOneField(Product,on_delete=models.CASCADE, related_name='details')
    manufacturer = models.CharField(max_length=100)
    warrenty_period = models.IntegerField(help_text="warranty time of the product")
    country_of_origin = models.CharField(max_length=100,null=True,blank=True)
    specifications = models.JSONField()
    
    
    def __str__(self):
        return f"Detail of {self.product.name}"
    
class ProductVariant(models.Model):
    product =  models.ForeignKey(Product, on_delete=models.CASCADE, related_name='productvariant') 
    size = models.CharField(max_length=20)
    color = models.CharField(max_length=50)
    sku = models.CharField(max_length=100, unique=True)
    price_adjustment = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    
    stock_quantity = models.PositiveBigIntegerField(default=0)
    
    
    def __str__(self):
        return f"{self.product.name} - {self.size} - {self.color}"
    

    
class ProductTag(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='producttag')
    tag = models.ForeignKey(Tag,on_delete=models.CASCADE)
    date_tagged = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('product','tag')
        
    def __str__(self):
        return f"{self.product} - {self.tag}"  
    
    
class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='review') 
    customer_name = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    comment = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.customer_name} - {self.rating}"
    
    
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='productimage')    
    image_url = models.URLField()
    is_primary = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"{self.product.name} - Image{self.order}"
    
    class Meta:
        ordering = ['order']
    
     
    
     
    
    
     
     
        
    