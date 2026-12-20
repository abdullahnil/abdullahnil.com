#!/usr/bin/env python3
"""abdullahnil.com — Abdullah Nil'in kişisel sitesi (sade sürüm, Türkçe + İngilizce).

    python3 build.py            → _site/ klasörüne derler
    python3 build.py --serve    → derler ve http://localhost:8000 adresinde sunar

İçerik `icerik/` klasöründedir. Her metnin Türkçesi `<ad>.md`, İngilizcesi `<ad>.en.md`:
    site.json                  ad, bağlantılar, sosyal hesaplar; "en" altında İngilizce metinler
    projeler/<ad>.md|.en.md    projeler (üst bilgi + Markdown); "durum: yakinda" → kart, sayfa yok
    yazilar/…                  (isteğe bağlı) yazılar; yoksa menü ve RSS kapalı
    sayfalar/<ad>.md|.en.md    hakkimda, iletisim, kullandiklarim, yapay-zeka
    cv.json                    özgeçmiş ve yetenekler ("tr" ve "en")
Türkçe sayfalar kök adreste, İngilizceleri /en/ altında. Yalnızca Python'un standart kütüphanesi kullanılır.
"""

import datetime as dt
import hashlib
import html
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent
ICERIK = KOK / "icerik"
CIKTI = KOK / "_site"
DILLER = ("tr", "en")

AYLAR = {
    "tr": ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
}

# Sayfa anahtarı → her dildeki adres
YOL = {
    "ana": {"tr": "/", "en": "/en/"},
    "projeler": {"tr": "/projeler/", "en": "/en/projects/"},
    "hakkimda": {"tr": "/hakkimda/", "en": "/en/about/"},
    "cv": {"tr": "/cv/", "en": "/en/cv/"},
    "iletisim": {"tr": "/iletisim/", "en": "/en/contact/"},
    "kullandiklarim": {"tr": "/kullandiklarim/", "en": "/en/uses/"},
    "yapay-zeka": {"tr": "/yapay-zeka/", "en": "/en/ai/"},
    "yazilar": {"tr": "/yazilar/", "en": "/en/writing/"},
}

UI = {
    "tr": {
        "atla": "İçeriğe geç", "menu": "Ana menü", "tema": "Açık/koyu tema", "menu_ac": "Menü", "dil": "English",
        "ana": "Ana sayfa", "projeler": "Projeler", "hakkimda": "Hakkımda", "cv": "CV", "iletisim": "İletişim",
        "yazilar": "Yazılar", "kullandiklarim": "Kullandıklarım", "tumu": "Tümü", "geri_projeler": "← Projeler",
        "site_ac": "Siteyi aç", "kaynak": "Kaynak kodu", "belge": "Raporu indir (PDF)", "rolum": "Benim rolüm", "yz_nasil": "Yapay zekâyla nasıl çalışıyorum?",
        "nasil": "Nasıl geliştiriyorum?", "ayrintilar": "Ayrıntılar", "takip": "Beni takip et", "medya": "Medya",
        "eposta": "E-posta", "mesaj": "Bir mesaj gönder", "diger_projeler": "Diğer projeler",
        "github_diger": "GitHub'daki diğer projeler", "yukleniyor": "Yükleniyor…", "github_gor": "GitHub profilinde gör →",
        "yakinda": "Yakında", "proje": "Proje",
        "projeler_giris": "Her biri kendi ihtiyacımdan, okulumdan ya da gönüllü olduğum bir topluluğun ihtiyacından çıktı. Yazılım projelerini <a href=\"/yapay-zeka/\">yapay zekâ destekli</a> geliştiriyorum; sayfalarında sorunu, projenin ne yaptığını ve benim rolümü anlattım.",
        "hakkimda_kisa": "Hakkımda", "hakkimda_devam": "Devamı",
        "yz_alt": "Projelerimi yapay zekâ destekli geliştiriyorum:", "nasil_kisa": "nasıl?",
        "eski_site": "Eski site", "harita": "İnternet haritam", "statik": "Bu site statik; çerez ya da izleme yok.",
        "bulunamadi_bas": "Bu sayfa yok.", "bulunamadi_giris": "Adres değişmiş ya da yanlış yazılmış olabilir.",
        "pdf": "PDF olarak kaydet", "egitim": "Eğitim", "deneyim": "Deneyim", "topluluklar": "Topluluklar ve gönüllülük",
        "cv_projeler": "Projeler", "beceriler": "Beceriler", "diller": "Diller", "ilgi": "İlgi alanları",
        "yetenekler": "Yetenekler", "okuma": "dk okuma", "onceki": "← Önceki", "sonraki": "Sonraki →",
        "sosyal": "Sosyal medya", "baglanti": "Bağlantı",
    },
    "en": {
        "atla": "Skip to content", "menu": "Main menu", "tema": "Light/dark theme", "menu_ac": "Menu", "dil": "Türkçe",
        "ana": "Home", "projeler": "Projects", "hakkimda": "About", "cv": "CV", "iletisim": "Contact",
        "yazilar": "Writing", "kullandiklarim": "Uses", "tumu": "All", "geri_projeler": "← Projects",
        "site_ac": "Open site", "kaynak": "Source code", "belge": "Download report (PDF)", "rolum": "My role", "yz_nasil": "How I work with AI",
        "nasil": "How I build things", "ayrintilar": "Details", "takip": "Follow me", "medya": "Media",
        "eposta": "Email", "mesaj": "Send a message", "diger_projeler": "More projects",
        "github_diger": "Other projects on GitHub", "yukleniyor": "Loading…", "github_gor": "See my GitHub profile →",
        "yakinda": "Coming soon", "proje": "Project",
        "projeler_giris": "Each one came from my own needs, my studies or a community I volunteer for. I build the software projects <a href=\"/en/ai/\">with AI assistance</a>; each page explains the problem, what the project does and my role.",
        "hakkimda_kisa": "About me", "hakkimda_devam": "More",
        "yz_alt": "I build my projects with AI assistance:", "nasil_kisa": "how?",
        "eski_site": "Old site", "harita": "My web map", "statik": "This site is static: no cookies, no tracking.",
        "bulunamadi_bas": "This page doesn't exist.", "bulunamadi_giris": "The address may have changed or been mistyped.",
        "pdf": "Save as PDF", "egitim": "Education", "deneyim": "Experience", "topluluklar": "Organisations and volunteering",
        "cv_projeler": "Projects", "beceriler": "Skills", "diller": "Languages", "ilgi": "Interests",
        "yetenekler": "Skills", "okuma": "min read", "onceki": "← Previous", "sonraki": "Next →",
        "sosyal": "Social media", "baglanti": "Link",
    },
}


