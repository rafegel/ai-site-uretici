from flask import Flask, render_template, request, jsonify, send_file
from groq import Groq
import os
import re
import json

app = Flask(__name__)

SORULAR = [
    {"id": 1, "soru": "Sitenin amacı ne? (portfolyo, restoran, berber, butik, kişisel blog vb.)", "placeholder": "Örn: Fotoğrafçılık portfolyosu"},
    {"id": 2, "soru": "Adın veya işletme adın ne?", "placeholder": "Örn: Ahmet Yılmaz / Lezzet Durağı"},
    {"id": 3, "soru": "Hangi renk tonları seni yansıtıyor?", "placeholder": "Örn: koyu, minimal, siyah-beyaz / canlı, sıcak renkler"},
    {"id": 4, "soru": "Hangi büyük markaların sitelerini beğeniyorsun? Neden?", "placeholder": "Örn: Apple gibi sade, Spotify gibi koyu ve modern"},
    {"id": 5, "soru": "Sitende hangi bölümler olsun?", "placeholder": "Örn: Hakkımda, Hizmetler, Galeri, İletişim"},
    {"id": 6, "soru": "Ziyaretçiye ne hissettirmek istiyorsun?", "placeholder": "Örn: Güven, heyecan, lüks, samimiyet"},
    {"id": 7, "soru": "Kısa bir slogan veya başlık var mı?", "placeholder": "Örn: 'Anları ölümsüzleştiriyorum' / 'En taze lezzetler'"},
    {"id": 8, "soru": "İletişim bilgilerin neler? (e-posta, telefon, sosyal medya)", "placeholder": "Örn: ahmet@mail.com / @ahmetyilmaz"},
    {"id": 9, "soru": "Hakkında kısa bir paragraf yaz. (Kim sin, ne yapıyorsun?)", "placeholder": "Örn: 5 yıldır İstanbul'da düğün fotoğrafı çekiyorum..."},
    {"id": 10, "soru": "Son olarak: sitenin genel tonu nasıl olsun?", "placeholder": "Örn: ciddi ve profesyonel / eğlenceli ve samimi / gizemli ve sanatsal"},
]


@app.route("/")
def index():
    return render_template("index.html", sorular=SORULAR)


@app.route("/uret", methods=["POST"])
def uret():
    data = request.json
    cevaplar = data.get("cevaplar", {})
    api_key = data.get("api_key", "")

    if not api_key:
        return jsonify({"hata": "API anahtarı gerekli!"}), 400

    soru_cevap = ""
    for s in SORULAR:
        cevap = cevaplar.get(str(s["id"]), "Belirtilmedi")
        soru_cevap += f"- {s['soru']}\n  Cevap: {cevap}\n\n"

    prompt = f"""Sen dünyanın en iyi frontend tasarımcısı ve geliştiricisisin. Aşağıdaki bilgilere göre MUHTEŞEM, PROFESYONEL ve TAM ÇALIŞAN bir tek sayfa website üret.

KULLANICI BİLGİLERİ:
{soru_cevap}

TASARIM KURALLARI — BUNLARI KESİNLİKLE UYGULA:
1. HERO BÖLÜMÜ: Tam ekran (100vh), çarpıcı gradient veya koyu arka plan, büyük bold başlık, alt başlık, CTA butonu
2. NAVİGASYON: Sabit (sticky) üst menü, logo solda, linkler sağda, scroll'da arka plan değişimi
3. TİPOGRAFİ: Google Fonts'tan 2 farklı font kullan — biri display/başlık, biri body. Büyük ve cesur boyutlar.
4. RENK: Kullanıcının tercihine göre güçlü bir ana renk + accent rengi. CSS variables kullan.
5. ANİMASYONLAR: Scroll'da fade-in (Intersection Observer), hover efektleri, smooth transitions
6. BÖLÜMLER: En az 5 bölüm — Hero, Hakkında, Hizmetler/Ürünler, Galeri, İletişim
7. KARTLAR: Hizmetler için hover'da yükselen, gölgeli, ikonlu kartlar (Font Awesome kullan)
8. GALERİ: CSS Grid ile 3 sütun görsel grid, hover'da overlay efekti
9. İLETİŞİM: Kullanıcının bilgileriyle dolu, güzel tasarlanmış iletişim bölümü
10. FOOTER: Koyu arka planlı, sosyal medya ikonları, telif hakkı
11. MOBİL UYUM: Hamburger menü, responsive grid, mobil font boyutları
12. DETAYLAR: Box shadow, border radius, gradient butonlar, section ayraçları

ZORUNLU TEKNİK KURALLAR:
- Tek HTML dosyası (tüm CSS ve JS içinde)
- Font Awesome: <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
- Görseller: https://picsum.photos/800/600?random=1 (her görsel farklı random sayı)
- SADECE ham HTML döndür, markdown kullanma, açıklama yazma"""

    client = Groq(api_key=api_key)
    yanit = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.6,
        max_tokens=7000
    )

    ham = yanit.choices[0].message.content.strip()
    ham = re.sub(r'<think>.*?</think>', '', ham, flags=re.DOTALL).strip()
    ham = re.sub(r'^```html\s*', '', ham)
    ham = re.sub(r'^```\s*', '', ham)
    ham = re.sub(r'\s*```$', '', ham)

    os.makedirs("output", exist_ok=True)
    with open("output/index.html", "w", encoding="utf-8") as f:
        f.write(ham)

    return jsonify({"html": ham})


@app.route("/indir")
def indir():
    return send_file("output/index.html", as_attachment=True, download_name="index.html")


if __name__ == "__main__":
    app.run(debug=True)
