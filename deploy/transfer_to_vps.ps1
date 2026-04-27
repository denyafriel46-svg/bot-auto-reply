# ============================================
# Script untuk upload file bot ke VPS dari Windows
# ============================================
# Cara pakai:
#   .\transfer_to_vps.ps1 -IP "ip_vps_kamu" -KeyFile "path_ke_ssh_key"
#
# Contoh:
#   .\transfer_to_vps.ps1 -IP "129.213.xx.xx" -KeyFile "C:\Users\denya\.ssh\oracle_key.key"
# ============================================

param(
    [Parameter(Mandatory=$true)]
    [string]$IP,
    
    [Parameter(Mandatory=$true)]
    [string]$KeyFile,
    
    [string]$User = "ubuntu"
)

$BOT_DIR = Split-Path -Parent $PSScriptRoot
$REMOTE_DIR = "/home/$User/telegram-auto-answer"

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  UPLOAD BOT KE VPS" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  VPS IP    : $IP"
Write-Host "  User      : $User"
Write-Host "  Key File  : $KeyFile"
Write-Host "  Bot Dir   : $BOT_DIR"
Write-Host ""

# Buat folder di VPS
Write-Host "[1/3] Membuat folder di VPS..." -ForegroundColor Yellow
ssh -i $KeyFile "$User@$IP" "mkdir -p $REMOTE_DIR/logs"

# Upload file-file bot (tanpa session, logs, pycache)
Write-Host "[2/3] Mengupload file bot..." -ForegroundColor Yellow
$files = @(
    "main.py",
    "userbot_handler.py",
    "bot_handler.py",
    "utils.py",
    "logger.py",
    "config.json",
    "requirements.txt"
)

foreach ($file in $files) {
    $src = Join-Path $BOT_DIR $file
    if (Test-Path $src) {
        scp -i $KeyFile $src "${User}@${IP}:${REMOTE_DIR}/"
        Write-Host "  Uploaded: $file" -ForegroundColor Green
    } else {
        Write-Host "  Skipped (not found): $file" -ForegroundColor DarkGray
    }
}

# Upload session file jika ada (supaya tidak perlu login ulang)
$sessionFile = Join-Path $BOT_DIR "auto_reply_session.session"
if (Test-Path $sessionFile) {
    Write-Host "[3/3] Mengupload session file..." -ForegroundColor Yellow
    scp -i $KeyFile $sessionFile "${User}@${IP}:${REMOTE_DIR}/"
    Write-Host "  Session file diupload! (tidak perlu login ulang)" -ForegroundColor Green
} else {
    Write-Host "[3/3] Session file tidak ditemukan, kamu perlu login di VPS nanti" -ForegroundColor Yellow
}

# Upload setup script
$setupScript = Join-Path $BOT_DIR "deploy\setup_vps.sh"
if (Test-Path $setupScript) {
    scp -i $KeyFile $setupScript "${User}@${IP}:${REMOTE_DIR}/"
    ssh -i $KeyFile "$User@$IP" "chmod +x $REMOTE_DIR/setup_vps.sh"
    Write-Host "  Setup script diupload!" -ForegroundColor Green
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "  UPLOAD SELESAI!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Langkah selanjutnya:"
Write-Host "  1. SSH ke VPS:  ssh -i $KeyFile $User@$IP"
Write-Host "  2. Jalankan setup: cd telegram-auto-answer && bash setup_vps.sh"
Write-Host ""
