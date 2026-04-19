import requests
from bs4 import BeautifulSoup

def scrape_startech_product(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200: return None
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # নাম এবং বেসিক ইনফো
        title = soup.find("h1", class_="product-name").text.strip()
        
        # প্রাইস হ্যান্ডলিং (Cash Price)
        price_tag = soup.find("td", class_="product-info-data product-price")
        price_text = price_tag.get_text(separator=" ").strip().split(" ")[0]
        current_price = float(''.join(filter(str.isdigit, price_text)))

        # স্ট্যাটাস এবং প্রোডাক্ট কোড
        status = soup.find("td", class_="product-status").text.strip() if soup.find("td", class_="product-status") else "Unknown"
        p_code = soup.find("td", class_="product-code").text.strip() if soup.find("td", class_="product-code") else ""

        # কি ফিচারস (সবগুলোকে একটি স্ট্রিং-এ আনা)
        feature_div = soup.find("div", class_="short-description")
        feature_list = []
        if feature_div:
            for li in feature_div.find_all("li"):
                feature_list.append(li.text.strip())
        features_str = " | ".join(feature_list) # পাইপ সিম্বল দিয়ে আলাদা করা

        # মেইন ইমেজ
        image_tag = soup.find("img", class_="main-img")
        image_url = image_tag['src'] if image_tag else None
        
        return {
            'title': title,
            'price': current_price,
            'image_url': image_url,
            'product_url': url,
            'status': status,
            'product_code': p_code,
            'features': features_str
        }
    except Exception as e:
        print(f"Scraping Error: {e}")
        return None