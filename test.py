from ultralytics import YOLO

# Eğitilmiş YOLO11s modelini yükle
model = YOLO("best.pt")

# Test seti üzerinde performans metriklerini hesapla
metrics = model.val(data="data.yaml", split="test")
print(f"Precision: {metrics.box.mp:.2f}")
print(f"Recall:    {metrics.box.mr:.2f}")
print(f"mAP50:     {metrics.box.map50:.2f}")
print(f"mAP50-95:  {metrics.box.map:.2f}")

# Test görselleri üzerinde tahmin yap ve kaydet
model.predict(source="test/images", save=True, conf=0.4)
