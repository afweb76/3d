# TEKNIK RAPOR - LTAZ Kapadokya Airport Landside Design

## 1. Proje Bilgileri
- **Proje Adı**: LTAZ Kapadokya Airport - Premium 3D Landside Design
- **İCAO Kodu**: LTAZ
- **Havalimanı**: Nevşehir Kapadokya Havalimanı
- **Tarih**: 2025-2026
- **Geliştirici**: Cline Professional 3D Architectural Modeling

## 2. Araştırma ve Referans Bilgileri

### 2.1 Havalimanı Bilgileri
- **Koordinatlar**: 38° 46′ 35″ N, 34° 31′ 35″ E
- **Elevation**: ≈ 942 m (yeni terminal için)
- **Runway**: 3,000 m (11/29 yönlerinde)
- **Terminal**: Yeni 10,500 m² terminal 16 Şubat 2026'da açıldı
- **Eski Terminal**: 3,500 m² (kapalı)

### 2.2 Landside Alan Tanımı
- **Otopark**: Terminal önünde açık otopark
- **Kapasite**: 9 uçağı park etmek için uçaş durma alanı
- **Araç Sayısı**: İlk fazda 5, tamamlandığında 9 uçaş durağı
- **Yol Kapasitesi**: Yüksek intensiv kullanım için tasarlanmış

### 2.3 Referans Kaynakları
- [1] https://www.nevsehirkapadokyahavalimani.com/en/nevsehir-airport-terminal/
- [2] https://www.nevsehirkapadokyahavalimani.com/en/nevsehir-airport-parking/
- [3] Wikimedia Commons: Nevşehir Kapadokya Airport.jpg (2013 fotoğraf)
- [4] OpenStreetMap Relation: 1233783 (s çevre yolları)
- [5] AirportNavi Nevşehir Parking Guide 2026
- [6] https://commons.wikimedia.org/wiki/Category:Nevşehir_Kapadokya_Airport

### 2.4 Teknik Detaylar (Gözlemlenen/Beyan Edilen)
- Terminal önü tasarımı modern, minimalist çizgi with konumlandırılmış işaretler
- Yatay çizgi ön plak/barrier sistem
- Engelli park alanları belirtilen konumlarda
- Yaya geçitleri terminal giriş/çıkış noktalarında
- Modern aydınlatma reforojenleri

## 3. Modelleme Specifikasyonları

### 3.1 Ana Alanlar
1. **Ana Araç Yolu**: Terminal önüne giden/çizen ana yol
2. **Giriş/Çıkış Bağlantıları**: Çok yönlü trafik akışı
3. **Yolcu İndirme/Bindirme Alanları**: Terminal önü dik yolla
4. **Taksi Bekleme Alanları**: Uçaş durağı önü áreası
5. **Araç Otoparkları**: Açık katlı, barrierlı
6. **Park Çizgileri**: Asfalt/Cimento çizgiler
7. **Engelli Park Alanları**: Belirtilen IP standartları
8. **Kaldırımlar ve Bordürler**: Yapı şeridi ayrımı
9. **Yaya Geçitleri**: Renkli belirtilimli
10. **Otopark Bariyerleri**: Otomatik sistem
11. **Aydınlatma Direkleri**: Modern LED, gündüz/gece
12. **Yönlendirme Tabelaları**: Türkçe + İngilizce
13. **Peyzaj**: Ağaç, bitki, çimen

### 3.2 Geometrik Kalite
- Temel geometrik kutular ve düz yüzemlerden COK
- Profesyonel mimari görselleştirme kalitesi
- Detaylı povrün, kullanım izleri, kir işaretleri
- Gerçekçi cam ve metal yansımalar
- PBR materyaller (2K/4K)

### 3.3 LOD Specifikasyonları
- **LOD0**: Yakın görüş (0-50m) - Maksimum detay
- **LOD1**: Orta görüş (50-200m) - Orta detay
- **LOD2**: Uzun görüş (200m+) - Az detay, optimize edilmiş

