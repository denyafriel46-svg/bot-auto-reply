import os
from telethon.sync import TelegramClient
from telethon.sessions import StringSession
import json

def load_config():
    try:
        with open("config.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ Error: File config.json tidak ditemukan!")
        exit(1)
    except Exception as e:
        print(f"❌ Error membaca config.json: {e}")
        exit(1)

def main():
    print("="*50)
    print("  GENERATE TELEGRAM STRING SESSION UNTUK RENDER")
    print("="*50)
    print("Membaca API ID dan API HASH dari config.json...")
    
    config = load_config()
    
    try:
        api_id = int(config["api_id"])
        api_hash = config["api_hash"]
    except KeyError:
        print("❌ Error: api_id atau api_hash tidak ditemukan di config.json")
        exit(1)
    except ValueError:
        print("❌ Error: api_id harus berupa angka!")
        exit(1)

    print("\nSilakan ikuti instruksi login berikut.")
    print("Jika diminta nomor HP, masukkan dengan kode negara (contoh: +628123456789)")
    print("-" * 50)

    with TelegramClient(StringSession(), api_id, api_hash) as client:
        session_string = client.session.save()
        
        print("\n" + "="*50)
        print("✅ BERHASIL LOGIN!")
        print("="*50)
        print("\nBerikut adalah String Session Anda:")
        print("\n" + session_string + "\n")
        print("="*50)
        print("⚠️ PENTING:")
        print("1. COPY teks panjang di atas.")
        print("2. JANGAN bagikan teks ini ke siapapun! Ini adalah akses langsung ke akun Telegram Anda.")
        print("3. Di dashboard Render (Environment Variables), buat variabel baru:")
        print("   Key   : SESSION_STRING")
        print("   Value : (Paste teks panjang di atas ke sini)")
        print("="*50)

if __name__ == "__main__":
    main()
