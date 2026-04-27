#!/bin/bash
# ============================================
# Setup Script untuk VPS (Oracle Cloud / VPS lainnya)
# Jalankan script ini di VPS setelah upload file bot
# ============================================

echo "================================================"
echo "  SETUP TELEGRAM AUTO-REPLY BOT DI VPS"
echo "================================================"
echo ""

# 1. Update sistem
echo "[1/5] Mengupdate sistem..."
sudo apt update && sudo apt upgrade -y

# 2. Install Python 3 dan pip
echo "[2/5] Menginstall Python 3..."
sudo apt install -y python3 python3-pip python3-venv

# 3. Buat virtual environment
echo "[3/5] Membuat virtual environment..."
cd ~/telegram-auto-answer
python3 -m venv venv
source venv/bin/activate

# 4. Install dependencies
echo "[4/5] Menginstall dependencies..."
pip install -r requirements.txt

# 5. Setup systemd service (supaya auto-start)
echo "[5/5] Membuat systemd service..."

# Dapatkan path absolut
BOT_DIR=$(pwd)
PYTHON_PATH="$BOT_DIR/venv/bin/python3"
USER_NAME=$(whoami)

sudo bash -c "cat > /etc/systemd/system/telegram-autoreply.service << EOF
[Unit]
Description=Telegram Auto-Reply Bot
After=network.target

[Service]
Type=simple
User=$USER_NAME
WorkingDirectory=$BOT_DIR
ExecStart=$PYTHON_PATH main.py
Restart=always
RestartSec=10
StandardOutput=append:$BOT_DIR/logs/service.log
StandardError=append:$BOT_DIR/logs/service_error.log

# Auto-restart kalau crash
StartLimitIntervalSec=60
StartLimitBurst=3

[Install]
WantedBy=multi-user.target
EOF"

# Reload dan enable service
sudo systemctl daemon-reload
sudo systemctl enable telegram-autoreply.service

echo ""
echo "================================================"
echo "  SETUP SELESAI!"
echo "================================================"
echo ""
echo "Langkah selanjutnya:"
echo "  1. Jalankan bot manual dulu untuk login:"
echo "     source venv/bin/activate"
echo "     python3 main.py"
echo "     (masukkan kode verifikasi dari Telegram)"
echo ""
echo "  2. Setelah login berhasil, Ctrl+C untuk stop"
echo ""
echo "  3. Jalankan sebagai service:"
echo "     sudo systemctl start telegram-autoreply"
echo ""
echo "  Perintah berguna:"
echo "     sudo systemctl status telegram-autoreply   # Cek status"
echo "     sudo systemctl stop telegram-autoreply     # Stop bot"
echo "     sudo systemctl restart telegram-autoreply  # Restart bot"
echo "     journalctl -u telegram-autoreply -f        # Lihat log"
echo ""
