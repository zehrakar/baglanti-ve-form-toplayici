# PROJE ÖZETİ
## Bağlantı ve Form Toplayıcı

### 1. Projenin Amacı
Bu projenin amacı, verilen bir HTML dosyasındaki bağlantıları ve form alanlarını Python kullanarak analiz etmek ve sonuçları JSON formatında raporlamaktır.

### 2. Kullanılan Teknolojiler
- Python 3
- re (Düzenli ifadeler) modülü
- json modülü
- Kali Linux

### 3. Çalışma Mantığı
1. `test.html` dosyası okunur.
2. HTML içerisindeki `<a href>` bağlantıları bulunur.
3. `<form>` etiketleri ve form alanları ayrıştırılır.
4. Formların GET ve POST yöntemleri kontrol edilir.
5. Belirlenen kurallara göre bulgular oluşturulur.
6. Sonuçlar `rapor.json` dosyasına kaydedilir.

### 4. Öğrenci Numarasına Özel Değer
Öğrenci numarasının son iki hanesi 36 olarak belirlenmiştir. Bu rakamların toplamı alınarak bağlantı eşiği 9 olarak hesaplanmıştır.

### 5. Test Sonuçları
- Toplam bağlantı: 10
- Toplam form: 3
- Toplam bulgu: 13

### 6. Güvenlik Değerlendirmesi
Şifre içeren formlarda POST yöntemi kullanılması ve HTTPS tercih edilmesi önerilir. GET yöntemiyle veri gönderiminde hassas bilgilerin URL üzerinden taşınma riski bulunmaktadır.

### 7. Çalıştırma
Proje klasöründe aşağıdaki komut kullanılır:

`python3 main.py`

### 8. Proje Dosyaları
- `main.py`: Python analiz kodu
- `test.html`: Test amaçlı HTML sayfası
- `rapor.json`: Analiz sonuçları
- `README.md`: Proje tanıtımı
