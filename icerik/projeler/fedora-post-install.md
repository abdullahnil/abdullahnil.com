---
baslik: fedora-post-install
ozet: Yeni kurulmuş bir Fedora Workstation'ı tek betikle kullanıma hazırlayan kurulum aracı; donanımı kendisi algılıyor ve masaüstünü dondurabilecek güncellemeleri yeniden başlatmaya erteliyor.
sonuc: Temiz bir kurulumdan kullandığım sisteme, iki yeniden başlatmayla
tur: Komut satırı aracı · Açık kaynak
yil: 2026
etiketler: Bash, Fedora, DNF5, Btrfs, NVIDIA, GNOME
kapak: fedora-post-install.webp
sira: 8
kaynak: https://github.com/abdullahnil/fedora-post-install
rol: Adımlar kendi kurulumlarımdan çıktı: hangi ayarların, uygulamaların ve önlemlerin gerektiğine ben karar verdim ve betiği kendi bilgisayarımda denedim. Kodun büyük kısmı Claude ile birlikte yazıldı.
---
## Sorun

Fedora'yı her yeniden kurduğumda aynı işleri elle yapıyordum: RPM Fusion, NVIDIA sürücüsü, kodekler, Btrfs
snapshot'ları, GNOME ayarları, Windows ile çift sistem saati, oyun araçları. Bir de GNOME açıkken mesa ya da
gnome-shell güncellenince masaüstü donabiliyordu.

## Ne yapıyor?

- Donanımı algılıyor (NVIDIA kartı, Btrfs, pil, Windows bölümü) ve yalnızca o bilgisayara uyan adımları çalıştırıyor.
- Masaüstünü dondurabilecek paketlere dokunan güncellemeleri canlı uygulamak yerine bir sonraki yeniden başlatmaya
  erteliyor (`dnf --offline`).
- Her DNF işleminden önce ve sonra Btrfs snapshot'ı alıyor. Sık önerilen eklenti DNF5'te çalışmadığı için bunu
  DNF5'in kendi eklentisiyle kuruyor.
- Tekrar çalıştırılabilir: yapılmış adımları atlıyor. `--dry-run` ile hiçbir şeyi değiştirmeden ne yapacağını
  gösteriyor.
- Uygulamalar, oyun araçları, GNOME eklentileri ve tercihler için işaretlenebilir listeler sunuyor; seçimleri
  özetleyip son bir kez onay istiyor.
