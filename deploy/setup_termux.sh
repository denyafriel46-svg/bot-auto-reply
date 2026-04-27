#!/data/data/com.termux/files/usr/bin/bash
# ============================================
# Setup Bot Telegram di Termux (Android)
# ============================================
# Cara pakai:
#   1. Buka Termux
#   2. Copy-paste seluruh script ini
#   3. Atau: bash setup_termux.sh
# ============================================

echo ""
echo "================================================"
echo "  SETUP TELEGRAM AUTO-REPLY BOT DI TERMUX"
echo "================================================"
echo ""

# 1. Update Termux
echo "[1/5] Mengupdate Termux..."
pkg update -y && pkg upgrade -y

# 2. Install Python
echo "[2/5] Menginstall Python..."
pkg install -y python

# 3. Buat folder bot
echo "[3/5] Membuat folder bot..."
mkdir -p ~/telegram-auto-answer/logs
cd ~/telegram-auto-answer

# 4. Install dependencies
echo "[4/5] Menginstall library Python..."
pip install telethon

# 5. Install Termux:Boot (untuk auto-start)
echo "[5/5] Info Termux:Boot..."
echo ""
echo "================================================"
echo "  SETUP SELESAI!"
echo "================================================"
echo ""
echo "Langkah selanjutnya:"
echo ""
echo "  1. Copy file bot ke HP (lihat panduan)"
echo ""
echo "  2. Jalankan bot:"
echo "     cd ~/telegram-auto-answer"
echo "     python main.py"
echo ""
echo "  3. Supaya jalan di background:"
echo "     nohup python main.py > logs/bot.log 2>&1 &"
echo ""
echo "  4. Supaya auto-start saat HP restart:"
echo "     Instal Termux:Boot dari F-Droid"
echo "     mkdir -p ~/.termux/boot"
echo "     Buat file startup (lihat panduan)"
echo ""
