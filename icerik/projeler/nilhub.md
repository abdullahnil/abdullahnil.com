---
baslik: nilHub
ozet: Sevdiğim belgeselleri, YouTube programlarını, dersleri ve takip ettiğim kanalları seri seri, sırasıyla izlenebilir biçimde tek sayfada toplayan kişisel izleme seçkim.
sonuc: 340'a yakın kanal, 30'dan fazla seçme seri ve Trakt'taki dizilerim tek adreste
tur: Web sitesi · Kişisel proje
yil: 2026
etiketler: JavaScript, Node.js, YouTube, Trakt, Cloudflare Tunnel
kapak: nilhub-ana.webp
sira: 6
site: https://nilhub.net
not: Kaynak kodu şimdilik özel.
rol: Ne izlediğime, hangi serinin hangi sırayla duracağına ve sitenin nasıl görüneceğine ben karar verdim; içeriği yönetim panelinden kendim ekleyip düzenliyorum. Kodun büyük kısmı Claude ile birlikte yazıldı.
---
## Sorun

İzlediğim şeyler dağınıktı: belgesel serileri YouTube'da farklı kanallara ve oynatma listelerine bölünmüş, bazı
bölümler eksik ya da karışık sıralıydı. Takip ettiğim yüzlerce kanalın yenisini görmek, dizilerimin nerede kaldığını
hatırlamak ayrı ayrı uğraştırıyordu.

## Ne yapıyor?

- Belgeselleri, programları ve dersleri **seri seri** gösteriyor; her seri kendi bölüm listesiyle ve sezonlarıyla
  açılıyor, bir bölüm bitince sıradaki kendiliğinden başlıyor. "Kaldığın yerden devam et" son izlenenleri tutuyor.
- Kategorilere ayrılmış 340'a yakın YouTube kanalının son videolarını yarım saatte bir çekiyor. YouTube API anahtarı
  gerekmiyor.
- Trakt hesabımdaki dizi ve filmleri afişleri ve izleme durumlarıyla gösteriyor.
- İçeriği bir yönetim panelinden ekliyorum: YouTube ya da site bağlantısını yapıştırmak yetiyor, başlığı ve bölümleri
  kendisi buluyor. Her kayıt geri alınabiliyor; sitedeki her şeyin güncel listesi CSV olarak hazır duruyor.
- Videolar varsayılan olarak çerezsiz oynuyor; isteyen ayarlardan YouTube hesabıyla (4K, izleme geçmişi) oynatabiliyor.

![Seri oynatıcı](nilhub-oynatici.webp "Bir seri: bölüm listesi, sıradaki bölüme otomatik geçiş")

## nilAkademi: belgesellerle İngilizce

nilHub'ın içindeki küçük bir dil öğrenme bölümü ([akademi.nilhub.net](https://akademi.nilhub.net)). Her ders tam bir
belgesel: konuşulan her cümle İngilizce ve Türkçe olarak videoyla birlikte akıyor, önemli kalıplar söylendiği anda
anlamı ve notuyla bir kartta açılıyor. Türkçe satır bulanıklaştırılıp yalnızca takılınca açılabiliyor; ders sonunda
kartlar çevrilerek tekrar ediliyor ve bir PDF kitapçık var. Kâr amacı gütmüyor; görüntülerin hakları sahiplerinde.

## Nasıl çalışıyor?

Kendi sunucumda, bağımlılığı olmayan tek bir Node.js uygulaması olarak çalışıyor. Uygulama yalnızca sunucunun içinden
erişilebilir; site Cloudflare Tunnel üzerinden yayında. Veriler tek bir dosyada tutuluyor ve her gün yedekleniyor.
