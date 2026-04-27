"""
Utility functions untuk Telegram Auto-Answer Bot.
Berisi fungsi helper untuk config, keyword matching, dan cooldown.
"""

import json
import os
import time
from typing import Optional, Dict, Any

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

# Menyimpan waktu terakhir reply ke setiap user
_cooldown_tracker: Dict[int, float] = {}


def load_config() -> dict:
    """Membaca konfigurasi dari config.json."""
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[ERROR] File konfigurasi tidak ditemukan: {CONFIG_FILE}")
        print("[INFO] Silakan copy config.json.example menjadi config.json dan isi kredensial Anda.")
        raise SystemExit(1)
    except json.JSONDecodeError as e:
        print(f"[ERROR] Format config.json tidak valid: {e}")
        raise SystemExit(1)


def save_config(config: dict) -> None:
    """Menyimpan konfigurasi ke config.json."""
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


def match_keyword(message: str, keywords: list) -> Optional[str]:
    """
    Mencocokkan pesan dengan daftar keyword.
    
    Args:
        message: Pesan yang diterima (akan di-lowercase)
        keywords: Daftar keyword dari config
        
    Returns:
        Response string jika ada keyword yang cocok, None jika tidak ada
    """
    if not message or not keywords:
        return None
    
    message_lower = message.lower().strip()
    
    for keyword in keywords:
        trigger = keyword.get("trigger", "").lower().strip()
        response = keyword.get("response", "")
        match_type = keyword.get("match_type", "contains")
        
        if not trigger:
            continue
        
        if match_type == "exact":
            if message_lower == trigger:
                return response
        elif match_type == "startswith":
            if message_lower.startswith(trigger):
                return response
        elif match_type == "endswith":
            if message_lower.endswith(trigger):
                return response
        else:  # default: contains
            if trigger in message_lower:
                return response
    
    return None


def check_cooldown(user_id: int, cooldown_seconds: int) -> bool:
    """
    Cek apakah user masih dalam periode cooldown.
    
    Args:
        user_id: ID user Telegram
        cooldown_seconds: Durasi cooldown dalam detik
        
    Returns:
        True jika boleh reply (sudah lewat cooldown), False jika masih cooldown
    """
    current_time = time.time()
    
    if user_id in _cooldown_tracker:
        last_reply_time = _cooldown_tracker[user_id]
        elapsed = current_time - last_reply_time
        
        if elapsed < cooldown_seconds:
            return False  # Masih dalam cooldown
    
    # Update waktu terakhir reply
    _cooldown_tracker[user_id] = current_time
    return True


def reset_cooldown(user_id: int) -> None:
    """Reset cooldown untuk user tertentu."""
    if user_id in _cooldown_tracker:
        del _cooldown_tracker[user_id]


def is_user_excluded(user_id: int, excluded_users: list) -> bool:
    """Cek apakah user ada di daftar exclude."""
    return user_id in excluded_users


def validate_config(config: dict) -> list:
    """
    Validasi konfigurasi. Mengembalikan list error jika ada.
    
    Returns:
        List of error messages. Kosong jika valid.
    """
    errors = []
    mode = config.get("mode", "")
    
    if mode not in ("userbot", "bot"):
        errors.append(f"Mode '{mode}' tidak valid. Gunakan 'userbot' atau 'bot'.")
    
    if mode == "userbot":
        if not config.get("api_id"):
            errors.append("api_id belum diisi. Dapatkan dari https://my.telegram.org")
        if not config.get("api_hash"):
            errors.append("api_hash belum diisi. Dapatkan dari https://my.telegram.org")
    
    if mode == "bot":
        if not config.get("bot_token"):
            errors.append("bot_token belum diisi. Dapatkan dari @BotFather di Telegram.")
    
    cooldown = config.get("cooldown_seconds", 0)
    if not isinstance(cooldown, (int, float)) or cooldown < 0:
        errors.append("cooldown_seconds harus berupa angka positif.")
    
    return errors


def format_log_message(sender_name: str, sender_id: int, message: str, reply: str) -> str:
    """Format pesan log yang rapi."""
    return (
        f"📨 Pesan dari: {sender_name} (ID: {sender_id})\n"
        f"   Pesan: {message[:100]}{'...' if len(message) > 100 else ''}\n"
        f"   Balasan: {reply[:100]}{'...' if len(reply) > 100 else ''}"
    )
