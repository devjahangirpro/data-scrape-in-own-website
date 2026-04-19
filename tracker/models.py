from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=500)
    product_url = models.URLField(unique=True)
    image_url = models.URLField(blank=True, null=True)
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    discount_percent = models.FloatField(default=0.0)
    
    # নতুন ফিল্ডসমূহ
    status = models.CharField(max_length=100, default="In Stock")
    product_code = models.CharField(max_length=50, blank=True, null=True)
    features = models.TextField(blank=True, null=True) # এখানে আমরা বুলেট পয়েন্টগুলো রাখবো
    
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title