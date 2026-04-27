"""
Userbot Handler - Mode Telethon
Auto-reply menggunakan akun pribadi Telegram Anda.
Pesan balasan akan terlihat seolah-olah Anda sendiri yang mengirim.
"""

import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from telethon.tl.types import User

from utils import load_config, match_keyword, check_cooldown, is_user_excluded, format_log_message
from logger import setup_logger

logger = setup_logger("userbot")


async def start_userbot():
    """Memulai userbot dengan Telethon."""
    config = load_config()
    
    api_id = int(config["api_id"])
    api_hash = config["api_hash"]
    phone = config.get("phone_number", "")
    
    # Buat client Telethon
    session_string = os.environ.get("SESSION_STRING", "")
    
    if session_string:
        logger.info("Membaca StringSession dari Environment Variable...")
        client = TelegramClient(StringSession(session_string), api_id, api_hash)
    else:
        logger.info("Menggunakan SQLite session file lokal...")
        client = TelegramClient("auto_reply_session", api_id, api_hash)
    
    # ===== Event Handler =====
    @client.on(events.NewMessage(incoming=True))
    async def handle_incoming_message(event):
        """Handler untuk setiap pesan masuk."""
        
        # Cek apakah auto-reply aktif
        current_config = load_config()
        if not current_config.get("auto_reply_enabled", True):
            return
        
        # Tentukan tipe chat
        is_private = event.is_private
        is_group = event.is_group or event.is_channel
        
        # Filter berdasarkan tipe chat
        if is_private and not current_config.get("reply_to_private", True):
            return
        if is_group and not current_config.get("reply_to_groups", False):
            return
        
        # Dapatkan info pengirim
        sender = await event.get_sender()
        
        # Jangan reply ke bot
        if isinstance(sender, User) and sender.bot:
            return
        
        # Jangan reply ke diri sendiri
        me = await client.get_me()
        if sender and sender.id == me.id:
            return
        
        # Cek apakah user di-exclude
        sender_id = sender.id if sender else 0
        if is_user_excluded(sender_id, current_config.get("excluded_users", [])):
            return
        
        # Cek cooldown
        cooldown = current_config.get("cooldown_seconds", 300)
        if not check_cooldown(sender_id, cooldown):
            logger.info(f"⏳ Cooldown aktif untuk {getattr(sender, 'first_name', 'Unknown')} (ID: {sender_id})")
            return
        
        # Dapatkan teks pesan
        message_text = event.raw_text
        if not message_text:
            return  # Skip pesan tanpa teks (media only)
        
        # Cari keyword yang cocok
        keywords = current_config.get("keywords", [])
        reply_text = match_keyword(message_text, keywords)
        
        # Jika tidak ada keyword yang cocok, gunakan pesan default
        if reply_text is None:
            reply_text = current_config.get(
                "default_message",
                "Halo! Terima kasih sudah menghubungi. Saya akan membalas secepatnya! 🙏"
            )
        
        # Kirim balasan
        try:
            await event.respond(reply_text)
            
            sender_name = getattr(sender, "first_name", "Unknown") or "Unknown"
            log_msg = format_log_message(sender_name, sender_id, message_text, reply_text)
            logger.info(f"📤 Auto-reply terkirim!\n{log_msg}")
            
        except Exception as e:
            logger.error(f"Gagal mengirim auto-reply: {e}")
    
    # ===== Mulai Client =====
    logger.info("🚀 Memulai Userbot Auto-Reply...")
    logger.info("📱 Menghubungkan ke akun Telegram Anda...")
    
    if phone:
        await client.start(phone=phone)
    else:
        await client.start()
    
    me = await client.get_me()
    logger.info(f"✅ Terhubung sebagai: {me.first_name} (@{me.username or 'tanpa username'})")
    logger.info(f"🔄 Auto-reply {'AKTIF' if config.get('auto_reply_enabled', True) else 'NONAKTIF'}")
    logger.info(f"💬 Reply ke Private: {'Ya' if config.get('reply_to_private', True) else 'Tidak'}")
    logger.info(f"👥 Reply ke Group: {'Ya' if config.get('reply_to_groups', False) else 'Tidak'}")
    logger.info(f"⏱️  Cooldown: {config.get('cooldown_seconds', 300)} detik")
    logger.info(f"🔑 Jumlah keyword: {len(config.get('keywords', []))}")
    logger.info("=" * 50)
    logger.info("Bot sedang berjalan... Tekan Ctrl+C untuk berhenti.")
    logger.info("=" * 50)
    
    await client.run_until_disconnected()
