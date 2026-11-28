[![Canlı Demo](https://img.shields.io/badge/Streamlit-Canlı_Demoyu_Aç-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://solar-panel-yolo11.streamlit.app)

# Thermal Solar PV Anomaly Detection with YOLO11

Bu proje, termal güneş paneli (PV) görüntülerindeki elektriksel ve fiziksel arızaları otonom olarak tespit etmek amacıyla **YOLO11s** mimarisi kullanılarak geliştirilmiştir.

## Veri Seti ve Sınıflar
Eğitim ve test süreçlerinde toplam **7.339 adet** 640x640 boyutunda etiketli termal güneş paneli görüntüsü kullanılmıştır. Model aşağıdaki **8 farklı arıza sınıfını** tespit edebilmektedir:
* `MultiByPassed`
* `MultiDiode`
* `MultiHotSpot`
* `SingleByPassed`
* `SingleDiode`
* `SingleHotSpot`
* `StringOpenCircuit`
* `StringReversedPolarity`

## Eğitim Parametreleri
* **Model Mimarisi:** `YOLO11s` (9.4M parametre)
* **Epoch:** 50
* **Görüntü Boyutu (`imgsz`):** 640x640
* **Batch Size:** 16
* **Donanım:** NVIDIA Tesla T4 GPU

## Performans Metrikleri

### 1. Genel Doğrulama (Validation) ve Test (Unseen Data) Sonuçları

| Metrik | Doğrulama (Validation) | Test Seti (Unseen Data) |
| :--- | :---: | :---: |
| **Precision** | 0.77 | **0.70** |
| **Recall** | 0.74 | **0.79** |
| **mAP50** | 0.77 | **0.84** |
| **mAP50-95** | 0.60 | **0.73** |

### 2. Sınıf Bazlı Doğrulama Performansı ve Mühendislik Analizi

| Arıza Sınıfı | Precision | Recall | mAP50 | mAP50-95 |
| :--- | :---: | :---: | :---: | :---: |
| **MultiByPassed** | 0.841 | 0.930 | 0.974 | 0.804 |
| **SingleByPassed** | 0.884 | 0.897 | 0.937 | 0.772 |
| **StringOpenCircuit** | 0.826 | 0.759 | 0.845 | 0.629 |
| **SingleHotSpot** | 0.832 | 0.706 | 0.830 | 0.655 |
| **MultiHotSpot** | 0.744 | 0.766 | 0.807 | 0.668 |
| **SingleDiode** | 0.730 | 0.680 | 0.782 | 0.622 |
| **StringReversedPolarity** | 0.750 | 0.562 | 0.556 | 0.332 |
| **MultiDiode** | 0.590 | 0.610 | 0.460 | 0.348 |

* **Teknik Değerlendirme:** Bypass diyot (`MultiByPassed`, `SingleByPassed`) ve sıcak nokta (`HotSpot`) arızalarında **%80 - %97** aralığında yüksek tespit başarısı elde edilmiştir. `StringReversedPolarity` sınıfının örnek sayısının azlığı (16 örnek) ve `MultiDiode` sınıfının diğer diyot arızalarıyla görsel benzerliği sebebiyle bu iki sınıfta görece düşük skor alınmıştır; veri artırma (oversampling) ile bu sınıfların performansı daha da iyileştirilebilir.

## Eğitim Grafikleri ve Test Görselleri

### Eğitim Süreci ve Hata Matrisi (Confusion Matrix)
![Results](results.png)
![Confusion Matrix](confusion_matrix.png)

### Test Seti Tahmin Örnekleri

<img width="48%" height="640" alt="test1" src="https://github.com/user-attachments/assets/decccfcc-19d1-4249-a977-0c19a436e00f" />



<img width="48%" height="640" alt="test2" src="https://github.com/user-attachments/assets/751117ff-b515-4b9f-b0f6-43634077a685" />



<img width="48%" height="640" alt="test3" src="https://github.com/user-attachments/assets/370efae0-f8f1-4183-94a9-7bdb3a9348ab" />



<img width="48%" height="640" alt="test4" src="https://github.com/user-attachments/assets/f2a87106-ae27-4efa-ae85-8d14ff224741" />










