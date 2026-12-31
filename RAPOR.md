# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 01-01-2027 02:44 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 39 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **721** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 336 |
| tr.m3u otomatik bölüm kaydı | 1067 |
| Test edilen adres | 3853 (derin/FFprobe: 500) |
| Sonuç | ✅ 2475 sağlam · ⚠️ 67 kararsız · 🚫 244 engelli · ❌ 1067 ölü |
| Karantinada (bu tur atlandı) | 5439 |
| Kaynak listesi | 641/689 indirildi |
| Site çözücüleri (7 spor kaynağı) | 63 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9236 (791) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 162 · 152 aday |
| Türk listesi sayılan kaynak | 385 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 43533, paid: 5818, banned: 90646, foreign: 65337 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **45** · Çalışmayan: **10**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **45**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- DMAX — 1 kayıt · variant http 403
- K Y TV — 1 kayıt · variant http 403
- KABE TV — 1 kayıt · variant http 403
- S F R TV — 1 kayıt · variant http 403
- TAR M T RK — 1 kayıt · variant http 403

</details>

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **6** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT 1 | sabit | ✅ 2/2 adres sağlam |
| TRT 2 | sabit | ✅ 1/1 adres sağlam |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ✅ 1/1 adres sağlam |
| TRT Haber | sabit | ✅ 1/1 adres sağlam |
| TRT Kurdî | sabit | ✅ 1/1 adres sağlam |
| TRT Müzik | sabit | ✅ 1/1 adres sağlam |
| TRT Spor | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Spor Yıldız | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Türk | sabit | ✅ 1/1 adres sağlam |
| TRT World | sabit | ✅ 1/1 adres sağlam |
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 213
- **TR-YEREL:** 133
- **TR-MÜZİK:** 81
- **TR-HABER:** 80
- **TR-ULUSAL:** 68
- **TR-SPOR:** 41
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 6 | 1080p | 119 ms |
| Show Türk | 100 | 4 | 1080p | 113 ms |
| Kanal 7 | 100 | 3 | 1080p | 679 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 182 ms |
| Teve2 | 100 | 6 | 1080p | 163 ms |
| 360 | 100 | 6 | 1080p | 156 ms |
| TV5 | 100 | 1 | 1080p | 731 ms |
| GZT TV | 100 | 2 | 1080p | 402 ms |
| Akit TV | 100 | 2 | 1080p | 131 ms |
| TYT Türk | 100 | 2 | 1080p | 565 ms |
| TGRT EU | 100 | 6 | 1080p | 216 ms |
| ATV Avrupa | 100 | 3 | 1080p | 608 ms |
| Ton TV | 100 | 6 | 1080p | 345 ms |
| TRT ARABIA | 100 | 1 | 1080p | 395 ms |
| TV8 Int | 100 | 1 | 1080p | 607 ms |
| TRT Kurdî | 100 | 6 | 1080p | 177 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 168 ms |
| VT KISUM TRT | 100 | 1 | 1080p | 504 ms |
| HT Spor | 100 | 6 | 1080p | 118 ms |
| TJK TV | 100 | 1 | 1080p | 641 ms |

## En verimli kaynaklar

- 258 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 124 sağlam · `official:https://www.bloomberght.com/tv`
- 110 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 94 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 86 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 57 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`

## Ölü/engelli nedenleri

- radio: 558
- http 403: 170
- connect: 141
- http 404: 111
- timeout: 109
- variant http 403: 57
- not media: 34
- http 429: 24
- variant http 501: 19
- http 421: 17
- variant http 404: 8
- segment http 401: 8

_iptv-org ile zenginleştirilen kanal: 186_
