# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 31-12-2026 09:23 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 29 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **701** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 321 |
| tr.m3u otomatik bölüm kaydı | 1033 |
| Test edilen adres | 2938 (derin/FFprobe: 500) |
| Sonuç | ✅ 2440 sağlam · ⚠️ 59 kararsız · 🚫 172 engelli · ❌ 267 ölü |
| Karantinada (bu tur atlandı) | 3820 |
| Kaynak listesi | 506/556 indirildi |
| Site çözücüleri (7 spor kaynağı) | 63 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6702 (915) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 162 · 153 aday |
| Türk listesi sayılan kaynak | 339 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 10973, paid: 4646, banned: 78570, foreign: 46676 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **44** · Çalışmayan: **11**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **44**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- TRT Çocuk — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- DMAX — 1 kayıt · variant http 403
- K Y TV — 1 kayıt · variant http 403
- KABE TV — 1 kayıt · variant http 403
- S F R TV — 1 kayıt · variant http 403
- TAR M T RK — 1 kayıt · variant http 403

</details>

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **9** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Bloomberg HT | tarayıcı | ✅ 2/2 adres sağlam |
| CNN Türk | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Haber Global | — | ⚠️ sayfa açılmadı |
| Habertürk | sayfa | ✅ 1/1 adres sağlam |
| Halk TV | — | ⚠️ sayfa açılmadı |
| Kanal 7 | — | ⚠️ sayfa açılmadı |
| Kanal D | sayfa | ✅ 1/1 adres sağlam |
| NTV | sayfa | ✅ 2/2 adres sağlam |
| Show TV | sayfa | ✅ 1/1 adres sağlam |
| Star TV | sayfa | ✅ 2/2 adres sağlam |
| TGRT Haber | sayfa | ✅ 1/1 adres sağlam |
| TRT 1 | sabit | ✅ 1/2 adres sağlam |
| TRT 2 | sabit | ✅ 1/1 adres sağlam |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ✅ 1/1 adres sağlam |
| TRT Haber | sabit | ✅ 1/1 adres sağlam |
| TRT Kurdî | sabit | ✅ 1/1 adres sağlam |
| TRT Müzik | sabit | ✅ 1/1 adres sağlam |
| TRT Spor | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Spor Yıldız | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Türk | sabit | ✅ 1/1 adres sağlam |
| TRT World | sabit | ✅ 1/1 adres sağlam |
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 203
- **TR-YEREL:** 136
- **TR-MÜZİK:** 79
- **TR-HABER:** 77
- **TR-ULUSAL:** 63
- **TR-BELGESEL:** 40
- **TR-SPOR:** 39
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 350 ms |
| Kanal D | 100 | 6 | 1080p | 298 ms |
| Show TV | 100 | 6 | 1080p | 153 ms |
| Show Türk | 100 | 5 | 1080p | 450 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 221 ms |
| 360 | 100 | 6 | 1080p | 349 ms |
| TV5 | 100 | 1 | 1080p | 867 ms |
| GZT TV | 100 | 2 | 1080p | 417 ms |
| Akit TV | 100 | 1 | 1080p | 162 ms |
| Bi Kanal | 100 | 4 | 1080p | 643 ms |
| TGRT EU | 100 | 6 | 1080p | 199 ms |
| ATV Avrupa | 100 | 3 | 1080p | 318 ms |
| Ton TV | 100 | 6 | 1080p | 404 ms |
| ATV ALANYA | 100 | 4 | 1080p | 477 ms |
| TRT ARABIA | 100 | 1 | 1080p | 330 ms |
| TV8 Int | 100 | 1 | 1080p | 313 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 351 ms |
| HT Spor | 100 | 6 | 1080p | 169 ms |
| TJK TV | 100 | 1 | 1080p | 451 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 438 ms |

## En verimli kaynaklar

- 181 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 120 sağlam · `official:https://www.bloomberght.com/tv`
- 117 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 98 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 86 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 75 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 59 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 54 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 96
- suspect panel server header: 72
- variant http 403: 60
- connect: 53
- http 404: 50
- timeout: 45
- ffprobe: 16
- http 429: 16
- segment http 403: 13
- http 410: 4
- http 502: 4
- variant: 3

_iptv-org ile zenginleştirilen kanal: 186_
