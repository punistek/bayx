# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 03-12-2026 10:16 (TSİ) · **Test bölgesi:** github · **Süre:** 11 dk 1 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **1141** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 400 |
| tr.m3u otomatik bölüm kaydı | 1453 |
| Test edilen adres | 5059 (derin/FFprobe: 500) |
| Sonuç | ✅ 3408 sağlam · ⚠️ 42 kararsız · 🚫 267 engelli · ❌ 1342 ölü |
| Karantinada (bu tur atlandı) | 1464 |
| Kaynak listesi | 688/717 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6457 (1337) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 10 · 153 · 150 aday |
| Türk listesi sayılan kaynak | 302 |
| Yabancı olduğu için indirilmeyen dosya | 3686 |
| Elenen | credential: 57541, paid: 11438, banned: 21997, foreign: 82017 |

## Zırhlı kanallar

- Kimlik: **65** kanal (66 kayıt)
- Sağlam: **54** · Çalışmayan: **11**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **11**
- ⚠️ Zırhlı listede kullanıcı adı/şifre içeren **1** adres var. Depo herkese açıksa bu hesap bilgileri herkes tarafından görülebilir.

<details><summary>Çalışmayan zırhlı kanallar</summary>

- GET PHP USERNAME IOS&PASSWORD SINETECH&TYPE M3U_PLUS — 1 kayıt · timeout
- VAVOO M3U — 1 kayıt · segment http 502
- ZEUS M3U — 1 kayıt · segment http 503
- ULUSAL M3U — 1 kayıt · segment http 404
- ULUSAL2 M3U — 1 kayıt · not media (text/plain; charset=utf-8)
- ULUSAL3 M3U — 1 kayıt · segment not media
- TARAFTARIUM24_KANALLAR M3U8 — 1 kayıt · segment http 403
- MAHSUN M3U — 1 kayıt · segment http 403
- LISTE2 M3U — 1 kayıt · segment not media
- ATOM_MAC M3U — 1 kayıt · segment not media
- ATV AVRUPA — 1 kayıt · variant http 404

</details>

## Gruplara göre sağlam kanallar

- **TR-YEREL:** 313
- **TR-DİĞER:** 296
- **TR-ULUSAL:** 128
- **TR-HABER:** 122
- **TR-MÜZİK:** 99
- **TR-ÇOCUK:** 61
- **TR-SPOR:** 56
- **TR-BELGESEL:** 38
- **TR-DİNİ:** 24
- **TR-SİNEMA:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TV 24 | 100 | 6 | 1080p | 167 ms |
| 360 | 100 | 6 | 1080p | 182 ms |
| A2 | 100 | 6 | 1080p | 153 ms |
| A Haber | 100 | 6 | 1080p | 177 ms |
| Akit TV | 100 | 6 | 1080p | 199 ms |
| A Para | 100 | 6 | 1080p | 355 ms |
| A Spor | 100 | 6 | 1080p | 476 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 106 ms |
| Beyaz TV | 100 | 6 | 1080p | 125 ms |
| DMAX | 100 | 6 | 1080p | 188 ms |
| Ekol TV | 100 | 6 | 1080p | 109 ms |
| GZT TV | 100 | 2 | 1080p | 185 ms |
| HABERT RK | 100 | 1 | 1080p | 162 ms |
| Halk TV | 100 | 7 | 1080p | 780 ms |
| KANAL 1 | 100 | 1 | 1080p | 193 ms |
| Kanal 7 | 100 | 6 | 1080p | 145 ms |
| Kanal D | 100 | 6 | 1080p | 133 ms |
| KRT | 100 | 2 | 1080p | 157 ms |
| Lider Haber | 100 | 5 | 1080p | 146 ms |
| MINIKA OCUK | 100 | 1 | 1080p | 197 ms |

## En verimli kaynaklar

- 246 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 186 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_114.m3u8`
- 129 sağlam · `https://raw.githubusercontent.com/omerdenizhan/IPTV-M3U/main/m3u/turkiye-iptv-org.m3u`
- 114 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_139.m3u8`
- 114 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_142.m3u8`
- 110 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/HEAD/iptvmate.net_206.m3u8`
- 91 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/HEAD/iptvmate.net_81.m3u8`
- 85 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_138.m3u8`
- 81 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_106.m3u8`
- 79 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/HEAD/iptvmate.net_79.m3u8`
- 75 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 74 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_144.m3u8`
- 69 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/master/iptvmate.net_107.m3u8`
- 66 sağlam · `https://raw.githubusercontent.com/iptvmate/iptvchannels/HEAD/iptvmate.net_515.m3u8`

## Ölü/engelli nedenleri

- http 404: 772
- connect: 392
- http 403: 228
- timeout: 75
- not media: 40
- variant http 403: 17
- http 421: 12
- segment http 404: 11
- segment http 401: 11
- http 500: 11
- vod: 6
- http 401: 6

_iptv-org ile zenginleştirilen kanal: 98_
