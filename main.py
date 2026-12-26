import re
import json

dosya = "test.html"
ogrenci_no_son_iki = 36
baglanti_esigi = sum(int(rakam) for rakam in str(ogrenci_no_son_iki))

with open(dosya, "r", encoding="utf-8") as f:
    html = f.read()

baglantilar = re.findall(
    r'<a\s+[^>]*href=["\']([^"\']+)["\']',
    html,
    re.IGNORECASE
)

formlar = re.findall(
    r'<form\b[^>]*>.*?</form>',
    html,
    re.IGNORECASE | re.DOTALL
)

form_listesi = []
bulgular = []

for baglanti in baglantilar:
    bulgular.append({
        "severity": "Low",
        "aciklama": "Sayfada bir bağlantı bulundu: " + baglanti,
        "öneri": "Bağlantı adresinin doğru ve güvenilir olduğunu kontrol edin."
    })

if len(baglantilar) > baglanti_esigi:
    bulgular.append({
        "severity": "Medium",
        "aciklama": "Sayfada belirlenen esik degerinden fazla baglanti bulundu.",
        "öneri": "Sayfadaki bağlantılar kontrol edilmeli ve gereksiz bağlantılar kaldırılmalıdır."
    })

for form in formlar:
    action = re.search(r'action=["\']([^"\']+)["\']', form, re.IGNORECASE)
    method = re.search(r'method=["\']([^"\']+)["\']', form, re.IGNORECASE)

    if action:
        action_degeri = action.group(1)
    else:
        action_degeri = ""

    if method:
        method_degeri = method.group(1).upper()
    else:
        method_degeri = "GET"

    inputlar = re.findall(r'<input\b[^>]*>', form, re.IGNORECASE)
    selectler = re.findall(r'<select\b[^>]*>', form, re.IGNORECASE)
    textarealar = re.findall(
        r'<textarea\b[^>]*>.*?</textarea>',
        form,
        re.IGNORECASE | re.DOTALL
    )

    input_listesi = []

    for alan in inputlar:
        isim = re.search(r'name=["\']([^"\']+)["\']', alan, re.IGNORECASE)
        tip = re.search(r'type=["\']([^"\']+)["\']', alan, re.IGNORECASE)

        if isim:
            input_ismi = isim.group(1)
        else:
            input_ismi = ""

        if tip:
            input_tipi = tip.group(1)
        else:
            input_tipi = "text"

        input_listesi.append({
            "name": input_ismi,
            "type": input_tipi
        })

    for alan in selectler:
        isim = re.search(r'name=["\']([^"\']+)["\']', alan, re.IGNORECASE)

        if isim:
            input_ismi = isim.group(1)
        else:
            input_ismi = ""

        input_listesi.append({
            "name": input_ismi,
            "type": "select"
        })

    for alan in textarealar:
        isim = re.search(r'name=["\']([^"\']+)["\']', alan, re.IGNORECASE)

        if isim:
            input_ismi = isim.group(1)
        else:
            input_ismi = ""

        input_listesi.append({
            "name": input_ismi,
            "type": "textarea"
        })

    form_listesi.append({
        "action": action_degeri,
        "method": method_degeri,
        "inputs": input_listesi
    })

    sifre_alani = any(
        alan["type"].lower() == "password"
        for alan in input_listesi
    )

    if sifre_alani and method_degeri == "GET":
        bulgular.append({
            "severity": "Critical",
            "aciklama": "Şifre alanı GET yöntemiyle gönderiliyor.",
            "öneri": "Şifre içeren formlarda POST yöntemi kullanılmalı ve HTTPS tercih edilmelidir."
        })

    elif sifre_alani and method_degeri == "POST":
        bulgular.append({
            "severity": "Medium",
            "aciklama": "Formda şifre alanı bulunuyor ve POST yöntemi kullanılıyor.",
            "öneri": "Gerçek sistemlerde şifre gönderimi HTTPS üzerinden yapılmalıdır."
        })

    elif method_degeri == "GET":
        bulgular.append({
            "severity": "Low",
            "aciklama": "Form GET yöntemiyle veri gönderiyor.",
            "öneri": "Hassas bilgiler GET yöntemiyle gönderilmemelidir."
        })

rapor = {
    "dosya": dosya,
    "ogrenci_no_son_iki": ogrenci_no_son_iki,
    "baglanti_esigi": baglanti_esigi,
    "toplam_baglanti": len(baglantilar),
    "baglantilar": baglantilar,
    "toplam_form": len(form_listesi),
    "formlar": form_listesi,
    "bulgular": bulgular
}

with open("rapor.json", "w", encoding="utf-8") as f:
    json.dump(rapor, f, ensure_ascii=False, indent=4)

print("Analiz tamamlandi.")
print("Toplam baglanti:", len(baglantilar))
print("Toplam form:", len(form_listesi))
print("Toplam bulgu:", len(bulgular))
print("Rapor rapor.json dosyasina kaydedildi.")

