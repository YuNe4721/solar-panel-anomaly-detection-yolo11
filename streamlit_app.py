import streamlit as st
from ultralytics import YOLO
from PIL import Image
import time

st.set_page_config(page_title="Termal Güneş Paneli Arıza Tespiti", layout="wide")
st.title("Termal Güneş Paneli Arıza Tespit Sistemi (YOLO11s)")
st.write("Solda ham termal görüntü, sağda ise modelin gerçek zamanlı tespit çıktısı yer almaktadır.")

@st.cache_resource
def modeli_yukle():
    return YOLO("best.pt")

model = modeli_yukle()

secim = st.radio(
    "Test Yöntemi Seçin:",
    ["Hazır Örnek 1", "Hazır Örnek 2", "Hazır Örnek 3", "Kendi Görselimi Yükle"],
    horizontal=True
)

gorsel = None
if secim == "Hazır Örnek 1":
    gorsel = Image.open("ornek1.jpg")
elif secim == "Hazır Örnek 2":
    gorsel = Image.open("ornek2.jpg")
elif secim == "Hazır Örnek 3":
    gorsel = Image.open("ornek3.jpg")
else:
    yuklenen = st.file_uploader("Termal görüntü yükleyin (.jpg, .png)", type=["jpg", "jpeg", "png"])
    if yuklenen:
        gorsel = Image.open(yuklenen)

if gorsel is not None:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Orijinal Görüntü (Ham)")
        st.image(gorsel, use_container_width=True)
        
    with col2:
        st.subheader("Model Çıktısı (Canlı Tespit)")
        with st.spinner("YOLO11s görüntüyü analiz ediyor..."):
            baslangic = time.time()
            sonuclar = model.predict(source=gorsel, conf=0.40)
            sure_ms = (time.time() - baslangic) * 1000
            sonuc_gorseli = sonuclar[0].plot()[:, :, ::-1]
            
        st.image(sonuc_gorseli, use_container_width=True)
        tespit_sayisi = len(sonuclar[0].boxes)
        st.success(f"Analiz Süresi: {sure_ms:.1f} ms | Tespit Edilen Arıza: {tespit_sayisi} adet")
