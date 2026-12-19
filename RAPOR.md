# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 19-12-2026 15:10 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 8 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **710** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 320 |
| tr.m3u otomatik bölüm kaydı | 1030 |
| Test edilen adres | 3121 (derin/FFprobe: 500) |
| Sonuç | ✅ 2281 sağlam · ⚠️ 61 kararsız · 🚫 267 engelli · ❌ 512 ölü |
| Karantinada (bu tur atlandı) | 4947 |
| Kaynak listesi | 708/735 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8012 (637) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 142 aday |
| Türk listesi sayılan kaynak | 408 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 55622, paid: 4482, banned: 77587, foreign: 36218 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **25**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **7** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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

- **TR-DİĞER:** 206
- **TR-YEREL:** 137
- **TR-HABER:** 83
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 68
- **TR-SPOR:** 40
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 470 ms |
| Show TV | 100 | 7 | 1080p | 163 ms |
| Show Türk | 100 | 6 | 1080p | 235 ms |
| NOW TV | 100 | 6 | 1080p | 345 ms |
| TV8 | 100 | 6 | 1080p | 327 ms |
| Kanal 7 | 100 | 6 | 1080p | 80 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 224 ms |
| Teve2 | 100 | 7 | 1080p | 164 ms |
| 360 | 100 | 6 | 1080p | 340 ms |
| Beyaz TV | 100 | 6 | 1080p | 157 ms |
| TV4 | 100 | 6 | 1080p | 213 ms |
| GZT TV | 100 | 3 | 1080p | 427 ms |
| Akit TV | 100 | 3 | 1080p | 150 ms |
| Bi Kanal | 100 | 4 | 1080p | 498 ms |
| TYT Türk | 100 | 3 | 1080p | 214 ms |
| TGRT EU | 100 | 7 | 1080p | 368 ms |
| Kanal 1 | 100 | 2 | 1080p | 177 ms |
| Ton TV | 100 | 6 | 1080p | 393 ms |
| ATV ALANYA | 100 | 4 | 1080p | 479 ms |
| TRT ARABIA | 100 | 1 | 1080p | 309 ms |

## En verimli kaynaklar

- 256 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 111 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 63 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 46 sağlam · `official:https://www.bloomberght.com/tv`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`

## Ölü/engelli nedenleri

- http 403: 257
- connect: 220
- timeout: 126
- http 404: 93
- segment not media: 25
- vod: 23
- segment http 401: 7
- variant http 404: 5
- segment http 404: 3
- ffprobe: 3
- not media: 3
- http 503: 2

_iptv-org ile zenginleştirilen kanal: 186_
