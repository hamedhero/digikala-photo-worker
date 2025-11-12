import requests
import json
import time
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID", "YOUR_CHAT_ID")
DATA_FILE = "digikala_data.json"

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, data={"chat_id": CHAT_ID, "text": text})
    except Exception as e:
        print("❌ Telegram error:", e)

def get_products(page=1):
    url = f"https://api.digikala.com/v1/product/?page={page}&rows=20&sort=latest"
    try:
        res = requests.get(url, timeout=10)
        data = res.json()
        items = data.get("data", {}).get("products", [])
        products = []
        for item in items:
            products.append({
                "id": item["id"],
                "title": item.get("title_fa") or item.get("title") or f"product-{item['id']}",
                "url": f"https://www.digikala.com/product/dkp-{item['id']}/"
            })
        return products
    except Exception as e:
        print("⚠️ Error fetching products:", e)
        return []

def get_gallery_images(product_id):
    url = f"https://api.digikala.com/v1/product/{product_id}/"
    try:
        res = requests.get(url, timeout=10)
        data = res.json()
        gallery = data.get("data", {}).get("product", {}).get("images", [])
        return [img.get("url") for img in gallery if img.get("url")]
    except Exception as e:
        print(f"⚠️ Error getting images for {product_id}:", e)
        return []

def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def check_changes():
    old_data = load_data()
    new_data = {}

    for page in range(1, 6):  # بررسی 100 محصول جدید
        products = get_products(page)
        for p in products:
            pid = str(p["id"])
            images = get_gallery_images(pid)
            new_data[pid] = images

            old_images = old_data.get(pid, [])
            if set(images) != set(old_images) and old_images:
                msg = f"🆕 تغییر در گالری محصول:\n📦 {p['title']}\n🔗 {p['url']}"
                print(msg)
                send_message(msg)

            time.sleep(1.2)

    save_data(new_data)

if __name__ == "__main__":
    while True:
        print("🔍 بررسی تغییرات جدید دیجی‌کالا...")
        check_changes()
        print("⏳ انتظار تا اجرای بعدی...\n")
        time.sleep(600)  # هر 10 دقیقه
