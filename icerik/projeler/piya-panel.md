---
baslik: PIYA Gözlemci Paneli
ozet: Gönüllü olduğum derneğin gözlemci ekibi için aylık görüşme sürecini tek yerde toplayan web paneli: randevu, görüşme notu, önceden doldurulmuş değerlendirme formu ve hatırlatmalar.
sonuc: 21 gözlemci ve 164 gönüllü için hazırlandı; şu an ben kullanıyorum
tur: Web uygulaması · Gönüllü proje
yil: 2026
etiketler: Google Apps Script, JavaScript, Google Takvim, Google Forms
kapak: piya-pano.webp
one_cikan: evet
sira: 1
not: Kaynak kodu derneğe özel; ekran görüntülerindeki adlar uydurmadır.
rol: Fikir, gereksinimler, kullanıcı akışları ve testler benim; derneğin süreci ve formu üzerinden ne gerektiğini ben belirledim, hataların çoğunu kullanırken buldum. Kodun büyük kısmı Claude ile birlikte yazıldı.
---
## Sorun

Pi Gençlik Derneği'nin gözlemci ekibindeyim. Her ay yurtdışındaki 7–8 gönüllüyle birebir görüşüp 28 sayfalık bir
değerlendirme formu dolduruyoruz; son gün ayın 25'i. Randevular takvimde, notlar ayrı bir yerde, form ayrı bir
sekmede, hatırlatmalar WhatsApp'taydı.

## Panel ne yapıyor?

- **Giriş:** e-posta adresine gelen bağlantıyla; şifre ya da Google izni yok. Ekipteki herkes teknik değil, bu
  yüzden en önemli şart buydu.
- **Pano:** ayın gönüllüleri ve durumları (randevu bekleniyor, randevulu, form bekliyor, gönderildi), son güne kalan gün.
- **Randevular:** randevu sayfasından alınan görüşmeler ilgili gönüllünün kartına kendiliğinden düşüyor.
- **Görüşme notu:** değerlendirme formundaki sorularla aynı; kritik bir durum işaretlenince uyarı veriyor.
- **Form:** değerlendirme formu, notlardaki cevaplarla doldurulmuş açılıyor; ekran görüntüsü elle ekleniyor.
- **E-postalar:** ayın başında randevu daveti, 20'sinde hatırlatma, gelmeyenlere (onayla) yeni saat isteği.
- **Yönetim:** ekibin aylık durumu tek tabloda, gönüllüleri gözlemciler arasında atama.

![Görüşme notu penceresi](piya-not.webp "Görüşme notu: formdaki soruların aynısı")

![Yönetim sekmesi](piya-yonetim.webp "Yönetim: her gözlemcinin ayı tek satırda (adlar uydurma)")

## Teknik olarak

Google E-Tablolar ve Apps Script üzerinde çalışıyor; sunucu ya da ücret gerekmiyor ve veriler panelin kurulduğu
hesapta kalıyor. Yayınlamadan önce bir güvenlik gözden geçirmesi yaptık ve giriş yapmamış birinin sunucu
işlevlerine erişemediğini canlı olarak test ettik.

## Durum

Panel şu an benim kullanımımda. Dernekle; paneli derneğin hesabına taşımayı, ekibe açmayı ve ileride değerlendirme
formunu panelin içine almayı konuşacağım.
