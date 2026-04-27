"""
Telegram Auto-Answer Bot
========================
Bot auto-reply untuk Telegram yang mendukung dua mode:
1. Userbot (Telethon) - Balas otomatis dari akun pribadi
2. Bot (python-telegram-bot) - Balas otomatis dari bot @BotFather

Cara penggunaan:
    python main.py              # Jalankan sesuai config.json
    python main.py --mode bot   # Paksa mode bot
    python main.py --mode userbot  # Paksa mode userbot
    python main.py --check      # Cek konfigurasi
"""

import sys
import os
import threading
import asyncio
import argparse
from flask import Flask

# Fix encoding untuk Windows (supaya emoji tidak error)
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from utils import load_config, validate_config
from logger import setup_logger

logger = setup_logger("main")


# Dummy web server untuk Render Health Check
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_dummy_server():
    """Menjalankan dummy web server di background."""
    port = int(os.environ.get("PORT", 8080))
    # Matikan log Flask agar tidak spam terminal
    import logging
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.ERROR)
    app.run(host="0.0.0.0", port=port)


def print_banner():
    """Tampilkan banner aplikasi."""
    banner = """
+==================================================+
|                                                  |
|       TELEGRAM AUTO-REPLY BOT v1.0               |
|                                                  |
|       Balas otomatis setiap chat masuk!           |
|                                                  |
+==================================================+
"""
    print(banner)


def check_config():
    """Cek dan validasi konfigurasi."""
    print("\n🔍 Memeriksa konfigurasi...\n")
    
    config = load_config()
    errors = validate_config(config)
    
    if errors:
        print("❌ Ditemukan masalah pada konfigurasi:\n")
        for i, error in enumerate(errors, 1):
            print(f"   {i}. {error}")
        print(f"\n📝 Silakan edit file config.json untuk memperbaiki.")
        return False
    else:
        print("✅ Konfigurasi valid!\n")
        print(f"   Mode      : {config['mode']}")
        print(f"   Auto-reply : {'Aktif' if config.get('auto_reply_enabled', True) else 'Nonaktif'}")
        print(f"   Private    : {'Ya' if config.get('reply_to_private', True) else 'Tidak'}")
        print(f"   Group      : {'Ya' if config.get('reply_to_groups', False) else 'Tidak'}")
        print(f"   Cooldown   : {config.get('cooldown_seconds', 300)} detik")
        print(f"   Keywords   : {len(config.get('keywords', []))} aturan")
        print(f"\n🚀 Siap dijalankan dengan: python main.py")
        return True


def run_userbot():
    """Jalankan mode userbot (Telethon)."""
    try:
        from userbot_handler import start_userbot
    except ImportError as e:
        logger.error(f"Library Telethon belum terinstall!")
        logger.error(f"Jalankan: pip install telethon")
        logger.error(f"Detail error: {e}")
        sys.exit(1)
    
    asyncio.run(start_userbot())


def run_bot():
    """Jalankan mode bot (python-telegram-bot)."""
    try:
        from bot_handler import start_bot
    except ImportError as e:
        logger.error(f"Library python-telegram-bot belum terinstall!")
        logger.error(f"Jalankan: pip install python-telegram-bot")
        logger.error(f"Detail error: {e}")
        sys.exit(1)
    
    start_bot()


def main():
    """Entry point utama."""
    parser = argparse.ArgumentParser(
        description="Telegram Auto-Reply Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh penggunaan:
  python main.py              Jalankan sesuai config.json
  python main.py --mode bot   Paksa mode bot
  python main.py --check      Cek konfigurasi
        """
    )
    parser.add_argument(
        "--mode", 
        choices=["userbot", "bot"], 
        help="Pilih mode: 'userbot' (akun pribadi) atau 'bot' (bot @BotFather)"
    )
    parser.add_argument(
        "--check", 
        action="store_true", 
        help="Cek dan validasi konfigurasi tanpa menjalankan bot"
    )
    
    args = parser.parse_args()
    
    # Jalankan dummy web server di thread terpisah (wajib untuk Render)
    server_thread = threading.Thread(target=run_dummy_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Tampilkan banner
    print_banner()
    
    # Mode cek konfigurasi
    if args.check:
        check_config()
        return
    
    # Load konfigurasi
    config = load_config()
    
    # Validasi
    mode = args.mode or config.get("mode", "userbot")
    
    # Override mode di config jika diperlukan
    config["mode"] = mode
    errors = validate_config(config)
    
    if errors:
        print("❌ Konfigurasi tidak valid:\n")
        for error in errors:
            print(f"   • {error}")
        print(f"\nJalankan 'python main.py --check' untuk detail.")
        sys.exit(1)
    
    # Jalankan sesuai mode
    try:
        if mode == "userbot":
            logger.info("📱 Mode: USERBOT (Akun Pribadi)")
            run_userbot()
        elif mode == "bot":
            logger.info("🤖 Mode: BOT (@BotFather)")
            run_bot()
        else:
            logger.error(f"Mode tidak dikenal: {mode}")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Bot dihentikan. Sampai jumpa!")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