# ---------------------------------------------------------------- yardımcılar

def e(s) -> str:
    return html.escape(str(s), quote=True)


def guvenli_adres(adres: str) -> str:
    adres = adres.strip()
    if re.match(r"^(https?:|mailto:|/|#|\./|[\w.-]+\.(webp|png|jpg|svg)$)", adres, re.I):
        return adres
    return "#"


def satir_ici(metin: str) -> str:
    kodlar: list[str] = []

    def kod_ayir(m):
        kodlar.append(f"<code>{e(m.group(1))}</code>")
        return f"\x00{len(kodlar) - 1}\x00"

    metin = re.sub(r"`([^`]+)`", kod_ayir, metin)
    metin = e(metin)
    metin = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", metin)
    metin = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", metin)

    def baglanti(m):
        adres = guvenli_adres(html.unescape(m.group(2)))
        dis = ' target="_blank" rel="noopener"' if adres.startswith("http") else ""
        return f'<a href="{e(adres)}"{dis}>{m.group(1)}</a>'

    metin = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", baglanti, metin)
    return re.sub(r"\x00(\d+)\x00", lambda m: kodlar[int(m.group(1))], metin)


def markdown(metin: str, gorsel_kok: str = "/gorsel/") -> str:
    """##/### başlık, paragraf, - ve 1. listeler, > alıntı, ``` kod bloğu, ![resim](dosya "açıklama"),
    **kalın**, *eğik*, `kod`, [bağlantı](adres). Ham HTML kaçırılır."""
    cikti: list[str] = []
    satirlar = metin.strip("\n").splitlines()
    i = 0
    liste_re = r"^\s*([-*]|\d+\.)\s"

    def paragraf_bitti(s: str) -> bool:
        return (not s.strip() or s.startswith("```") or re.match(r"^#{2,4}\s", s) is not None
                or re.match(liste_re, s) is not None or s.startswith(">") or s.startswith("!["))

    while i < len(satirlar):
        s = satirlar[i]
        if not s.strip():
            i += 1
            continue
        if s.startswith("```"):
            dil = s[3:].strip()
            i += 1
            kod = []
            while i < len(satirlar) and not satirlar[i].startswith("```"):
                kod.append(satirlar[i])
                i += 1
            i += 1
            sinif = f' class="dil-{e(dil)}"' if dil else ""
            cikti.append(f"<pre{sinif}><code>{e(chr(10).join(kod))}</code></pre>")
            continue
        if m := re.match(r"^(#{2,4})\s+(.*)", s):
            seviye = len(m.group(1))
            kimlik = re.sub(r"[^\w]+", "-", m.group(2).lower()).strip("-")
            cikti.append(f'<h{seviye} id="{e(kimlik)}">{satir_ici(m.group(2))}</h{seviye}>')
            i += 1
            continue
        if m := re.match(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\s*$', s):
            adres = m.group(2) if "/" in m.group(2) else gorsel_kok + m.group(2)
            alt_yazi = f"<figcaption>{satir_ici(m.group(3))}</figcaption>" if m.group(3) else ""
            cikti.append(f'<figure><img src="{e(guvenli_adres(adres))}" alt="{e(m.group(1))}" loading="lazy">{alt_yazi}</figure>')
            i += 1
            continue
        if s.startswith(">"):
            alinti = []
            while i < len(satirlar) and satirlar[i].startswith(">"):
                alinti.append(satirlar[i][1:].strip())
                i += 1
            cikti.append(f"<blockquote>{markdown(chr(10).join(alinti), gorsel_kok)}</blockquote>")
            continue
        if re.match(liste_re, s):
            sirali = bool(re.match(r"^\s*\d+\.", s))
            ogeler = []
            while i < len(satirlar) and re.match(liste_re, satirlar[i]):
                oge = re.sub(r"^\s*([-*]|\d+\.)\s+", "", satirlar[i])
                i += 1
                while (i < len(satirlar) and satirlar[i].startswith("  ") and satirlar[i].strip()
                       and not re.match(liste_re, satirlar[i])):
                    oge += " " + satirlar[i].strip()
                    i += 1
                ogeler.append(f"<li>{satir_ici(oge)}</li>")
            etiket = "ol" if sirali else "ul"
            cikti.append(f"<{etiket}>{''.join(ogeler)}</{etiket}>")
            continue
        paragraf = []
        while i < len(satirlar) and not (paragraf and paragraf_bitti(satirlar[i])):
            paragraf.append(satirlar[i].strip())
            i += 1
        cikti.append(f"<p>{satir_ici(' '.join(paragraf))}</p>")
    return "\n".join(cikti)


def ust_bilgili(yol: Path) -> tuple[dict, str]:
    metin = yol.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", metin, re.S)
    if not m:
        sys.exit(f"{yol}: üst bilgi (--- … ---) yok")
    bilgi = {}
    for satir in m.group(1).splitlines():
        if ":" in satir:
            k, v = satir.split(":", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] == '"':
                v = v[1:-1].replace('\\"', '"')
            bilgi[k.strip()] = v
    return bilgi, m.group(2)


def dil_dosyasi(klasor: Path, ad: str, dil: str) -> Path:
    """<ad>.en.md varsa onu, yoksa (Türkçe) <ad>.md'yi verir."""
    if dil != "tr":
        yol = klasor / f"{ad}.{dil}.md"
        if yol.exists():
            return yol
    return klasor / f"{ad}.md"


def tarih_yaz(t: dt.date, dil: str) -> str:
    ay = AYLAR[dil][t.month - 1]
    return f"{t.day} {ay} {t.year}" if dil == "tr" else f"{ay} {t.day}, {t.year}"


def liste(s: str) -> list[str]:
    return [x.strip() for x in s.split(",") if x.strip()]


# ---------------------------------------------------------------- içerik

SITE = json.loads((ICERIK / "site.json").read_text(encoding="utf-8"))
CV = json.loads((ICERIK / "cv.json").read_text(encoding="utf-8"))


def S(anahtar: str, dil: str):
    """Site metni: İngilizcesi site.json → "en" altında; yoksa Türkçesi."""
    if dil != "tr" and anahtar in SITE.get(dil, {}):
        return SITE[dil][anahtar]
    return SITE[anahtar]


def projeleri_oku(dil: str) -> list[dict]:
    projeler = []
    klasor = ICERIK / "projeler"
    for yol in sorted(klasor.glob("*.md")):
        if yol.stem.count(".") or yol.name.endswith(f".{dil}.md"):
            continue   # dil dosyaları ayrıca okunur
        b, govde = ust_bilgili(dil_dosyasi(klasor, yol.stem, dil))
        tr, _ = ust_bilgili(yol)
        for ortak in ("kapak", "sira", "one_cikan", "site", "kaynak", "belge", "durum", "yil"):
            b.setdefault(ortak, tr.get(ortak, ""))
        b["kisa_ad"] = yol.stem
        b["govde"] = govde
        b["etiketler"] = liste(b.get("etiketler", "") or tr.get("etiketler", ""))
        b["sira"] = int(b.get("sira") or 99)
        projeler.append(b)
    return sorted(projeler, key=lambda p: p["sira"])


def yazilari_oku(dil: str) -> list[dict]:
    yazilar = []
    for yol in sorted((ICERIK / "yazilar").glob("*.md")):
        if yol.stem.endswith(".en") and dil == "tr":
            continue
        if dil == "en" and not yol.stem.endswith(".en"):
            continue
        b, govde = ust_bilgili(yol)
        b["kisa_ad"] = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", yol.stem).removesuffix(".en")
        b["tarih"] = dt.date.fromisoformat(b["tarih"])
        b["govde"] = govde
        b["etiketler"] = liste(b.get("etiketler", ""))
        b["sure"] = max(1, math.ceil(len(re.findall(r"\w+", govde)) / 200))
        yazilar.append(b)
    return sorted(yazilar, key=lambda y: y["tarih"], reverse=True)


# ---------------------------------------------------------------- şablon

SIMGE = {
    "github": '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2zM4 2a2 2 0 1 1 0 4 2 2 0 0 1 0-4z"/>',
    "x": '<path d="M4 4l16 16M20 4L4 20"/>',
    "izle": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M10 8.5v5l4.5-2.5z"/><path d="M8 21h8"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
    "youtube": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z"/>',
    "muzik": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="m11 10.5 2.5 1.5-2.5 1.5z"/>',
    "eposta": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "rss": '<path d="M4 11a9 9 0 0 1 9 9M4 4a16 16 0 0 1 16 16"/><circle cx="5" cy="19" r="1"/>',
    "ok": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "dis": '<path d="M7 17 17 7M8 7h9v9"/>',
    "indir": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "gunes": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "ay": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "yazdir": '<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="7"/>',
    "radyo": '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="m7 8 9-5"/><circle cx="15.5" cy="14" r="2.5"/><path d="M6.5 12h4M6.5 16h4"/>',
    "konum": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "okul": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
}


def simge(ad: str, boyut: int = 18) -> str:
    return f'<svg class="simge" width="{boyut}" height="{boyut}" viewBox="0 0 24 24" aria-hidden="true">{SIMGE[ad]}</svg>'


YAZI_VAR = {d: bool(yazilari_oku(d)) for d in DILLER}
# Logo (statik/gorsel/an-logo.svg): sayfaya gömülür ki metin rengini alsın (açık/koyu tema)
# Üst bar için kutu harflere göre kırpılır (harfler 800'lük kutunun ortasında, yaklaşık 127–673 × 267–533)
LOGO = (KOK / "statik" / "gorsel" / "an-logo.svg").read_text(encoding="utf-8").strip().replace(
    'viewBox="0 0 800 800"', 'viewBox="117 257 566 286"', 1).replace(
    '<svg ', '<svg class="logo-svg" width="40" height="20" aria-hidden="true" focusable="false" ', 1)


def menu_ogeleri(dil: str) -> list[tuple[str, str]]:
    anahtarlar = ["ana", "projeler", "hakkimda", "cv", "iletisim"]
    if YAZI_VAR[dil]:
        anahtarlar.insert(2, "yazilar")
    return [(YOL[k][dil], UI[dil][k]) for k in anahtarlar]


def sayfa(dil: str, yol: str, karsilik: str, baslik: str, govde: str, aciklama: str = "", gorsel: str = "",
          tur: str = "website", sinif: str = "") -> str:
    u = UI[dil]
    kok = SITE["adres"].rstrip("/")
    ad = SITE["ad"]
    tam_baslik = baslik if yol in ("/", "/en/") else f"{baslik} · {ad}"
    aciklama = aciklama or S("aciklama", dil)
    og = kok + "/gorsel/" + (gorsel or "og.png")
    menu = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if (yol == h or (h not in ("/", "/en/") and yol.startswith(h))) else ""}>{e(a)}</a>'
        for h, a in menu_ogeleri(dil))
    diger_dil = "en" if dil == "tr" else "tr"
    tr_yol, en_yol = (yol, karsilik) if dil == "tr" else (karsilik, yol)
    alternatif = (f'<link rel="alternate" hreflang="tr" href="{kok}{tr_yol}">\n'
                  f'<link rel="alternate" hreflang="en" href="{kok}{en_yol}">\n'
                  f'<link rel="alternate" hreflang="x-default" href="{kok}{tr_yol}">') if karsilik else ""
    sosyal = "".join(f'<a href="{e(s["adres"])}" target="_blank" rel="noopener">{simge(s["simge"])} {e(s["ad"])}</a>'
                     for s in SITE["sosyal"] + SITE.get("medya", []))
    rss = f'<link rel="alternate" type="application/rss+xml" title="{e(ad)}" href="{"/en" if dil == "en" else ""}/rss.xml">' if YAZI_VAR[dil] else ""
    return f"""<!doctype html>
<html lang="{dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(tam_baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<link rel="canonical" href="{kok}{e(yol)}">
{alternatif}
{'' if SITE.get('indeksle', True) else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="{tur}">
<meta property="og:title" content="{e(tam_baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:url" content="{kok}{e(yol)}">
<meta property="og:image" content="{e(og)}">
<meta property="og:locale" content="{'tr_TR' if dil == 'tr' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7f6f3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111214" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/gorsel/apple-touch-icon.png">
{rss}
<link rel="stylesheet" href="/site.css?v={VARLIK_SURUMU}">
<script src="/tema.js?v={VARLIK_SURUMU}"></script>
</head>
<body class="{sinif}">
<a class="atla" href="#icerik">{u['atla']}</a>
<header class="ust">
  <div class="kap ust-ic">
    <a class="marka" href="{YOL['ana'][dil]}"><img class="avatar" src="/gorsel/an-kucuk.webp" alt="" width="32" height="32"><span>{e(ad)}</span></a>
    <nav class="menu" id="menu" aria-label="{u['menu']}">{menu}</nav>
    <div class="ust-dugmeler">
      <a class="dil-dugme" href="{e(karsilik or YOL['ana'][diger_dil])}" hreflang="{diger_dil}" lang="{diger_dil}" title="{u['dil']}">{diger_dil.upper()}</a>
      <button class="tema" type="button" aria-label="{u['tema']}">{simge("gunes")}{simge("ay")}</button>
      <button class="menu-ac" type="button" aria-label="{u['menu_ac']}" aria-controls="menu" aria-expanded="false">{simge("menu", 20)}</button>
    </div>
  </div>
</header>
<main id="icerik">
{govde}
</main>
<footer class="alt">
  <div class="kap alt-ic">
    <div><strong>{e(ad)}</strong><p>{e(S('kisa', dil))}</p></div>
    <div class="alt-baglantilar">
      {sosyal}
      <a href="#" class="eposta-baglanti" data-k="{e(SITE['eposta'][0])}" data-a="{e(SITE['eposta'][1])}">{simge("eposta")} {u['eposta']}</a>
      {f'<a href="{"/en" if dil == "en" else ""}/rss.xml">{simge("rss")} RSS</a>' if YAZI_VAR[dil] else ''}
    </div>
    <p class="kucuk">{u['yz_alt']} <a href="{YOL['yapay-zeka'][dil]}">{u['nasil_kisa']}</a></p>
    <p class="kucuk">© {dt.date.today().year} {e(ad)} · <a href="{YOL['kullandiklarim'][dil]}">{u['kullandiklarim']}</a> · <a href="{e(SITE['eski_site'])}">{u['eski_site']}</a> · <a href="{e(SITE['harita'])}">{u['harita']}</a> · {u['statik']}</p>
  </div>
</footer>
<script src="/site.js?v={VARLIK_SURUMU}" defer></script>
</body>
</html>
"""


