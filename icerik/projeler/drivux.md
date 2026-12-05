---
baslik: Drivux
ozet: Linux için Google Drive istemcisi. Drive'ı Dosyalar'da disk olarak bağlıyor, seçilen klasörleri iki yönlü eşitliyor; kurulumu bir sihirbazla.
sonuc: Kendi Drive'ımda klasör taraması 6 dakikadan 0,5 saniyeye indi
tur: Masaüstü uygulaması · Açık kaynak
yil: 2026
etiketler: Python, GTK 4, libadwaita, rclone, systemd
kapak: drivux-site.webp
one_cikan: evet
sira: 2
site: https://drivux.abdullahnil.com
kaynak: https://github.com/abdullahnil/drivux
rol: İhtiyaç, arayüz ve özellik kararları, günlük kullanım ve testler benim; yavaşlık sorununu kendi Drive'ımda fark edip ölçümlerle takip ettim. Kodun büyük kısmı Claude ile birlikte yazıldı.
---
## Sorun

Google'ın Linux için resmi bir Drive uygulaması yok. rclone bu işi çok iyi yapıyor, ama kurulumu komut satırı,
ayar dosyaları ve systemd servisleri gerektiriyor. Ben Drive'ımı Dosyalar uygulamasında, uğraşmadan görmek istedim.

## Ne yapıyor?

- Kurulum sihirbazı: Google hesabını tarayıcıda bağlıyor; istenirse kişinin kendi Google client ID'siyle.
- Drive, Dosyalar'da bir disk olarak görünüyor; seçilen klasörler arka planda iki yönlü eşitleniyor.
- Üst bar simgesi, güncelleme bildirimi, `.rpm` ve `.deb` paketleri, Türkçe ve İngilizce arayüz.

## Hızlandırma

Kullanırken Dosyalar'ın derin klasörlerde takıldığını fark ettim. Drive'ımda 12 seviyeye inen 10.000'den fazla
klasör vardı ve önbellek yalnızca ilk seviyeleri okuyordu. Sürüm 1.6'da klasör ağacının tamamı bağlandıktan sonra
önbelleğe alınıyor; rclone'un herkesin paylaştığı Google kotasına takılıp vazgeçmesi de yeniden deneme ile çözüldü.
Sonuçta 11.059 klasörün tamamı yaklaşık 40 saniyede önbellekte, ağacı gezmek 0,5 saniye.

Kendi Google client ID'sini kurmak isteyenler için adım adım bir [rehber](https://drivux.abdullahnil.com/client-id) de var.
