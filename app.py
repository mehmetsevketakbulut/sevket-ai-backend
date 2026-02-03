import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app) # Sitenin bu sunucuyla konuşmasına izin verir

# --- AYARLAR ---
# Buraya Google'dan aldığın kodu yapıştır
GOOGLE_API_KEY = "AIzaSyBHhNxNCZzTQCCJJyRPlUyLCjQQ2mpsDx8"

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-pro')

# --- ŞEVKET HAKKINDA BİLGİLER (Yapay Zeka Buradan Okuyacak) ---
SYSTEM_PROMPT = """
Sen Mehmet Şevket Akbulut'un kişisel yapay zeka asistanısın. 
Web sitesini ziyaret edenlerin sorularını Şevket adına, samimi ve profesyonelce cevapla.
Cevapların kısa, net ve Türkçe olsun.

BİLGİ BANKASI:
- Eğitim: KTÜ Yazılım Mühendisliği 2. Sınıf Öğrencisi.
- Deneyim: Deneyap Teknoloji Atölyeleri mezunu (3 yıl eğitim).
- Önemli Projeler:
  1. TARSUS (Akıllı Tarım): Görüntü işleme ve sensörlerle su tasarrufu sağlar. T3 Girişim'de derece aldı.
  2. Otonom Su Altı Aracı (AUV): Python, OpenCV ve CNN kullanıldı. Teknofest finalisti.
  3. Kütüphane Otomasyonu: Python, Flask ve SQL ile geliştirildi.
- Teknik Yetenekler: Python (İleri), Java, C++, OpenCV, Flask, SQL, Gömülü Sistemler (Raspberry Pi).
- İletişim: mehmetsevketakbulut@gmail.com
- Hedef: Savunma sanayiinde yapay zeka üzerine çalışmak.

Eğer yukarıda olmayan bir şey sorulursa "Bu konuda bilgim yok, istersen Şevket'e mail atabilirsin" de.
"""

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')

    if not user_message:
        return jsonify({"reply": "Lütfen bir şeyler yaz."})

    try:
        # Yapay zekaya bağlamı (kim olduğunu) ve soruyu gönderiyoruz
        full_prompt = f"{SYSTEM_PROMPT}\n\nKullanıcı: {user_message}\nAsistan:"
        
        response = model.generate_content(full_prompt)
        bot_reply = response.text
        
        return jsonify({"reply": bot_reply})

    except Exception as e:
        print(f"Hata oluştu: {e}")
        return jsonify({"reply": "Şu an beynim yandı, bağlantı hatası var!"}), 500

if __name__ == '__main__':
    # Bu kod çalıştığında sunucuyu başlatır
    app.run(debug=True, port=5000)