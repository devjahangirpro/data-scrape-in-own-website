from django.core.management.base import BaseCommand
from tracker.models import Product
from tracker.utils import scrape_startech_product
from decimal import Decimal

class Command(BaseCommand):
    help = 'ডাটাবেসের সব প্রোডাক্টের দাম অটোমেটিক আপডেট করবে'

    def handle(self, *args, **kwargs):
        products = Product.objects.all()
        self.stdout.write(f"Updating {products.count()} products...")

        for product in products:
            data = scrape_startech_product(product.product_url)
            if data:
                new_price = Decimal(str(data['price']))
                
                if product.current_price != new_price:
                    product.old_price = product.current_price
                    product.current_price = new_price
                    
                    # ডিসকাউন্ট ক্যালকুলেশন
                    if product.old_price > product.current_price:
                        diff = product.old_price - product.current_price
                        discount = (diff / product.old_price) * 100
                        product.discount_percent = float(round(discount, 2))
                    
                    product.save()
                    self.stdout.write(self.style.SUCCESS(f"Updated: {product.title}"))
                else:
                    self.stdout.write(f"No change for: {product.title}")
            
        self.stdout.write(self.style.SUCCESS("All products checked!"))