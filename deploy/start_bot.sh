#!/data/data/com.termux/files/usr/bin/bash
# ============================================
# Termux:Boot startup script
# File ini membuat bot otomatis jalan saat HP dinyalakan
# Lokasi: ~/.termux/boot/start_bot.sh
# ============================================

# Tunggu koneksi internet siap
sleep 15

# Jalankan bot di background
cd ~/telegram-auto-answer
nohup python main.py > logs/bot.log 2>&1 &
