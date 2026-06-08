# VanishCollector Bot - ربات جمع‌آوری کانفیگ VanishNode

ربات تلگرامی هوشمند برای نظارت real-time روی کانال‌های کانفیگ (مانند @VanishNode)، استخراج، تست سلامت و ارسال کانفیگ‌های سالم.

## ویژگی‌ها
- مانیتورینگ خودکار کانال
- استخراج هوشمند VLESS/VMess
- تست ساده سلامت (Ping)
- ذخیره در SQLite + فایل
- دستورات کاربرپسند
- آماده Docker

## نصب

1. `pip install -r requirements.txt`
2. فایل `.env` بساز:
   ```
   API_ID=your_api_id
   API_HASH=your_api_hash
   ```
3. `python bot.py`

## Deploy
- روی سرور VPS
- یا با GitHub Actions + Railway / Render

---

**ساخته شده توسط Grok برای تو** 🚀