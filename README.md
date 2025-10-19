# 🤖 Financial AI Assistant Chatbot

Chatbot AI berbasis Google Gemini untuk Personal Productivity Assistant dalam analisis ekonomi, saham, dan cryptocurrency.

## 🚀 Fitur Utama

### 🧠 AI-Powered Features
- **Natural Language Processing**: Memproses bahasa alami dengan Google Gemini AI
- **Contextual Memory**: Mengingat percakapan dan preferensi pengguna
- **Smart Recommendations**: Rekomendasi personal berdasarkan input dan konteks

### 💰 Financial Analysis
- **Stock Analysis**: Analisis saham real-time dengan data Yahoo Finance
- **Crypto Analysis**: Analisis cryptocurrency dengan CoinGecko API
- **Market Data**: Harga, volume, perubahan, dan metrik fundamental

### ⚙️ Konfigurasi Personal
- **Gaya Bahasa**: Formal atau Santai
- **Domain Pengetahuan**: Finance, Crypto, atau Economics
- **Level Keahlian**: Beginner, Intermediate, atau Advanced

## 🛠️ Instalasi

1. **Clone repository**
```bash
git clone https://github.com/YOUR_USERNAME/financial-assistant-chatbot.git
cd financial-assistant-chatbot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Dapatkan Google API Key**
   - Kunjungi [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Buat API key baru
   - Edit file `financial_assistant_chatbot.py` dan ganti API key di line 24

4. **Jalankan aplikasi**
```bash
streamlit run financial_assistant_chatbot.py
```

## 📱 Cara Penggunaan

### 1. Setup Awal
- Buka aplikasi di browser (biasanya `http://localhost:8501`)
- Konfigurasi preferensi (gaya bahasa, domain, level keahlian)

### 2. Chat dengan AI
- Ketik pertanyaan atau permintaan di text area
- AI akan merespons sesuai konfigurasi yang dipilih
- Memory akan menyimpan konteks percakapan

### 3. Quick Analysis
- **Stock Analysis**: Masukkan simbol saham (contoh: AAPL, GOOGL)
- **Crypto Analysis**: Masukkan nama crypto (contoh: bitcoin, ethereum)
- Dapatkan data real-time dan analisis

## 🔧 Konfigurasi Parameter

### Gaya Bahasa
- **Formal**: Bahasa profesional dan teknis
- **Santai**: Bahasa casual dan mudah dipahami

### Domain Pengetahuan
- **Finance**: Fokus pada analisis keuangan dan investasi
- **Crypto**: Spesialisasi cryptocurrency dan blockchain
- **Economics**: Analisis ekonomi makro dan pasar

### Level Keahlian
- **Beginner**: Penjelasan sederhana dan dasar
- **Intermediate**: Analisis menengah dengan detail
- **Advanced**: Analisis mendalam dan teknis

## 📊 Contoh Penggunaan

### Analisis Saham
```
User: "Bagaimana performa saham Apple?"
AI: "Berdasarkan analisis fundamental, AAPL menunjukkan..."
```

### Strategi Crypto
```
User: "Rekomendasikan strategi investasi Bitcoin"
AI: "Untuk investasi Bitcoin, pertimbangkan..."
```

### Perencanaan Keuangan
```
User: "Bagaimana cara diversifikasi portofolio?"
AI: "Diversifikasi portofolio yang efektif meliputi..."
```

## 🛡️ Keamanan

- API Key disimpan di dalam kode (ganti dengan API key Anda)
- Tidak ada data yang disimpan permanen
- Memory dapat di-clear kapan saja

## 📞 Support

Jika mengalami masalah:
1. Pastikan API Key valid
2. Check koneksi internet
3. Restart aplikasi jika diperlukan

## 🎯 Roadmap

- [ ] Integrasi dengan broker API
- [ ] Portfolio tracking
- [ ] Alert system
- [ ] Advanced charting
- [ ] Multi-language support

---

**Powered by Google Gemini AI | Financial Assistant v1.0**

**Author**: I Komang Shri Maha Wira  
**Email**: ikomangshrimahawira@gmail.com
