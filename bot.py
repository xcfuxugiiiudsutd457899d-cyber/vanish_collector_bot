import asyncio
import logging
from telethon import TelegramClient, events
from telethon.sessions import StringSession
import sqlite3
import os
from datetime import datetime
from extractor import extract_configs
from tester import test_config
from config import API_ID, API_HASH, CHANNEL_USERNAME, ADMIN_IDS, DB_PATH, HEALTHY_CONFIGS_FILE

logging.basicConfig(level=logging.INFO)

client = TelegramClient('vanish_collector', API_ID, API_HASH)

# Database setup
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS configs 
                 (id INTEGER PRIMARY KEY, config TEXT UNIQUE, status TEXT, timestamp TEXT)''')
    conn.commit()
    conn.close()

init_db()

async def save_healthy_config(config):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    timestamp = datetime.now().isoformat()
    c.execute("INSERT OR IGNORE INTO configs (config, status, timestamp) VALUES (?, 'healthy', ?)", (config, timestamp))
    conn.commit()
    conn.close()
    
    with open(HEALTHY_CONFIGS_FILE, 'a', encoding='utf-8') as f:
        f.write(config + '\n\n')

@client.on(events.NewMessage(chats=CHANNEL_USERNAME))
async def handler(event):
    text = event.message.text
    if not text:
        return
    
    configs = extract_configs(text)
    for cfg in configs:
        is_healthy, msg = await test_config(cfg)
        if is_healthy:
            await save_healthy_config(cfg)
            logging.info(f"Healthy config saved: {cfg[:50]}...")

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    await event.reply("✅ **VanishCollector Bot**\n\n"
                     "مانیتورینگ کانال VanishNode فعال است.\n"
                     "دستورات:\n"
                     "/healthy - تعداد کانفیگ سالم\n"
                     "/get 10 - دریافت ۱۰ کانفیگ\n"
                     "/get all - همه")

@client.on(events.NewMessage(pattern=r'/healthy'))
async def healthy_count(event):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM configs WHERE status='healthy'")
    count = c.fetchone()[0]
    conn.close()
    await event.reply(f"📊 تعداد کانفیگ سالم: **{count}**")

@client.on(events.NewMessage(pattern=r'/get (\d+|all)'))
async def get_configs(event):
    limit = event.pattern_match.group(1)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    if limit == 'all':
        c.execute("SELECT config FROM configs WHERE status='healthy' ORDER BY timestamp DESC")
        results = c.fetchall()
    else:
        try:
            n = int(limit)
            c.execute("SELECT config FROM configs WHERE status='healthy' ORDER BY timestamp DESC LIMIT ?", (n,))
            results = c.fetchall()
        except:
            await event.reply("❌ عدد نامعتبر")
            return
    
    conn.close()
    
    if not results:
        await event.reply("هیچ کانفیگ سالمی موجود نیست.")
        return
    
    message = "🔥 **کانفیگ‌های سالم VanishNode**\n\n"
    for i, (cfg,) in enumerate(results, 1):
        message += f"{i}. {cfg}\n\n"
        if len(message) > 3500:  # Telegram limit
            await event.reply(message)
            message = ""
    
    if message:
        await event.reply(message)

async def main():
    await client.start()
    print("🤖 VanishCollector Bot is running...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())