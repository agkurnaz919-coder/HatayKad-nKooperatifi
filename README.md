# Market Asistanı - Yapay Zeka Destekli Stok Yönetim Sistemi

Hackathon projesi: Akıllı stok ve envanter yönetim sistemi.

## Özellikler

- 📊 **Dashboard**: 30 farklı market ürününün gerçek zamanlı stok durumu
- 🚨 **Otomatik Uyarı**: Kritik stok seviyesi altında olan ürünler için uyarı
- 🤖 **AI Destekli Sipariş**: Google Gemini ile geçmiş satış analizi ve otomatik sipariş önerisi
- 📧 **Profesyonel E-posta**: Tedarikçiye gönderilecek hazır e-posta taslakları
- 🎨 **Modern UI**: Tailwind CSS ile responsive ve temiz tasarım

## Teknoloji Stack

- **Backend**: Python + FastAPI
- **Database**: SQLite + SQLAlchemy ORM
- **AI**: Google Gemini API
- **Frontend**: HTML5 + Tailwind CSS + Vanilla JavaScript
- **Architecture**: Modüler yapı (routers, models, schemas, services)

## Kurulum

### 1. Gereksinimler

```bash
pip install -r requirements.txt
```

### 2. Google API Key Ayarlama

1. [Google AI Studio](https://makersuite.google.com/app/apikey)'ya gidin
2. Yeni bir API key oluşturun
3. `.env` dosyasını açın ve `your_google_api_key_here` yerine gerçek API key'inizi yazın:

```
GOOGLE_API_KEY=AIzaSyD...your_actual_key_here
```

### 3. Veritabanını Başlatma

```bash
python -m app.utils.seeder
```

Bu komut 30 ürünü rastgele stok seviyeleriyle veritabanına ekleyecek.

### 4. Uygulamayı Çalıştırma

```bash
uvicorn main:app --reload
```

API `http://localhost:8000` adresinde çalışacak.

### 5. Dashboard'ı Açma

Tarayıcıda `static/index.html` dosyasını açın veya basit bir HTTP server başlatın:

```bash
# Python ile basit server
python -m http.server 3000

# Sonra tarayıcıda: http://localhost:3000/static/index.html
```

## API Endpoints

- `GET /products/` - Tüm ürünleri listele
- `GET /products/{id}` - Tek ürün getir
- `PUT /products/{id}` - Stok güncelle
- `GET /products/critical/` - Kritik stok ürünleri listele
- `POST /products/ai-analysis/{id}` - AI analizi ve sipariş önerisi

## Kullanım

1. Dashboard'da ürünleri görüntüleyin
2. Renk kodlamasına göre stok durumunu kontrol edin:
   - 🟢 **Yeşil**: Yeterli stok
   - 🟡 **Sarı**: Azalıyor
   - 🔴 **Kırmızı**: Kritik seviye
3. Kritik ürünler için "AI Analizi" butonuna tıklayın
4. AI önerisini ve hazır e-posta taslağını görün

## Proje Yapısı

```
market/
├── app/
│   ├── core/          # Veritabanı bağlantısı
│   ├── db/            # Base modeller
│   ├── models/        # SQLAlchemy modelleri
│   ├── schemas/       # Pydantic şemaları
│   ├── services/      # AI servisleri
│   ├── routers/       # API endpoint'leri
│   └── utils/         # Yardımcı araçlar
├── static/
│   └── index.html     # Dashboard
├── main.py            # FastAPI uygulaması
├── requirements.txt   # Python bağımlılıkları
└── .env              # Environment variables
```

## Geliştirme

- Clean Code prensipleri uygulandı
- SOLID prensipleri takip edildi
- Type hinting ve docstring'ler eklendi
- Hata yakalama mekanizmaları mevcut

## Hackathon Notları

Bu proje Hackathon için optimize edilmiştir:
- Hızlı prototip geliştirme
- Modüler ve genişletilebilir yapı
- Gerçek dünya senaryoları
- AI entegrasyonu ile yenilikçi yaklaşım