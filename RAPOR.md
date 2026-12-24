# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 24-12-2026 16:56 (TSİ) · **Test bölgesi:** github · **Süre:** 11 dk 21 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **711** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 317 |
| tr.m3u otomatik bölüm kaydı | 1028 |
| Test edilen adres | 2700 (derin/FFprobe: 500) |
| Sonuç | ✅ 2380 sağlam · ⚠️ 72 kararsız · 🚫 177 engelli · ❌ 71 ölü |
| Karantinada (bu tur atlandı) | 3536 |
| Kaynak listesi | 495/527 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6180 (944) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 152 aday |
| Türk listesi sayılan kaynak | 397 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 9325, paid: 3705, banned: 66325, foreign: 8856 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **21**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **5** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 205
- **TR-YEREL:** 132
- **TR-HABER:** 80
- **TR-MÜZİK:** 79
- **TR-ULUSAL:** 66
- **TR-SPOR:** 43
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 13 ms |
| Show TV | 100 | 7 | 1080p | 99 ms |
| Show Türk | 100 | 6 | 1080p | 65 ms |
| NOW TV | 100 | 6 | 1080p | 280 ms |
| TV8 | 100 | 6 | 1080p | 69 ms |
| Kanal 7 | 100 | 6 | 1080p | 89 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 162 ms |
| Teve2 | 100 | 7 | 1080p | 115 ms |
| 360 | 100 | 6 | 1080p | 145 ms |
| Beyaz TV | 100 | 6 | 1080p | 96 ms |
| TV4 | 100 | 6 | 1080p | 6 ms |
| GZT TV | 100 | 3 | 1080p | 328 ms |
| Akit TV | 100 | 4 | 1080p | 246 ms |
| Bi Kanal | 100 | 4 | 1080p | 478 ms |
| TYT Türk | 100 | 3 | 1080p | 69 ms |
| TGRT EU | 100 | 7 | 1080p | 122 ms |
| Kanal 1 | 100 | 2 | 1080p | 204 ms |
| tabii TV | 100 | 6 | 1080p | 361 ms |
| ATV ALANYA | 100 | 4 | 1080p | 369 ms |
| NDR | 100 | 1 | 1080p | 739 ms |

## En verimli kaynaklar

- 256 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 78 sağlam · `official:https://www.bloomberght.com/tv`
- 77 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 61 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 60 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 171
- http 404: 21
- timeout: 21
- connect: 7
- segment http 404: 6
- variant: 4
- http 429: 3
- segment http 401: 3
- http 502: 3
- http 401: 2
- variant http 404: 1
- ffprobe: 1

_iptv-org ile zenginleştirilen kanal: 186_
