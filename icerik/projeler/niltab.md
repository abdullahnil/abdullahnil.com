---
baslik: NilTab
ozet: Tarayıcının yeni sekmesini saat, namaz vakitleri, hava durumu, takvim ve sık kullandığım sitelerle dolu bir başlangıç paneline çeviren Chrome, Brave ve Firefox eklentisi.
sonuc: Her yeni sekmede günün planı tek bakışta; hiçbir veri cihazdan çıkmıyor
tur: Tarayıcı eklentisi · Açık kaynak
yil: 2026
etiketler: JavaScript, Chrome Uzantısı (MV3), Firefox, Open-Meteo, Diyanet API
kapak: niltab-ana.webp
sira: 7
site: https://niltab.abdullahnil.com
kaynak: https://github.com/abdullahnil/NilTab
rol: Panelde neyin, nerede, nasıl duracağına ve tasarıma ben karar verdim; her sürümü günlük kullanımımda denedim. Kodun büyük kısmı Claude ile birlikte yazıldı.
---
## Sorun

Gün içinde en sık baktığım şeyler (saat, sıradaki namaz vakti, hava durumu, takvim) ayrı sitelerde ve uygulamalardaydı.
Tarayıcının boş yeni sekmesi ise her gün yüzlerce kez açılıyor ama hiçbir işe yaramıyordu.

## Ne yapıyor?

- **Namaz vakitleri:** Diyanet'in resmi vakitleri (ya da yurt dışı için Aladhan) ve sıradaki vakte saniye saniye geri sayım.
- **Hava durumu:** Open-Meteo'dan anlık durum, saatlik ve 7 günlük tahmin.
- **Takvim:** Google Takvim, takvimi herkese açmadan "iCal biçiminde gizli adres" ile eşitleniyor; tekrarlı etkinlikleri ve
  saat dilimlerini doğru gösteriyor.
- **Siteleri sekme yapma:** Herhangi bir site panelin içinde açılabiliyor; dikey bir kenar çubuğuyla aralarında geçiliyor,
  iki site yan yana açılabiliyor.
- Çizim tahtası, odak modu, dört tema, kendi resmin ya da videon arka plan olarak; Türkçe, İngilizce, Almanca, Rusça ve
  Makedonca.
- Hesap, reklam ve analitik yok; tüm ayarlar tarayıcıda kalıyor.

![Bir sitenin üstünde NilTab şeridi ve kenar çubuğu](niltab-dock.webp "Açılan sitenin üstünde saat, hava ve namaz vakitleri şeridi, solda kenar çubuğu")

## Nasıl çalışıyor?

Framework ve derleme adımı olmayan düz HTML, CSS ve JavaScript. Eklenti, yeni sekme sayfasının yerine geçiyor; açılan
sitelerin üstündeki şerit ve kenar çubuğu sayfanın stilinden etkilenmesin diye ayrı bir Shadow DOM içinde çiziliyor.
Diyanet'in API'si tarayıcıdan doğrudan çağrılamadığı için küçük, bağımlılıksız bir Node.js ara sunucusu var.
Sürümler GitHub'da etiketle otomatik yayınlanıyor.

## Yakında: NilTab TV

Aynı panelin Android TV / Google TV sürümü: televizyonun ana ekranı olarak çalışan; büyük saat, Hicri tarih, namaz
vakitleri, hava durumu ve seçip sıraladığın uygulamaları gösteren bir başlatıcı. Henüz geliştiriliyor.