def etiketler(liste_: list[str]) -> str:
    return "".join(f'<span class="etiket">{e(x)}</span>' for x in liste_)


def proje_adresi(p: dict, dil: str) -> str:
    return f"{YOL['projeler'][dil]}{p['kisa_ad']}/"


def proje_karti(p: dict, dil: str, buyuk: bool = False) -> str:
    yakinda = p.get("durum") == "yakinda"
    if p.get("kapak"):
        kapak = f'<img src="/gorsel/{e(p["kapak"])}" alt="" loading="lazy" width="1600" height="975">'
    else:
        kapak = f'<div class="kapak-bos">{simge(p.get("simge", "radyo"), 56)}</div>'
    rozet_metni = UI[dil]["yakinda"] if yakinda else p.get("rozet", "")
    rozet = f'<span class="rozet">{e(rozet_metni)}</span>' if rozet_metni else ""
    icerik = f"""<div class="kapak">{kapak}{rozet}</div>
  <div class="proje-metin">
    <h3>{e(p['baslik'])}</h3>
    <p>{e(p['ozet'])}</p>
    {f'<p class="sonuc">{e(p["sonuc"])}</p>' if p.get("sonuc") else ""}
    <div class="etiketler">{etiketler(p['etiketler'][:4])}</div>
  </div>"""
    if yakinda:
        return f'<div class="proje-kart yakinda{" buyuk" if buyuk else ""}">{icerik}</div>'
    return f'<a class="proje-kart{" buyuk" if buyuk else ""}" href="{proje_adresi(p, dil)}">{icerik}</a>'


