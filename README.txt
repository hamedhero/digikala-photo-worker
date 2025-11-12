DIGIKALA PHOTO WORKER BOT
--------------------------

نسخه مخصوص اجرای دائمی در Render (نوع Worker)

📦 فایل‌ها:
- bot.py: کد اصلی
- requirements.txt: وابستگی‌ها
- Procfile: برای اجرای Worker
- README.txt: راهنما

⚙️ مراحل اجرا در Render:
1. فایل‌ها را در GitHub آپلود کنید (مثلاً با نام digikala-photo-worker)
2. در Render روی New > Worker کلیک کنید.
3. Repository را انتخاب کنید.
4. Build Command:
     pip install -r requirements.txt
5. Start Command:
     python bot.py
6. Environment Variables اضافه کنید:
     BOT_TOKEN = توکن ربات تلگرام
     CHAT_ID = شناسه چت تلگرام شما
7. Instance Type را Free بگذارید و Create Service را بزنید.

🕓 ربات هر 10 دقیقه بررسی جدید انجام می‌دهد و در صورت تغییر در تصاویر محصولات، پیام به تلگرام ارسال می‌کند.
