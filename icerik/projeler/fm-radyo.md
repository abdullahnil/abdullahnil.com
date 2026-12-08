---
baslik: FM Radyo Alıcı Devresi
ozet: Tek transistörlü süper-rejeneratif FM alıcı. Şemasını ve PCB'sini ekip olarak tasarladık, kartı evde ürettik; 87,5–108 MHz bandındaki yayınlar hoparlörden duyuldu.
sonuc: Breadboard'da çalışmayan devre, ev yapımı PCB'de radyo yayını aldı
tur: Elektronik · Analog Elektronik II projesi
yil: 2026
etiketler: Analog elektronik, RF, KiCad, Proteus, PCB üretimi
kapak: fm-radyo-kapak.webp
belge: fm-radyo-rapor.pdf
sira: 3
rol: Tasarım aşamasında ekiple birlikte çalıştım; proje dokümantasyonunu ve raporu ben hazırladım. Teknik planlamayı ve lehimi Batuhan Albay, kartın üretimini Merve Nur Edikli üstlendi.
---
## Amaç

Analog Elektronik II dersi için az ve kolay bulunan parçayla çalışan bir FM radyo alıcısı tasarlamak, PCB'sini
çizmek, kartı evde üretmek ve çalıştırmak.

## Nasıl çalışıyor?

Devrenin kalbi tek bir S9018 transistörü. **Süper-rejeneratif** yapıda bu transistör bir osilatör gibi sürekli
başlayıp duruyor; antenden gelen zayıf sinyal, osilasyonun ne kadar hızlı başladığını etkiliyor. Böylece tek
transistörle çok yüksek kazanç elde ediliyor. Alıcı, ayar devresinin rezonans eğrisinin kenarına ayarlanınca
frekans değişimleri genlik değişimine dönüşüyor ve ses olarak duyuluyor (**eğim dedektörü**).

![Devrenin blok yapısı: anten, süper-rejeneratif alıcı, ön yükselteç, güç yükselteci, hoparlör](fm-radyo-blok.webp "Sinyal antenden hoparlöre üç kattan geçiyor")

- **Alıcı (S9018):** L1 bobini ve C3 trimer kondansatörü istasyonu seçiyor, RV1 potansiyometresi hassasiyeti ayarlıyor.
- **Ön yükselteç (BC547):** alıcı çıkışındaki birkaç milivoltluk sesi yükseltiyor.
- **Güç yükselteci (LM386):** kazancı 200'e ayarlı; 8 Ω hoparlörü sürüyor.
- Alıcı ve ön yükselteç 1,5 V, LM386 9 V pille çalışıyor; toprak ortak.

![Proteus'ta çizilen devre şeması](fm-radyo-sema.webp "Devre şeması (Proteus)")

## Breadboard'dan PCB'ye

Devreyi önce breadboard'da kurduk. Ses katları çalıştı, hoparlörden ses geldi; ama ses RV1 çevrilince değişmiyor,
alıcı katı sökülünce bile devam ediyordu. Yani alıcı osilasyona girmiyordu. Sebep breadboard'un kendisiydi:
yüksek frekansta kablolar küçük birer bobin gibi davranıyor, gevşek temaslar da kaybı artırıyor.

Bu yüzden devreyi KiCad'de tek katlı, 100 × 70 mm'lik bir karta taşıdık. Evde üretileceği için yolları (1,2 mm)
ve pad'leri standarttan geniş tuttuk.

![KiCad'de tasarlanan alt bakır katman](fm-radyo-pcb.webp "KiCad'de alt bakır katman")

## Kartı evde üretmek

1. **Toner transfer:** yerleşim lazer yazıcıyla transfer kâğıdına basıldı, ütüyle bakır plakaya aktarıldı.
   Tonerin tutmadığı yerler kalıcı kalemle tamamlandı.
2. **Aşındırma:** kart açık havada, eldiven ve gözlükle, hidroklorik asit ve oksijenli su karışımında aşındırıldı.
3. **Delme, onarım, lehim:** kopan iki yol (biri LM386'nın toprağı) izoleli tel ve lehimle onarıldı,
   multimetreyle kontrol edildi.

![Bakıra aktarılmış devre yolları](fm-radyo-toner.webp "Toner transferden sonra, aşındırmadan önce")

![Aşındırma kabındaki kart](fm-radyo-asindirma.webp "Kimyasal aşındırma")

## Sonuç

Lehimden sonra RV1 hoparlörden belirgin bir hışırtı gelene kadar çevrildi; bu, alıcının süper-rejeneratif modda
çalışmaya başladığını gösteriyor. Ardından C3 ile istasyon arandı ve **FM yayınları hoparlörden duyuldu.**
Breadboard'da çalışmayan devrenin PCB'de çalışması, sorunun şemada değil kurulumda olduğunu doğruladı.

![Hoparlöre bağlı, çalışan kart](fm-radyo-calisiyor.webp "Test sırasında hoparlöre bağlı kart")

## Neler öğrendik?

- Yüksek frekanslı devrelerde breadboard ile PCB arasındaki farkı, istenmeyen kapasitans ve endüktansı ilk elden gördük.
- KiCad'de şema, PCB yerleşimi, ERC ve DRC kontrollerini öğrendik.
- İlk kez evde PCB ürettik: baskı, toner transfer, delme, aşındırma, onarım ve lehim.

Şemanın ayrıntıları, parça listesi, Proteus benzetimleri ve üretim adımlarının tamamı raporda.
