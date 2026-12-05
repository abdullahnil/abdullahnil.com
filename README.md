# abdullahnil.com

Abdullah Nil'in kişisel sitesinin sade sürümü (Türkçe + İngilizce): projeler (rolümle birlikte), hakkımda, CV, iletişim. Blog şimdilik yok;
`icerik/yazilar/` klasörüne yazı eklenince menü, ana sayfa bölümü ve RSS kendiliğinden açılır.
Statik site; Python'un standart kütüphanesiyle derlenir, sunucu ya da bağımlılık yok.

```sh
python3 build.py            # _site/ klasörüne derler
python3 build.py --serve    # derler, http://localhost:8000
```

## Diller

Türkçe sayfalar kök adreste (`/projeler/`, `/hakkimda/`…), İngilizceleri `/en/` altında (`/en/projects/`,
`/en/about/`…). Her metnin İngilizcesi aynı adla `.en.md` dosyasında; site metinleri `site.json` → `"en"`, CV ve
yetenekler `cv.json` → `"tr"` / `"en"`. Bir İngilizce dosya yoksa Türkçesi kullanılır. Üst bardaki TR/EN düğmesi
sayfanın öbür dildeki karşılığına gider; sayfalarda ve sitemap'te `hreflang` bağlantıları var.

Proje "yakında" ise (`durum: yakinda`) yalnızca kart görünür, sayfası oluşturulmaz.

## İçerik

| Ne | Nerede |
|---|---|
| Ad, başlık, bağlantılar, ana sayfadaki sayılar | `icerik/site.json` |
| Proje vaka çalışmaları | `icerik/projeler/<kisa-ad>.md` |
| Yazılar | `icerik/yazilar/YYYY-AA-GG-<kisa-ad>.md` |
| İletişim, Kullandıklarım, Yapay zekâ | `icerik/sayfalar/*.md` |
| CV | `icerik/cv.json` |
| Görseller | `statik/gorsel/` (WebP; Markdown'da yalnızca dosya adı yazılır) |

### Proje

```markdown
---
baslik: Drivux
ozet: Kartta ve sayfa başında görünen tek cümle.
sonuc: Kartta "→" ile görünen sonuç cümlesi
tur: Masaüstü uygulaması · Açık kaynak
yil: 2026
etiketler: Python, GTK 4, rclone
kapak: drivux-site.webp
rozet: Açık kaynak
one_cikan: evet          # ana sayfada büyük kart
sira: 2                  # küçük sayı önce
site: https://…
kaynak: https://github.com/…
not: Kaynak kodu özel.   # isteğe bağlı
---
## Sorun
…
![alt yazı](resim.webp "resim altı açıklaması")
```

### Yazı

```markdown
---
baslik: Başlık
tarih: 2026-12-05
ozet: Listede ve paylaşım önizlemesinde görünen özet.
etiketler: Linux, rclone
---
Metin. ## başlık, - liste, 1. liste, > alıntı, ``` kod bloğu, **kalın**, *eğik*, `kod`, [bağlantı](adres).
```

Markdown dönüştürücü ham HTML'e izin vermez.

## Üretilenler

Her sayfa için açıklama, canonical adres ve paylaşım önizlemesi (Open Graph; proje/yazı kapakları, yoksa
`gorsel/og.png`), `sitemap.xml`, `robots.txt`, `rss.xml`, `404.html`. `_headers` (Cloudflare Pages): yalnızca
sitenin kendi betikleri çalışır; dışarıya tek istek Projeler sayfasındaki GitHub depo listesi.
CV sayfası yazdırılınca (PDF olarak kaydet) sade bir özgeçmiş olur.

## Yönlendirmeler

`statik/_redirects` (Cloudflare Pages): `/vestel` → staj raporu, `/cv-pdf` → Drive'daki güncel CV klasörü.
`/cv` sitenin kendi CV sayfasıdır. Site ana alan adına (abdullahnil.com) taşınınca Cloudflare panelindeki eski
**Rules → Redirect Rules** kayıtları (`/vestel`, `/cv`) silinmeli; yoksa önce onlar çalışır.

## Cloudflare

Site, Cloudflare'de **Workers** projesi (`abdullahnilcom`) olarak yayınlanıyor; depo `main` dalına her gönderimde:

| Ayar | Değer |
|---|---|
| Build command | `python3 build.py` |
| Deploy command | `npx wrangler deploy` |
| Root directory | `/` |

`wrangler.jsonc` hangi klasörün (`_site`) yayınlanacağını söyler; `_headers` ve `_redirects` uygulanır.
