@echo off
echo Market Asistanı - Kurulum ve Çalıştırma Scripti
echo ===============================================

echo.
echo Adım 1: Gereksinimleri yüklüyor...
pip install -r requirements.txt

echo.
echo Adım 2: Veritabanını başlatıyor...
python -m app.utils.seeder

echo.
echo Adım 3: API sunucusunu başlatıyor...
echo Not: API http://localhost:8000 adresinde çalışacak
echo Dashboard için: static/index.html dosyasını tarayıcıda açın
echo.
uvicorn main:app --reload