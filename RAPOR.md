# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 30-12-2026 09:24 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 46 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **724** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 349 |
| tr.m3u otomatik bölüm kaydı | 1082 |
| Test edilen adres | 3147 (derin/FFprobe: 500) |
| Sonuç | ✅ 2647 sağlam · ⚠️ 51 kararsız · 🚫 337 engelli · ❌ 112 ölü |
| Karantinada (bu tur atlandı) | 4596 |
| Kaynak listesi | 511/556 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7687 (767) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 158 aday |
| Türk listesi sayılan kaynak | 378 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 12303, paid: 5325, banned: 80139, foreign: 53366 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **46** · Çalışmayan: **9**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **46**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- K Y TV — 1 kayıt · variant http 403
- KABE TV — 1 kayıt · variant http 403
- S F R TV — 1 kayıt · variant http 403
- TAR M T RK — 1 kayıt · variant http 403

</details>

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **6** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 201
- **TR-YEREL:** 136
- **TR-MÜZİK:** 85
- **TR-HABER:** 79
- **TR-ULUSAL:** 69
- **TR-SPOR:** 45
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 8

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 63 ms |
| A2 | 100 | 6 | 1080p | 321 ms |
| Kanal D | 100 | 6 | 1080p | 349 ms |
| Show TV | 100 | 6 | 1080p | 154 ms |
| Show Türk | 100 | 5 | 1080p | 146 ms |
| NOW TV | 100 | 6 | 1080p | 321 ms |
| TV8 | 100 | 6 | 1080p | 322 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 224 ms |
| 360 | 100 | 6 | 1080p | 293 ms |
| TV5 | 100 | 1 | 1080p | 795 ms |
| GZT TV | 100 | 2 | 1080p | 391 ms |
| Akit TV | 100 | 2 | 1080p | 235 ms |
| Bi Kanal | 100 | 4 | 1080p | 159 ms |
| TYT Türk | 100 | 2 | 1080p | 883 ms |
| TGRT EU | 100 | 6 | 1080p | 185 ms |
| Ton TV | 100 | 6 | 1080p | 395 ms |
| ATV ALANYA | 100 | 4 | 1080p | 428 ms |
| TRT ARABIA | 100 | 1 | 1080p | 532 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 273 ms |
| TRT Spor | 100 | 6 | 1080p | 432 ms |

## En verimli kaynaklar

- 255 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 125 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 112 sağlam · `official:https://www.bloomberght.com/tv`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 62 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`

## Ölü/engelli nedenleri

- http 403: 252
- variant http 403: 74
- timeout: 30
- http 404: 19
- not media: 14
- connect: 12
- ffprobe: 9
- http 502: 9
- http 401: 9
- segment not media: 7
- http 429: 7
- variant: 2

_iptv-org ile zenginleştirilen kanal: 186_
