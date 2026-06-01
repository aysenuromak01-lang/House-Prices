import streamlit as st
import numpy as np
import joblib

# Eğitilen Modeli Yükle
try:
    model = joblib.load("house_price_model.pkl")
except:
    st.error("Model dosyası bulunamadı! Lütfen önce modeli eğitip kaydedin.")
    st.stop()

st.title("🏡 Ev Fiyatı Tahmin Sistemi (California)")
st.write("Bölgesel verileri girerek tahmini ortalama konut değerini hesaplayın.")

# Kullanıcı Giriş Alanları (Modeldeki sıraya göre)
st.subheader("📍 Konum ve Bölge Bilgileri")
col1, col2 = st.columns(2)
with col1:
    longitude = st.number_input("Boylam (Longitude)", min_value=-125.0, max_value=-114.0, value=-122.23)
with col2:
    latitude = st.number_input("Enlem (Latitude)", min_value=32.0, max_value=42.0, value=37.88)

ocean_prox = st.selectbox("Denize Yakınlık (Ocean Proximity)", 
                          options=["Karada (INLAND)", "Denize 1 Saatten Az (<1H OCEAN)", "Körfeze Yakın (NEAR BAY)", "Denize Yakın (NEAR OCEAN)", "Ada (ISLAND)"])

ocean_val = {"Denize 1 Saatten Az (<1H OCEAN)": 1, "Karada (INLAND)": 2, "Denize Yakın (NEAR OCEAN)": 3, "Körfeze Yakın (NEAR BAY)": 4, "Ada (ISLAND)": 5}[ocean_prox]

st.subheader("📊 Yapısal ve Demografik Bilgiler")
housing_median_age = st.slider("Binaların Yaş Ortalaması", 1, 52, 28)
median_income = st.number_input("Medyan Gelir Seviyesi ($10,000 Ölçeğinde - Örn: 4.5 = 45,000$)", min_value=0.5, max_value=15.0, value=3.8)

total_rooms = st.number_input("Toplam Oda Sayısı", min_value=1, value=2000)
total_bedrooms = st.number_input("Toplam Yatak Odası Sayısı", min_value=1, value=400)
population = st.number_input("Bölge Nüfusu", min_value=1, value=1400)
households = st.number_input("Hanehalkı Sayısı (Ev Sayısı)", min_value=1, value=450)

# Tahmin Butonu
if st.button("Ev Fiyatını Tahmin Et"):
    # Girdileri modelin beklediği formata getir
    input_data = np.array([[longitude, latitude, housing_median_age, total_rooms, 
                            total_bedrooms, population, households, median_income, ocean_val]])
    
    # Tahmin gerçekleştirme
    prediction = model.predict(input_data)[0]
    
    # Negatif değer kontrolü (Model bazen çok uç değerlerde eksiye düşebilir)
    if prediction < 0:
        prediction = 15000.0
        
    st.success(f"💰 Tahmini Ortalama Konut Değeri: **${prediction:,.2f}**")
