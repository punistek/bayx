# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 11-12-2026 12:30 (TSİ) · **Test bölgesi:** github · **Süre:** 18 dk 40 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **716** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 314 |
| tr.m3u otomatik bölüm kaydı | 1030 |
| Test edilen adres | 5504 (derin/FFprobe: 500) |
| Sonuç | ✅ 1954 sağlam · ⚠️ 161 kararsız · 🚫 677 engelli · ❌ 2712 ölü |
| Karantinada (bu tur atlandı) | 4539 |
| Kaynak listesi | 1001/1028 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9987 (318) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 153 · 142 aday |
| Türk listesi sayılan kaynak | 445 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 71412, paid: 6554, banned: 90926, foreign: 96196 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **9** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ❌ adres bulundu ama yayın açılmadı (http 401) |
| Bloomberg HT | tarayıcı | ✅ 2/2 adres sağlam |
| CNN Türk | sayfa | ❌ adres bulundu ama yayın açılmadı (http 403) |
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
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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

- **TR-DİĞER:** 219
- **TR-YEREL:** 134
- **TR-HABER:** 85
- **TR-MÜZİK:** 79
- **TR-ULUSAL:** 64
- **TR-SPOR:** 38
- **TR-BELGESEL:** 35
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 20
- **TR-DİZİ:** 6
- **TR-SİNEMA:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 82 ms |
| NOW TV | 100 | 6 | 1080p | 460 ms |
| TV8 | 100 | 6 | 1080p | 76 ms |
| TV8,5 | 100 | 5 | 1080p | 406 ms |
| Kanal 7 | 100 | 5 | 1080p | 113 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 180 ms |
| 360 | 100 | 6 | 1080p | 224 ms |
| TV4 | 100 | 5 | 1080p | 276 ms |
| GZT TV | 100 | 3 | 1080p | 407 ms |
| Akit TV | 100 | 3 | 1080p | 135 ms |
| Bi Kanal | 100 | 5 | 1080p | 602 ms |
| TYT Türk | 100 | 4 | 1080p | 109 ms |
| Kanal 1 | 100 | 2 | 1080p | 138 ms |
| Ton TV | 100 | 5 | 1080p | 341 ms |
| TRT ARABIA | 100 | 1 | 1080p | 673 ms |
| TRT Arabi | 100 | 6 | 1080p | 199 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 115 ms |
| HT Spor | 100 | 6 | 1080p | 216 ms |
| Real Madrid TV | 100 | 6 | 1080p | 584 ms |
| Trace Sport Stars | 100 | 3 | 1080p | 393 ms |

## En verimli kaynaklar

- 254 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 110 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 54 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 48 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 39 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 32 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 30 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 30 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%202.m3u`

## Ölü/engelli nedenleri

- connect: 969
- http 404: 543
- http 403: 469
- timeout: 448
- radio: 290
- http 401: 167
- http 503: 97
- vod: 83
- not media: 74
- http 400: 35
- http 421: 33
- http 500: 26

_iptv-org ile zenginleştirilen kanal: 186_
