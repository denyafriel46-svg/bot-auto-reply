"""
Bot Handler - Mode python-telegram-bot
Auto-reply menggunakan bot terpisah yang dibuat via @BotFather.
"""

from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

from utils import load_config, match_keyword, check_cooldown, is_user_excluded, format_log_message
from logger import setup_logger

logger = setup_logger("bot")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk setiap pesan yang diterima bot."""
    
    # Cek apakah ada pesan
    if not update.message or not update.message.text:
        return
    
    # Load config terbaru
    config = load_config()
    
    # Cek apakah auto-reply aktif
    if not config.get("auto_reply_enabled", True):
        return
    
    # Info pengirim
    user = update.message.from_user
    if not user:
        return
    
    # Jangan reply ke bot
    if user.is_bot:
        return
    
    user_id = user.id
    
    # Cek apakah user di-exclude
    if is_user_excluded(user_id, config.get("excluded_users", [])):
        return
    
    # Tentukan tipe chat
    chat_type = update.message.chat.type
    is_private = chat_type == "private"
    is_group = chat_type in ("group", "supergroup")
    
    # Filter berdasarkan tipe chat
    if is_private and not config.get("reply_to_private", True):
        return
    if is_group and not config.get("reply_to_groups", False):
        return
    
    # Cek cooldown
    cooldown = config.get("cooldown_seconds", 300)
    if not check_cooldown(user_id, cooldown):
        logger.info(f"⏳ Cooldown aktif untuk {user.first_name} (ID: {user_id})")
        return
    
    # Dapatkan teks pesan
    message_text = update.message.text
    
    # Cari keyword yang cocok
    keywords = config.get("keywords", [])
    reply_text = match_keyword(message_text, keywords)
    
    # Jika tidak ada keyword yang cocok, gunakan pesan default
    if reply_text is None:
        reply_text = config.get(
            "default_message",
            "Halo! Terima kasih sudah menghubungi. Saya akan membalas secepatnya! 🙏"
        )
    
    # Kirim balasan
    try:
        await update.message.reply_text(reply_text)
        
        sender_name = user.first_name or "Unknown"
        log_msg = format_log_message(sender_name, user_id, message_text, reply_text)
        logger.info(f"📤 Auto-reply terkirim!\n{log_msg}")
        
    except Exception as e:
        logger.error(f"Gagal mengirim auto-reply: {e}")


async def handle_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /start."""
    welcome = (
        "👋 Halo! Selamat datang!\n\n"
        "Saya adalah bot auto-reply. Pesan kamu akan dibalas secara otomatis.\n\n"
        "Silakan kirim pesan dan saya akan membalasnya! 😊"
    )
    await update.message.reply_text(welcome)


async def handle_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /status."""
    config = load_config()
    status = (
        "📊 **Status Bot Auto-Reply**\n\n"
        f"🔄 Auto-reply: {'✅ AKTIF' if config.get('auto_reply_enabled', True) else '❌ NONAKTIF'}\n"
        f"💬 Reply Private: {'Ya' if config.get('reply_to_private', True) else 'Tidak'}\n"
        f"👥 Reply Group: {'Ya' if config.get('reply_to_groups', False) else 'Tidak'}\n"
        f"⏱️ Cooldown: {config.get('cooldown_seconds', 300)} detik\n"
        f"🔑 Keyword: {len(config.get('keywords', []))} aturan"
    )
    await update.message.reply_text(status, parse_mode="Markdown")


def start_bot():
    """Memulai bot Telegram."""
    config = load_config()
    bot_token = config["bot_token"]
    
    logger.info("🚀 Memulai Bot Auto-Reply...")
    
    # Bangun aplikasi
    app = ApplicationBuilder().token(bot_token).build()
    
    # Tambahkan handlers
    from telegram.ext import CommandHandler
    app.add_handler(CommandHandler("start", handle_start))
    app.add_handler(CommandHandler("status", handle_status))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    logger.info(f"✅ Bot berhasil dimulai!")
    logger.info(f"🔄 Auto-reply {'AKTIF' if config.get('auto_reply_enabled', True) else 'NONAKTIF'}")
    logger.info(f"💬 Reply ke Private: {'Ya' if config.get('reply_to_private', True) else 'Tidak'}")
    logger.info(f"👥 Reply ke Group: {'Ya' if config.get('reply_to_groups', False) else 'Tidak'}")
    logger.info(f"⏱️  Cooldown: {config.get('cooldown_seconds', 300)} detik")
    logger.info(f"🔑 Jumlah keyword: {len(config.get('keywords', []))}")
    logger.info("=" * 50)
    logger.info("Bot sedang berjalan... Tekan Ctrl+C untuk berhenti.")
    logger.info("=" * 50)
    
    # Mulai polling
    app.run_polling(drop_pending_updates=True)