def yazi_satiri(y: dict, dil: str) -> str:
    return f"""<a class="yazi-satir" href="{YOL['yazilar'][dil]}{e(y['kisa_ad'])}/">
  <time datetime="{y['tarih'].isoformat()}">{tarih_yaz(y['tarih'], dil)}</time>
  <span class="yazi-baslik">{e(y['baslik'])}</span>
  <span class="yazi-ozet">{e(y['ozet'])}</span>
  <span class="yazi-sure">{y['sure']} {UI[dil]['okuma']}</span>
</a>"""


def sosyal_bar(dil: str) -> str:
    u = UI[dil]

    def satir(s, sinif=""):
        alt = s.get(f"alt_{dil}", s["alt"])
        return (f'<a class="sosyal{sinif}" href="{e(s["adres"])}" target="_blank" rel="noopener">'
                f'<span class="sosyal-simge">{simge(s["simge"], 20)}</span>'
                f'<span><strong>{e(s["ad"])}</strong><small>{e(alt)}</small></span>{simge("dis", 14)}</a>')
    medya = "".join(satir(m, " medya") for m in SITE.get("medya", []))
    return f"""<aside class="sosyal-bar" aria-label="{u['sosyal']}">
    <h2>{u['takip']}</h2>
    <div class="sosyal-liste">{''.join(satir(s) for s in SITE['sosyal'])}</div>
    {f'<h2>{u["medya"]}</h2><div class="sosyal-liste">{medya}</div>' if medya else ''}
    <a class="sosyal eposta-baglanti" href="#" data-k="{e(SITE['eposta'][0])}" data-a="{e(SITE['eposta'][1])}"><span class="sosyal-simge">{simge("eposta", 20)}</span><span><strong>{u['eposta']}</strong><small>{u['mesaj']}</small></span></a>
  </aside>"""


