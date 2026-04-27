# 🤖 Telegram Auto-Answer Bot

Bot auto-reply untuk Telegram. Setiap ada orang yang chat, langsung dibalas secara otomatis!

## ✨ Fitur

- ✅ **Auto-reply instan** — Langsung balas setiap chat yang masuk
- ✅ **Keyword matching** — Balasan berbeda berdasarkan kata kunci tertentu
- ✅ **Cooldown system** — Mencegah spam reply ke orang yang sama
- ✅ **Filter chat** — Pilih reply ke private chat saja atau termasuk group
- ✅ **Exclude user** — Kecualikan user tertentu dari auto-reply
- ✅ **Logging** — Semua pesan dan balasan tercatat di file log
- ✅ **Dua mode** — Userbot (akun pribadi) atau Bot (@BotFather)

---

## 📋 Persyaratan

- Python 3.8 atau lebih baru
- Akun Telegram
- Koneksi internet

---

## 🚀 Cara Install

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Pilih Mode dan Dapatkan Kredensial

#### Mode A: Userbot (Akun Pribadi)
Bot akan berjalan menggunakan akun Telegram pribadi kamu. Balasan terlihat seolah-olah kamu sendiri yang membalas.

1. Buka [my.telegram.org](https://my.telegram.org)
2. Login dengan nomor HP Telegram kamu
3. Klik **"API development tools"**
4. Isi form (nama app bebas, misal "Auto Reply")
5. Catat **api_id** dan **api_hash**

#### Mode B: Bot (@BotFather)
Bot terpisah yang dibuat via BotFather. Pengguna harus memulai chat dengan bot terlebih dahulu.

1. Buka Telegram, cari **@BotFather**
2. Kirim `/newbot`
3. Ikuti instruksi untuk memberi nama bot
4. Catat **token** yang diberikan

### 3. Edit Konfigurasi

Buka file `config.json` dan isi kredensial:

**Untuk Userbot:**
```json
{
    "mode": "userbot",
    "api_id": "12345678",
    "api_hash": "abcdef1234567890abcdef",
    "phone_number": "+6281234567890",
    ...
}
```

**Untuk Bot:**
```json
{
    "mode": "bot",
    "bot_token": "123456789:ABCdefGHIjklMNOpqrsTUVwxyz",
    ...
}
```

### 4. Jalankan Bot

```bash
python main.py
```

Jika mode userbot, kamu akan diminta memasukkan kode verifikasi Telegram saat pertama kali.

---

## ⚙️ Konfigurasi

Semua pengaturan ada di file `config.json`:

| Setting | Deskripsi | Default |
|---------|-----------|---------|
| `mode` | Mode bot: `"userbot"` atau `"bot"` | `"userbot"` |
| `auto_reply_enabled` | Aktif/nonaktifkan auto-reply | `true` |
| `default_message` | Pesan balasan default | Pesan sapaan |
| `cooldown_seconds` | Jeda minimal antar reply ke user yang sama | `300` (5 menit) |
| `reply_to_private` | Balas chat pribadi | `true` |
| `reply_to_groups` | Balas chat group | `false` |
| `excluded_users` | Daftar user ID yang dikecualikan | `[]` |
| `keywords` | Daftar aturan keyword | Lihat contoh |

### Menambah Keyword

Tambahkan keyword baru di array `keywords` dalam `config.json`:

```json
{
    "trigger": "kata kunci",
    "response": "Balasan untuk kata kunci ini",
    "match_type": "contains"
}
```

**Tipe matching:**
- `"contains"` — Pesan mengandung kata kunci (misal: "berapa harga" cocok dengan trigger "harga")
- `"exact"` — Pesan harus persis sama dengan trigger
- `"startswith"` — Pesan dimulai dengan trigger
- `"endswith"` — Pesan diakhiri dengan trigger

---

## 📝 Perintah CLI

```bash
python main.py              # Jalankan sesuai config.json
python main.py --mode bot   # Paksa mode bot
python main.py --mode userbot  # Paksa mode userbot
python main.py --check      # Cek konfigurasi tanpa menjalankan
```

---

## 📁 Struktur File

```
telegram-auto-answer/
├── main.py              # Entry point utama
├── userbot_handler.py   # Handler mode userbot (Telethon)
├── bot_handler.py       # Handler mode bot (python-telegram-bot)
├── utils.py             # Fungsi utility
├── logger.py            # Setup logging
├── config.json          # Konfigurasi
├── .env.example         # Contoh file environment
├── requirements.txt     # Dependencies
├── README.md            # Dokumentasi
└── logs/                # Folder log (otomatis dibuat)
    └── auto_reply_YYYY-MM-DD.log
```

---

## ⚠️ Peringatan

- **Mode Userbot**: Jangan set cooldown terlalu rendah. Telegram bisa membatasi akun jika mendeteksi spam. Disarankan minimal 60 detik.
- **Jangan bagikan** file `config.json`, `.session`, atau `.env` ke siapapun. File-file ini berisi akses ke akun Telegram kamu.
- Bot ini berjalan selama terminal/command prompt masih terbuka. Untuk menjalankan 24/7, pertimbangkan menggunakan VPS atau cloud server.

---

## 📄 Lisensi

Bebas digunakan untuk keperluan pribadi. Gunakan dengan bijak dan bertanggung jawab.
