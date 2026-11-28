import streamlit as st
from ultralytics import YOLO
from PIL import Image

st.set_page_config(page_title="Termal Güneş Paneli Arıza Tespiti", layout="centered")
st.title("Termal Güneş Paneli Arıza Tespit Sistemi (YOLO11s)")
st.write("Kendi termal panel görüntünüzü yükleyin veya aşağıdaki hazır örneklerden birini seçerek modeli canlı test edin.")

@st.cache_resource
def modeli_yukle():
    return YOLO("best.pt")

model = modeli_yukle()

guven = st.slider("Güven Eşiği (Confidence)", 0.10, 0.90, 0.35, 0.05)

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
    sonuclar = model.predict(source=gorsel, conf=guven)
    sonuc_gorseli = sonuclar[0].plot()[:, :, ::-1]
    st.image(sonuc_gorseli, caption="Tespit Edilen Arızalar", use_container_width=True)
