# ✦ SiteÜretici — AI ile Web Siteni Yap

10 soruyu yanıtla, Groq AI profesyonel web siteni yazsın. Saniyeler içinde indir, Netlify'a yükle!

## 🚀 Özellikler

- **Güzel soru arayüzü** — tarayıcıda animasyonlu, modern UI
- **Doğal dil ile yönlendirme** — "Apple gibi sade" veya "Spotify gibi koyu" de, AI anlasın
- **Büyük marka estetiği** — Apple, Stripe, Linear tarzı tasarım kalitesi
- **Tek dosya çıktı** — tüm CSS ve JS içinde, deploy'a hazır `index.html`
- **Önizleme** — indirmeden önce tarayıcıda gör
- **Netlify rehberi** — adım adım yayınlama talimatı

## 📦 Kurulum

```bash
pip install -r requirements.txt
```

## 💻 Kullanım

```bash
python app.py
```

Tarayıcıda aç: [http://localhost:5000](http://localhost:5000)

1. 10 soruyu yanıtla
2. Groq API anahtarını gir ([console.groq.com](https://console.groq.com))
3. **"Siteyi Üret!"** tıkla
4. `index.html` indir
5. `NETLIFY_TUTORIAL.md` ile yayınla 🎉

## 🛠️ Nasıl Çalışır?

```
Kullanıcı (10 soru)
    ↓  Flask arayüzü
Cevaplar
    ↓  Groq LLM (llama-3.3-70b)
Tam HTML/CSS/JS sitesi
    ↓  Tarayıcıda önizle + indir
index.html → Netlify'a sürükle-bırak → 🌐 Canlı!
```

## 📁 Proje Yapısı

```
site_uretici/
├── app.py                # Flask uygulaması
├── requirements.txt
├── NETLIFY_TUTORIAL.md   # Yayınlama rehberi
├── templates/
│   └── index.html        # Soru arayüzü
└── output/               # Üretilen siteler buraya kaydedilir
```
