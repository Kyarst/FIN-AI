import streamlit as st
import google.generativeai as genai
import json
import os
from datetime import datetime
import pandas as pd
import requests
from typing import Dict, List, Optional
import yfinance as yf

class FinancialAssistantChatbot:
    def __init__(self):
        self.setup_gemini()
        self.memory = []
        self.user_preferences = {
            "language_style": "formal",  # formal/santai
            "domain_focus": "finance",  # finance/economics/crypto
            "expertise_level": "intermediate"  # beginner/intermediate/advanced
        }
        
    def setup_gemini(self):
        """Setup Google Gemini API"""
        # API Key langsung dari kode (ganti dengan API key Anda)
        api_key = "AIzaSyB3cu_mx4dzjgBdRhOzbqTBLhEvLR9OTFA"
        
        if api_key:
            genai.configure(api_key=api_key)
            # Coba model yang tersedia
            try:
                self.model = genai.GenerativeModel('gemini-2.5-flash')
                return True
            except:
                try:
                    self.model = genai.GenerativeModel('gemini-1.5-flash')
                    return True
                except:
                    try:
                        self.model = genai.GenerativeModel('gemini-1.5-pro')
                        return True
                    except:
                        return False
        return False
    
    def get_system_prompt(self):
        """Generate system prompt berdasarkan konfigurasi user"""
        style = self.user_preferences["language_style"]
        domain = self.user_preferences["domain_focus"]
        level = self.user_preferences["expertise_level"]
        
        if style == "formal":
            greeting = "Selamat datang! Saya adalah asisten keuangan profesional Anda."
            tone = "menggunakan bahasa formal dan profesional"
        else:
            greeting = "Halo! Saya asisten keuangan pribadi Anda yang siap membantu! 😊"
            tone = "menggunakan bahasa yang santai dan mudah dipahami"
        
        if domain == "finance":
            expertise = "analisis keuangan, investasi, dan manajemen portofolio"
        elif domain == "crypto":
            expertise = "kriptocurrency, blockchain, dan trading digital"
        else:
            expertise = "ekonomi makro, analisis pasar, dan strategi investasi"
        
        return f"""
        {greeting}
        
        Saya adalah AI Financial Assistant yang {tone}. 
        Spesialisasi saya meliputi: {expertise}.
        
        Level keahlian yang saya sesuaikan: {level}
        
        Fitur yang saya miliki:
        1. Analisis saham dan rekomendasi investasi
        2. Analisis cryptocurrency dan market trends
        3. Kalkulator keuangan dan perencanaan investasi
        4. Memory untuk mengingat preferensi dan riwayat percakapan
        5. Rekomendasi personal berdasarkan profil risiko Anda
        
        Saya akan memberikan analisis yang akurat, rekomendasi yang terinformasi, 
        dan selalu mengingat konteks percakapan kita sebelumnya.
        """
    
    def get_market_data(self, symbol: str, period: str = "1mo") -> Dict:
        """Ambil data market untuk analisis"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            info = ticker.info
            
            if hist.empty:
                return {"error": f"Tidak dapat mengambil data untuk {symbol}"}
            
            latest_price = hist['Close'].iloc[-1]
            price_change = hist['Close'].iloc[-1] - hist['Close'].iloc[-2] if len(hist) > 1 else 0
            price_change_pct = (price_change / hist['Close'].iloc[-2]) * 100 if len(hist) > 1 else 0
            
            return {
                "symbol": symbol,
                "current_price": latest_price,
                "price_change": price_change,
                "price_change_pct": price_change_pct,
                "volume": hist['Volume'].iloc[-1],
                "market_cap": info.get('marketCap', 'N/A'),
                "pe_ratio": info.get('trailingPE', 'N/A'),
                "data": hist.tail(5).to_dict()
            }
        except Exception as e:
            return {"error": f"Error mengambil data: {str(e)}"}
    
    def get_crypto_data(self, symbol: str) -> Dict:
        """Ambil data cryptocurrency"""
        try:
            # Menggunakan CoinGecko API (gratis)
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={symbol}&vs_currencies=idr,usd&include_24hr_change=true"
            response = requests.get(url)
            data = response.json()
            
            if symbol in data:
                return {
                    "symbol": symbol,
                    "price_idr": data[symbol]["idr"],
                    "price_usd": data[symbol]["usd"],
                    "change_24h": data[symbol]["idr_24h_change"]
                }
            else:
                return {"error": f"Tidak dapat menemukan data untuk {symbol}"}
        except Exception as e:
            return {"error": f"Error mengambil data crypto: {str(e)}"}
    
    def add_to_memory(self, user_input: str, bot_response: str):
        """Tambahkan percakapan ke memory"""
        self.memory.append({
            "timestamp": datetime.now().isoformat(),
            "user": user_input,
            "bot": bot_response
        })
        
        # Batasi memory ke 10 percakapan terakhir
        if len(self.memory) > 10:
            self.memory = self.memory[-10:]
    
    def get_context_from_memory(self) -> str:
        """Ambil konteks dari memory untuk memberikan respons yang lebih relevan"""
        if not self.memory:
            return ""
        
        context = "Konteks percakapan sebelumnya:\n"
        for i, conv in enumerate(self.memory[-3:], 1):  # Ambil 3 percakapan terakhir
            context += f"{i}. User: {conv['user']}\n   Bot: {conv['bot']}\n"
        
        return context
    
    def generate_response(self, user_input: str) -> str:
        """Generate response menggunakan Gemini AI"""
        try:
            # Ambil konteks dari memory
            context = self.get_context_from_memory()
            
            # System prompt
            system_prompt = self.get_system_prompt()
            
            # Buat prompt lengkap
            full_prompt = f"""
            {system_prompt}
            
            {context}
            
            Pertanyaan/permintaan user saat ini: {user_input}
            
            Berikan respons yang:
            1. Sesuai dengan gaya bahasa yang sudah dikonfigurasi
            2. Fokus pada domain keuangan/ekonomi yang dipilih
            3. Sesuaikan dengan level keahlian user
            4. Gunakan data market jika relevan
            5. Berikan rekomendasi yang actionable
            
            Jika user bertanya tentang saham atau crypto, berikan analisis mendalam.
            Jika user meminta rekomendasi, berikan beberapa opsi dengan penjelasan.
            """
            
            response = self.model.generate_content(full_prompt)
            return response.text
            
        except Exception as e:
            return f"Maaf, terjadi error: {str(e)}. Pastikan API key sudah benar."
    
    def get_recommendations(self, user_input: str) -> List[str]:
        """Generate rekomendasi berdasarkan input user"""
        recommendations = []
        
        # Analisis kata kunci untuk memberikan rekomendasi
        keywords = user_input.lower()
        
        if any(word in keywords for word in ['saham', 'stock', 'investasi']):
            recommendations.extend([
                "📈 Analisis fundamental saham blue chip",
                "📊 Diversifikasi portofolio saham",
                "💰 Strategi dollar-cost averaging"
            ])
        
        if any(word in keywords for word in ['crypto', 'bitcoin', 'ethereum']):
            recommendations.extend([
                "₿ Analisis trend cryptocurrency",
                "🔒 Strategi HODL vs trading",
                "📱 Diversifikasi portfolio crypto"
            ])
        
        if any(word in keywords for word in ['ekonomi', 'market', 'pasar']):
            recommendations.extend([
                "🌍 Analisis kondisi ekonomi global",
                "📈 Prediksi trend pasar",
                "💼 Strategi hedging risiko"
            ])
        
        return recommendations[:3]  # Maksimal 3 rekomendasi

def main():
    st.set_page_config(
        page_title="Financial AI Assistant",
        page_icon="💰",
        layout="wide"
    )
    
    st.title("🤖 Financial AI Assistant")
    st.markdown("**Personal Productivity Assistant untuk Analisis Ekonomi & Investasi**")
    
    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = FinancialAssistantChatbot()
    
    chatbot = st.session_state.chatbot
    
    # Sidebar untuk konfigurasi
    st.sidebar.header("⚙️ Konfigurasi Assistant")
    st.sidebar.success("✅ API Key sudah dikonfigurasi!")
    
    # Gaya bahasa
    language_style = st.sidebar.selectbox(
        "Gaya Bahasa:",
        ["formal", "santai"],
        index=0 if chatbot.user_preferences["language_style"] == "formal" else 1
    )
    chatbot.user_preferences["language_style"] = language_style
    
    # Domain pengetahuan
    domain_focus = st.sidebar.selectbox(
        "Domain Pengetahuan:",
        ["finance", "crypto", "economics"],
        index=["finance", "crypto", "economics"].index(chatbot.user_preferences["domain_focus"])
    )
    chatbot.user_preferences["domain_focus"] = domain_focus
    
    # Level keahlian
    expertise_level = st.sidebar.selectbox(
        "Level Keahlian:",
        ["beginner", "intermediate", "advanced"],
        index=["beginner", "intermediate", "advanced"].index(chatbot.user_preferences["expertise_level"])
    )
    chatbot.user_preferences["expertise_level"] = expertise_level
    
    # Memory management
    st.sidebar.header("🧠 Memory Management")
    if st.sidebar.button("🗑️ Clear Memory", key="clear_memory_btn"):
        chatbot.memory = []
        st.sidebar.success("Memory cleared!")
    
    st.sidebar.write(f"**Memory Count:** {len(chatbot.memory)}")
    
    # Main chat interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Chat dengan AI Assistant")
        
        # Chat history
        if 'chat_history' not in st.session_state:
            st.session_state.chat_history = []
        
        # Display chat history
        for i, message in enumerate(st.session_state.chat_history):
            if message["role"] == "user":
                st.markdown(f"**👤 Anda:** {message['content']}")
            else:
                st.markdown(f"**🤖 Assistant:** {message['content']}")
        
        # Input area
        user_input = st.text_area("Ketik pesan Anda di sini:", height=100, key="user_input")
        
        col_btn1, col_btn2, col_btn3 = st.columns(3)
        
        with col_btn1:
            if st.button("📤 Kirim", type="primary", key="send_message_btn"):
                if user_input:
                    # Generate response
                    response = chatbot.generate_response(user_input)
                    
                    # Add to chat history
                    st.session_state.chat_history.append({"role": "user", "content": user_input})
                    st.session_state.chat_history.append({"role": "assistant", "content": response})
                    
                    # Add to memory
                    chatbot.add_to_memory(user_input, response)
                    
                    st.rerun()
                else:
                    st.warning("⚠️ Silakan ketik pesan terlebih dahulu!")
        
        with col_btn2:
            if st.button("🔄 Clear Chat", key="clear_chat_btn"):
                st.session_state.chat_history = []
                st.rerun()
    
    with col2:
        st.header("📊 Quick Analysis")
        
        # Stock analysis
        st.subheader("📈 Stock Analysis")
        stock_symbol = st.text_input("Masukkan simbol saham (contoh: AAPL, GOOGL):", key="stock_symbol_input")
        if st.button("Analisis Saham", key="analyze_stock_btn") and stock_symbol:
            with st.spinner("Mengambil data..."):
                market_data = chatbot.get_market_data(stock_symbol.upper())
                if "error" not in market_data:
                    st.success(f"**{market_data['symbol']}**")
                    st.write(f"💰 Harga: ${market_data['current_price']:.2f}")
                    st.write(f"📊 Perubahan: {market_data['price_change_pct']:.2f}%")
                    st.write(f"📈 Volume: {market_data['volume']:,}")
                else:
                    st.error(market_data["error"])
        
        # Crypto analysis
        st.subheader("₿ Crypto Analysis")
        crypto_symbol = st.text_input("Masukkan nama crypto (contoh: bitcoin, ethereum):", key="crypto_symbol_input")
        if st.button("Analisis Crypto", key="analyze_crypto_btn") and crypto_symbol:
            with st.spinner("Mengambil data..."):
                crypto_data = chatbot.get_crypto_data(crypto_symbol.lower())
                if "error" not in crypto_data:
                    st.success(f"**{crypto_data['symbol'].upper()}**")
                    st.write(f"💰 Harga IDR: Rp {crypto_data['price_idr']:,.0f}")
                    st.write(f"💵 Harga USD: ${crypto_data['price_usd']:,.2f}")
                    st.write(f"📊 24h Change: {crypto_data['change_24h']:.2f}%")
                else:
                    st.error(crypto_data["error"])
        
        # Recommendations
        if st.session_state.chat_history:
            st.subheader("💡 Rekomendasi")
            last_user_input = st.session_state.chat_history[-2]["content"] if len(st.session_state.chat_history) >= 2 else ""
            if last_user_input:
                recommendations = chatbot.get_recommendations(last_user_input)
                for rec in recommendations:
                    st.write(f"• {rec}")
    
    # Footer
    st.markdown("---")
    st.markdown("**Powered by Google Gemini AI | Financial Assistant v1.0**")

if __name__ == "__main__":
    main()
