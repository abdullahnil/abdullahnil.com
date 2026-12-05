---
baslik: Tunelux
ozet: Windscribe, WireGuard ve DNS ayarlarını tek pencereden ve GNOME üst barından yöneten küçük bir VPN paneli; Tailscale ile çakışmayı da düzeltiyor.
sonuc: Kendi bilgisayarımda üç ayrı uygulama ve terminal komutunun yerini aldı
tur: Masaüstü uygulaması · GNOME eklentisi · Açık kaynak
yil: 2026
etiketler: Python, GTK 4, GNOME Shell, NetworkManager, WireGuard
kapak: tunelux-pencere.webp
sira: 4
site: https://tunelux.abdullahnil.com
kaynak: https://github.com/abdullahnil/tunelux
rol: Sorunlar kendi kurulumumdan çıktı; hangi VPN'lerin nasıl yönetileceğine, üst bardaki görünüme ve davranışa ben karar verdim ve her sürümü kendi bilgisayarımda denedim. Kodun büyük kısmı Claude ile birlikte yazıldı.
---
## Sorun

Sistem genelinde açtığım şifreli DNS yüzünden Windscribe bağlanmıyordu; o düzelince de VPN açıkken Tailscale ve
uzak masaüstü bağlantılarım çalışmadı. Her VPN'in kendi uygulaması ve kendi ayarları vardı.

## Ne yapıyor?

- Windscribe'ı resmi uygulamanın komut satırı aracıyla, WireGuard bağlantılarını NetworkManager ile açıp kapatıyor;
  her bağlantı için DNS ayarı seçilebiliyor.
- VPN açıkken Tailscale ağına giden trafiğin bozulmaması için gereken kuralı kendisi kuruyor.
- GNOME üst barında küçük bir eklenti: tıkla aç/kapat, sağ tıkla menü; üç görünüm ve konum seçeneği.
- WireGuard sunucusunun adı DNS engeline takılmışsa bağlanmadan önce uyarıyor.

![Üst bar görünümleri](tunelux-ust-bar.webp "Üst bardaki eklenti")