def sosyal_serit() -> str:
    ogeler = [(False, x) for x in SITE["sosyal"]] + [(True, x) for x in SITE.get("medya", [])]
    return "".join(f'<a class="{"medya" if m else ""}" href="{e(s["adres"])}" target="_blank" rel="noopener" aria-label="{e(s["ad"])}" title="{e(s["ad"])}">{simge(s["simge"], 20)}<span>{e(s["ad"])}</span></a>'
                   for m, s in ogeler)


# ---------------------------------------------------------------- sayfalar

def ana_sayfa(dil, projeler, yazilar) -> str:
    u = UI[dil]
    one = [p for p in projeler if p.get("one_cikan") == "evet"]
    diger = [p for p in projeler if p.get("one_cikan") != "evet"]
    sayilar = "".join(f'<div class="sayi"><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in S("sayilar", dil))
    yazi_bolumu = f"""
<section class="kap bolum">
  <div class="bolum-bas"><h2>{u['yazilar']}</h2><a href="{YOL['yazilar'][dil]}">{u['tumu']} {simge("ok", 16)}</a></div>
  <div class="yazi-liste">{''.join(yazi_satiri(y, dil) for y in yazilar[:4])}</div>
</section>""" if yazilar else ""
    return f"""
<section class="kahraman kap">
  <p class="ust-yazi">{e(S('kisa', dil))}</p>
  <h1>{e(S('baslik', dil))}</h1>
  <p class="giris">{e(S('giris', dil))}</p>
  <div class="dugmeler">
    <a class="dugme ana" href="{YOL['projeler'][dil]}">{u['projeler']} {simge("ok")}</a>
    <a class="dugme" href="{YOL['hakkimda'][dil]}">{u['hakkimda']}</a>
    <a class="dugme" href="{YOL['cv'][dil]}">CV</a>
  </div>
  <nav class="sosyal-serit" aria-label="{u['sosyal']}">{sosyal_serit()}</nav>
  <div class="sayilar">{sayilar}</div>
</section>

<section class="kap bolum yanli">
  <div class="yanli-ana">
    <div class="bolum-bas"><h2>{u['projeler']}</h2><a href="{YOL['projeler'][dil]}">{u['tumu']} {simge("ok", 16)}</a></div>
    <div class="proje-izgara one">{''.join(proje_karti(p, dil, True) for p in one)}</div>
    <div class="proje-izgara">{''.join(proje_karti(p, dil) for p in diger[:3])}</div>
  </div>
  {sosyal_bar(dil)}
</section>
{yazi_bolumu}
<section class="kap bolum">
  <div class="hakkimda-kutu">
    <img src="/gorsel/an.webp" alt="{e(SITE['ad'])}" width="120" height="120">
    <div>
      <h2>{u['hakkimda_kisa']}</h2>
      <p>{e(S('hakkimda_ozet', dil))}</p>
      <a class="dugme" href="{YOL['hakkimda'][dil]}">{u['hakkimda_devam']} {simge("ok", 16)}</a>
    </div>
  </div>
</section>

<section class="kap bolum">
  <div class="not-kutusu">
    <h2>{u['nasil']}</h2>
    <p>{e(S('yz_not', dil))} <a href="{YOL['yapay-zeka'][dil]}">{u['ayrintilar']}</a></p>
  </div>
</section>
"""


def projeler_sayfasi(dil, projeler) -> str:
    u = UI[dil]
    return f"""
<section class="kap sayfa-bas">
  <h1>{u['projeler']}</h1>
  <p class="giris">{u['projeler_giris']}</p>
</section>
<section class="kap bolum"><div class="proje-izgara">{''.join(proje_karti(p, dil) for p in projeler)}</div></section>
<section class="kap bolum">
  <div class="bolum-bas"><h2>{u['github_diger']}</h2><a href="https://github.com/{e(SITE['github'])}" target="_blank" rel="noopener">GitHub {simge("dis", 16)}</a></div>
  <div class="repo-liste" id="repolar" data-kullanici="{e(SITE['github'])}" data-gizle="{e(','.join(SITE['gizli_repolar']))}" data-gor="{e(u['github_gor'])}"><p class="kucuk">{u['yukleniyor']}</p></div>
</section>
"""


def proje_sayfasi(dil, p, projeler) -> str:
    u = UI[dil]
    baglantilar = []
    for anahtar, ad in (("site", u["site_ac"]), ("kaynak", u["kaynak"])):
        if p.get(anahtar):
            baglantilar.append(f'<a class="dugme{" ana" if anahtar == "site" else ""}" href="{e(p[anahtar])}" target="_blank" rel="noopener">{ad} {simge("dis", 16)}</a>')
    if p.get("belge"):
        baglantilar.append(f'<a class="dugme{"" if p.get("site") else " ana"}" href="/belge/{e(p["belge"])}" download>{u["belge"]} {simge("indir", 16)}</a>')
    if p.get("not"):
        baglantilar.append(f'<span class="kucuk">{e(p["not"])}</span>')
    sira = [x for x in projeler if x["kisa_ad"] != p["kisa_ad"] and x.get("durum") != "yakinda"][:2]
    kapak = f'<figure class="proje-kapak"><img src="/gorsel/{e(p["kapak"])}" alt="{e(p["baslik"])}" width="1600" height="975"></figure>' if p.get("kapak") else ""
    rol = (f'<aside class="rol"><h2>{u["rolum"]}</h2><p>{satir_ici(p["rol"])}</p>'
           f'<p class="kucuk"><a href="{YOL["yapay-zeka"][dil]}">{u["yz_nasil"]}</a></p></aside>') if p.get("rol") else ""
    return f"""
<article class="kap proje">
  <a class="geri" href="{YOL['projeler'][dil]}">{u['geri_projeler']}</a>
  <header class="proje-bas">
    <p class="ust-yazi">{e(p.get('tur', u['proje']))} · {e(p.get('yil', ''))}</p>
    <h1>{e(p['baslik'])}</h1>
    <p class="giris">{e(p['ozet'])}</p>
    {f'<p class="sonuc buyuk">{e(p["sonuc"])}</p>' if p.get("sonuc") else ""}
    <div class="etiketler">{etiketler(p['etiketler'])}</div>
    <div class="dugmeler">{''.join(baglantilar)}</div>
  </header>
  {kapak}
  <div class="metin">{markdown(p['govde'])}</div>
  {rol}
</article>
<section class="kap bolum">
  <div class="bolum-bas"><h2>{u['diger_projeler']}</h2><a href="{YOL['projeler'][dil]}">{u['tumu']} {simge("ok", 16)}</a></div>
  <div class="proje-izgara">{''.join(proje_karti(x, dil) for x in sira)}</div>
</section>
"""


def duz_sayfa(dil, ad) -> tuple[dict, str]:
    b, govde = ust_bilgili(dil_dosyasi(ICERIK / "sayfalar", ad, dil))
    return b, f"""
<section class="kap sayfa-bas"><h1>{e(b['baslik'])}</h1><p class="giris">{e(b.get('ozet', ''))}</p></section>
<section class="kap"><div class="metin genis">{markdown(govde)}</div></section>
"""


def iletisim_sayfasi(dil) -> tuple[dict, str]:
    u = UI[dil]
    b, govde = ust_bilgili(dil_dosyasi(ICERIK / "sayfalar", "iletisim", dil))
    sosyal = "".join(f'<a class="dugme" href="{e(s["adres"])}" target="_blank" rel="noopener">{simge(s["simge"])} {e(s["ad"])}</a>'
                     for s in SITE["sosyal"])
    return b, f"""
<section class="kap sayfa-bas"><h1>{e(b['baslik'])}</h1><p class="giris">{e(b.get('ozet', ''))}</p></section>
<section class="kap"><div class="metin genis">{markdown(govde)}</div>
  <div class="dugmeler">
    <a class="dugme ana eposta-baglanti" href="#" data-k="{e(SITE['eposta'][0])}" data-a="{e(SITE['eposta'][1])}">{simge("eposta")} {u['eposta']}</a>
    {sosyal}
  </div>
</section>
"""


def yetenekler(dil) -> str:
    gruplar = CV[dil]["beceriler"]
    return "".join(f"""<div class="yetenek-grup">
  <h3>{e(g['grup'])}</h3>
  <div class="etiketler">{etiketler(g['ogeler'])}</div>
  {f'<p class="kucuk">{satir_ici(g["nerede"])}</p>' if g.get('nerede') else ''}
</div>""" for g in gruplar)


def hakkimda_sayfasi(dil) -> tuple[dict, str]:
    u = UI[dil]
    b, govde = ust_bilgili(dil_dosyasi(ICERIK / "sayfalar", "hakkimda", dil))
    cv = CV[dil]
    diller = "".join(f'<li><strong>{e(d["dil"])}</strong> — {e(d["seviye"])}</li>' for d in cv["diller"])
    ilgi = etiketler(cv["ilgi"])
    return b, f"""
<section class="kap sayfa-bas hakkimda-bas">
  <img class="buyuk-avatar" src="/gorsel/an.webp" alt="{e(SITE['ad'])}" width="200" height="200">
  <div>
    <h1>{e(b['baslik'])}</h1>
    <p class="giris">{e(b.get('ozet', ''))}</p>
    <p class="hakkimda-bilgi"><span>{simge("okul")} {e(cv['egitim'][0]['baslik'])} · {e(cv['egitim'][0]['yer'])}</span><span>{simge("konum")} {e(cv['konum'])}</span></p>
  </div>
</section>
<section class="kap"><div class="metin genis">{markdown(govde)}</div></section>
<section class="kap bolum">
  <div class="bolum-bas"><h2>{u['yetenekler']}</h2><a href="{YOL['cv'][dil]}">CV {simge("ok", 16)}</a></div>
  <div class="yetenek-izgara">{yetenekler(dil)}</div>
</section>
<section class="kap bolum ikili">
  <div><h2>{u['diller']}</h2><ul class="duz-liste">{diller}</ul></div>
  <div><h2>{u['ilgi']}</h2><div class="etiketler">{ilgi}</div></div>
</section>
"""


def cv_sayfasi(dil, projeler) -> str:
    u = UI[dil]
    cv = CV[dil]

    def kalemler(liste_):
        return "".join(f"""<div class="cv-kalem">
  <div class="cv-zaman">{e(k.get('zaman', ''))}{f'<br>{e(k["konum"])}' if k.get('konum') else ''}</div>
  <div><h3>{e(k['baslik'])}</h3><p class="cv-yer">{e(k.get('yer', ''))}</p>{markdown(k.get('aciklama', ''))}</div>
</div>""" for k in liste_)

    elle = "".join(f"<li><strong>{e(p['baslik'])}</strong> — {satir_ici(p['aciklama'])}</li>" for p in cv["projeler"])
    # Elle yazılan bir kalem proje sayfasına zaten bağlanıyorsa o proje ikinci kez listelenmez
    elle_metin = " ".join(p["aciklama"] for p in cv["projeler"])
    site_projeleri = "".join(
        f'<li><a href="{proje_adresi(p, dil)}"><strong>{e(p["baslik"])}</strong></a> — {e(p["ozet"])}</li>'
        for p in projeler if p.get("durum") != "yakinda" and f"({proje_adresi(p, dil)})" not in elle_metin)
    beceriler = "".join(f'<div class="cv-beceri"><h3>{e(g["grup"])}</h3><p>{e(", ".join(g["ogeler"]))}</p></div>' for g in cv["beceriler"])
    diller = "".join(f'<div class="cv-beceri"><h3>{e(d["dil"])}</h3><p>{e(d["seviye"])}</p></div>' for d in cv["diller"])
    linkedin = SITE["sosyal"][1]["adres"].replace("https://www.", "").replace("https://", "")
    return f"""
<section class="kap sayfa-bas cv-bas">
  <div class="cv-kimlik">
    <img class="cv-avatar" src="/gorsel/an.webp" alt="" width="104" height="104">
    <div>
      <h1>{e(SITE['ad'])}</h1>
      <p class="giris">{e(cv['unvan'])}</p>
      <p class="kucuk cv-iletisim">{e(SITE['eposta'][0])}@{e(SITE['eposta'][1])} · {e(cv['konum'])} · {e(linkedin)} · {e(SITE['adres'].replace('https://', ''))}</p>
    </div>
  </div>
  <button class="dugme yazdir" type="button">{simge("yazdir")} {u['pdf']}</button>
</section>
<section class="kap cv">
  <p class="cv-ozet">{e(cv['ozet'])}</p>
  <h2>{u['egitim']}</h2>{kalemler(cv['egitim'])}
  <h2>{u['deneyim']}</h2>{kalemler(cv['deneyim'])}
  <h2>{u['topluluklar']}</h2>{kalemler(cv['topluluklar'])}
  <h2>{u['cv_projeler']}</h2><ul class="cv-projeler">{elle}{site_projeleri}</ul>
  <h2>{u['beceriler']}</h2><div class="cv-beceriler">{beceriler}</div>
  <h2>{u['diller']}</h2><div class="cv-beceriler">{diller}</div>
  <h2>{u['ilgi']}</h2><p class="cv-ilgi">{e(' · '.join(cv['ilgi']))}</p>
</section>
"""


def yazilar_sayfasi(dil, yazilar) -> str:
    return f"""
<section class="kap sayfa-bas"><h1>{UI[dil]['yazilar']}</h1></section>
<section class="kap bolum"><div class="yazi-liste">{''.join(yazi_satiri(y, dil) for y in yazilar)}</div></section>
"""


def yazi_sayfasi(dil, y) -> str:
    return f"""
<article class="kap yazi">
  <a class="geri" href="{YOL['yazilar'][dil]}">← {UI[dil]['yazilar']}</a>
  <header>
    <p class="ust-yazi"><time datetime="{y['tarih'].isoformat()}">{tarih_yaz(y['tarih'], dil)}</time> · {y['sure']} {UI[dil]['okuma']}</p>
    <h1>{e(y['baslik'])}</h1>
    <p class="giris">{e(y['ozet'])}</p>
  </header>
  <div class="metin">{markdown(y['govde'])}</div>
</article>
"""


def bulunamadi(dil) -> str:
    u = UI[dil]
    return f"""
<section class="kap sayfa-bas bulunamadi">
  <p class="ust-yazi">404</p>
  <h1>{u['bulunamadi_bas']}</h1>
  <p class="giris">{u['bulunamadi_giris']}</p>
  <div class="dugmeler"><a class="dugme ana" href="{YOL['ana'][dil]}">{u['ana']}</a><a class="dugme" href="{YOL['projeler'][dil]}">{u['projeler']}</a></div>
</section>
"""


# ---------------------------------------------------------------- beslemeler

def rss(dil, yazilar) -> str:
    kok = SITE["adres"].rstrip("/")
    ogeler = "".join(f"""
  <item>
    <title>{e(y['baslik'])}</title>
    <link>{kok}{YOL['yazilar'][dil]}{e(y['kisa_ad'])}/</link>
    <guid>{kok}{YOL['yazilar'][dil]}{e(y['kisa_ad'])}/</guid>
    <pubDate>{dt.datetime.combine(y['tarih'], dt.time(9)).strftime('%a, %d %b %Y %H:%M:%S +0300')}</pubDate>
    <description>{e(y['ozet'])}</description>
  </item>""" for y in yazilar)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>{e(SITE['ad'])}</title>
  <link>{kok}{YOL['yazilar'][dil]}</link>
  <description>{e(S('aciklama', dil))}</description>
  <language>{dil}</language>{ogeler}
</channel></rss>
"""


def site_haritasi(ciftler: list[tuple[str, str]]) -> str:
    kok = SITE["adres"].rstrip("/")
    satirlar = []
    for tr, en in ciftler:
        for yol in (tr, en):
            satirlar.append(
                f'  <url><loc>{kok}{yol}</loc>'
                f'<xhtml:link rel="alternate" hreflang="tr" href="{kok}{tr}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{kok}{en}"/></url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(satirlar) + "\n</urlset>\n")


# ---------------------------------------------------------------- derleme

VARLIK_SURUMU = hashlib.sha1(b"".join(p.read_bytes() for p in sorted((KOK / "statik").glob("*.*")))).hexdigest()[:8]


def yaz(yol: str, metin: str) -> None:
    hedef = CIKTI / yol.lstrip("/")
    if yol.endswith("/"):
        hedef = hedef / "index.html"
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(metin, encoding="utf-8")


def derle() -> None:
    if CIKTI.exists():
        shutil.rmtree(CIKTI)
    shutil.copytree(KOK / "statik", CIKTI)
    ciftler: list[tuple[str, str]] = []
    sayac = 0

    for dil in DILLER:
        diger = "en" if dil == "tr" else "tr"
        projeler = projeleri_oku(dil)
        yazilar = yazilari_oku(dil)

        def sayfa_yaz(anahtar, baslik, govde, aciklama="", gorsel="", tur="website", sinif="", alt=""):
            nonlocal sayac
            yol, karsilik = YOL[anahtar][dil] + alt, YOL[anahtar][diger] + alt
            yaz(yol, sayfa(dil, yol, karsilik, baslik, govde, aciklama, gorsel, tur, sinif))
            if dil == "tr":
                ciftler.append((yol, karsilik))
            sayac += 1

        u = UI[dil]
        sayfa_yaz("ana", f"{SITE['ad']} · {S('kisa', dil)}", ana_sayfa(dil, projeler, yazilar))
        sayfa_yaz("projeler", u["projeler"], projeler_sayfasi(dil, projeler))
        for p in projeler:
            if p.get("durum") != "yakinda":
                sayfa_yaz("projeler", p["baslik"], proje_sayfasi(dil, p, projeler), p["ozet"], p.get("kapak", ""),
                          "article", alt=f"{p['kisa_ad']}/")
        b, govde = hakkimda_sayfasi(dil)
        sayfa_yaz("hakkimda", b["baslik"], govde, b.get("ozet", ""))
        sayfa_yaz("cv", "CV", cv_sayfasi(dil, projeler), CV[dil]["unvan"], sinif="cv-sayfasi")
        b, govde = iletisim_sayfasi(dil)
        sayfa_yaz("iletisim", b["baslik"], govde, b.get("ozet", ""))
        for ad in ("kullandiklarim", "yapay-zeka"):
            b, govde = duz_sayfa(dil, ad)
            sayfa_yaz(ad, b["baslik"], govde, b.get("ozet", ""))
        if yazilar:
            sayfa_yaz("yazilar", u["yazilar"], yazilar_sayfasi(dil, yazilar))
            for y in yazilar:
                sayfa_yaz("yazilar", y["baslik"], yazi_sayfasi(dil, y), y["ozet"], tur="article", alt=f"{y['kisa_ad']}/")
            yaz(("/en" if dil == "en" else "") + "/rss.xml", rss(dil, yazilar))
        yaz("/404.html" if dil == "tr" else "/en/404.html",
            sayfa(dil, "/404.html", "", "404", bulunamadi(dil)))

    yaz("/sitemap.xml", site_haritasi(ciftler))
    robots = "Allow: /" if SITE.get("indeksle", True) else "Disallow: /"
    yaz("/robots.txt", f"User-agent: *\n{robots}\nSitemap: {SITE['adres'].rstrip('/')}/sitemap.xml\n")
    print(f"_site/ derlendi: {sayac} sayfa ({', '.join(DILLER)})")


def main(arg) -> int:
    derle()
    if "--serve" in arg:
        print("http://localhost:8000")
        subprocess.run([sys.executable, "-m", "http.server", "-d", str(CIKTI), "8000"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