## 4. PBR Materyal Specifikasyonları

### 4.1 Asfalt Yüzey
- Base Color: Koyu gri/black with aggregate visible
- Roughness: 0.7-0.8 (yeni) to 0.3-0.5 (kirli)
- Normal Map: Aggregate texture, small cracks
- Metallic: 0.0 (asfalt)
- Ambient Occlusion: Yön ve kullanım izlerine göre

### 4.2 Beton Yüzey
- Base Color: Açık gri, ince gri tonları
- Roughness: 0.5-0.6
- Normal Map: Surface texture, expansion joints
- Metallic: 0.0
- Ambient Occlusion: Expansion joint areas

### 4.3 Cam Materyal
- Base Color: Transparent/very light blue
- Roughness: 0.1-0.2
- Transmission: 1.0
- IOR: 1.5
- Normal Map: Micro-surface details

### 4.4 Metal Materyal (Bariyerler, Tabelalar)
- Base Color: Gri metals, ince raflar
- Roughness: 0.4-0.6
- Metallic: 1.0
- Normal Map: Brushed texture

### 4.5 Yağmur/Depolama Kutuları (isteğe bağlı)

## 5. Aydınlatma Specifikasyonları

### 5.1 Gündüz Aydınlatma
- Yönelici aydınlatma: Güneken açıdan pozisyonlanmış
- Sky exposure: Gerçekçi atmospheric lighting
- Ambient Occlusion: Soft shadows between structures
- Reflections: Environment mapping

### 5.2 Gece Aydınlatma
- Aydınlatma direkleri: Yönlendirilmiş LED emanetler
- Bariyer aydınlatma: Yan enabled, patternli
- Tabelalar: Aydınlatlı veya retroreflektif
- Yol ışıkları: Atıkararlı uniform lighting
- Area lights: Park alanı genleşmesi

## 6. Statik Araç Specifikasyonları

### 6.1 Araç Tipleri
- Passenger Car: Standart sedan, SUV
- Minivan/Pickup: Rental car types
- Bus: Large tour buses
- Motorcycle: Small quantity

### 6.2 Park Pozisyonları
- Regeli parkiş: Matrikel grid
- Engelli park: wider spaces, near terminal
- Drop-off/pick-up zones: Short-term
- Taxi zones: Designated areas

## 7. Yapılandırma ve Sınırlar

### 7.1 Bilinen Sınırlar
- Tam tekniksellik fotoğrafları erişilemez
- Tasarım değişiklikleri 2026'den sonra yapılabilir
- DHMİ (Devlet Havaoportları Meclisi İdaresi) tarifleri uygulanmıştır
- Çevre koşulları (çatı, bitki örtüsü) mevisme

### 7.2 Doğrulanamayan Detaylar (Teknik Raporda Belirtildi)
- Tam araç park uzunluk/genişlik ölçüleri
- Tam trafik akış yönleri
- Tam señet konumları
- Tam aydınlatma muitosunları

### 7.3 Referans Fotoğrafı Koordinatlar
- 38.7764° N, 34.5264° E (havalinani merkezi)
- Çevre: Gülşehir, Nevşehir ili

## 8. MSFS Exporter Ayarları
- glTF Exporter 3.3.2 kullanıldı
- PBR material outputs: baseColor, roughness, normal, metallic
- Texture sizes: 2K default, 4K where available
- LOD settings: Otomatik exporter ayarları
- Ground polygon: Hapلامalı terrain uyumu

## 9. Notlar
- Mevcut LTAZ projesini değiştirilmedi
- Pax, taksi yolları ve pist dosyaları değiştirilmedi
- Sadece landside (termina önü alanı) modeledildi
- Codex/Claude tarafından hazırlanmayan, Cline Tarafıyla oluşturulmuş
- Ücretsiz API ve açık kaynak veriler kullanıldı
- Gerçek Blender ortamında render ve test edilmelidir