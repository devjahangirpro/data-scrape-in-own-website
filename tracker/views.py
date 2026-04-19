from django.shortcuts import render, redirect
from decimal import Decimal
from .models import Product
from .utils import scrape_startech_product

def dashboard(request):
    products = Product.objects.all().order_by('-updated_at')
    
    if request.method == "POST":
        url = request.POST.get('product_url')
        scraped_data = scrape_startech_product(url)
        
        if scraped_data:
            new_price = Decimal(str(scraped_data['price']))
            
            product, created = Product.objects.update_or_create(
                product_url=scraped_data['product_url'],
                defaults={
                    'title': scraped_data['title'],
                    'current_price': new_price,
                    'image_url': scraped_data['image_url'],
                    'status': scraped_data['status'],
                    'product_code': scraped_data['product_code'],
                    'features': scraped_data['features'],
                }
            )
            
            if not created:
                if product.current_price != new_price:
                    product.old_price = product.current_price
                    product.current_price = new_price
                    if product.old_price > product.current_price:
                        diff = product.old_price - product.current_price
                        product.discount_percent = float(round((diff / product.old_price) * 100, 2))
                    product.save()
            
            return redirect('dashboard')

    return render(request, 'dashboard.html', {'products': products})