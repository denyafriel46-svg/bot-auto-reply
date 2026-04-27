"""
Logger setup untuk Telegram Auto-Answer Bot.
Menyimpan log ke file dan menampilkan di console.
"""

import logging
import os
from datetime import datetime

# Buat folder logs jika belum ada
LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Nama file log berdasarkan tanggal
LOG_FILE = os.path.join(LOG_DIR, f"auto_reply_{datetime.now().strftime('%Y-%m-%d')}.log")


def setup_logger(name: str = "auto_reply") -> logging.Logger:
    """
    Setup logger dengan output ke file dan console.
    
    Args:
        name: Nama logger
        
    Returns:
        Logger instance yang sudah dikonfigurasi
    """
    logger = logging.getLogger(name)
    
    # Hindari duplikat handler
    if logger.handlers:
        return logger
    
    logger.setLevel(logging.INFO)
    
    # Format log
    formatter = logging.Formatter(
        fmt="[%(asctime)s] %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Handler untuk file
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    
    # Handler untuk console dengan warna
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(ColorFormatter())
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


class ColorFormatter(logging.Formatter):
    """Formatter dengan warna untuk console output."""
    
    # Kode warna ANSI
    COLORS = {
        logging.DEBUG: "\033[36m",      # Cyan
        logging.INFO: "\033[32m",       # Hijau
        logging.WARNING: "\033[33m",    # Kuning
        logging.ERROR: "\033[31m",      # Merah
        logging.CRITICAL: "\033[1;31m", # Merah tebal
    }
    RESET = "\033[0m"
    
    def format(self, record):
        color = self.COLORS.get(record.levelno, self.RESET)
        
        # Icon berdasarkan level
        icons = {
            logging.DEBUG: "🔍",
            logging.INFO: "✅",
            logging.WARNING: "⚠️",
            logging.ERROR: "❌",
            logging.CRITICAL: "🚨",
        }
        icon = icons.get(record.levelno, "")
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        message = f"{color}[{timestamp}] {icon} {record.getMessage()}{self.RESET}"
        return message
