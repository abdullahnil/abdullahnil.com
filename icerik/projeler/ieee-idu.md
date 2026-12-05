---
baslik: İDÜ IEEE Öğrenci Kolu sitesi
ozet: Kulübün güvenlik sorunları olan eski sitesini inceledim ve siteyi sunucusuz, iki dilli bir siteye dönüştürdüm; sertifikalar sunucu olmadan doğrulanabiliyor.
sonuc: Sunucu ve veritabanı yok; bakımı bir dosya eklemek kadar kolay
tur: Web sitesi
yil: 2026
etiketler: Python, Statik site, Web Crypto, Cloudflare Pages
kapak: ieee.webp
sira: 5
site: https://ieee.abdullahnil.com
kaynak: https://github.com/abdullahnil/idu-ieee-web
rol: Eski siteyi inceleme, yeniden yapma kararı, içerik yapısı ve yayınlama benim. İnceleme ve kodun büyük kısmı Claude ile birlikte yapıldı.
---
## Sorun

Kulüpten bir arkadaşın emek verip yazdığı sitede koda gömülü şifreler, sayfaya kod sokulabilen dosya yüklemeleri ve
birkaç sayfada sunucu hatası vardı. Bir kulüp sitesi için sunucu bakımı da ayrı bir yüktü.

## Ne yapıldı?

- Site statik olarak yeniden yapıldı; eski içerik ve tasarım fikirleri korundu.
- Etkinlikler, ekip ve duyurular basit dosyalarda; bir duyuru eklemek bir dosya eklemek demek.
- Türkçe ve İngilizce aynı sayfada.
- Sertifika doğrulama sunucusuz: kayıtlar sertifika numarasıyla şifreli olarak sitede duruyor, ziyaretçi numarayı
  girince tarayıcıda çözülüyor.
