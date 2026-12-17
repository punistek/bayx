# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 17-12-2026 16:08 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 53 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **726** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 314 |
| tr.m3u otomatik bölüm kaydı | 1040 |
| Test edilen adres | 3023 (derin/FFprobe: 500) |
| Sonuç | ✅ 2070 sağlam · ⚠️ 124 kararsız · 🚫 464 engelli · ❌ 365 ölü |
| Karantinada (bu tur atlandı) | 3134 |
| Kaynak listesi | 501/527 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6101 (818) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 159 · 151 aday |
| Türk listesi sayılan kaynak | 408 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9083, paid: 3791, banned: 66727, foreign: 8906 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **21**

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
| TRT Spor | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Spor Yıldız | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Türk | sabit | ✅ 1/1 adres sağlam |
| TRT World | sabit | ✅ 1/1 adres sağlam |
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 206
- **TR-YEREL:** 150
- **TR-HABER:** 82
- **TR-MÜZİK:** 78
- **TR-ULUSAL:** 67
- **TR-SPOR:** 40
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 6
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 113 ms |
| Show Türk | 100 | 5 | 1080p | 69 ms |
| NOW TV | 100 | 6 | 1080p | 92 ms |
| TV8 | 100 | 6 | 1080p | 101 ms |
| TV8,5 | 100 | 4 | 1080p | 636 ms |
| Kanal 7 | 100 | 6 | 1080p | 82 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 284 ms |
| 360 | 100 | 6 | 1080p | 200 ms |
| TV4 | 100 | 6 | 1080p | 30 ms |
| GZT TV | 100 | 3 | 1080p | 308 ms |
| Akit TV | 100 | 3 | 1080p | 313 ms |
| Bi Kanal | 100 | 4 | 1080p | 609 ms |
| TYT Türk | 100 | 3 | 1080p | 123 ms |
| Show Max | 100 | 4 | 1080p | 573 ms |
| TGRT EU | 100 | 6 | 1080p | 158 ms |
| Kanal 1 | 100 | 2 | 1080p | 266 ms |
| Ton TV | 100 | 6 | 1080p | 310 ms |
| TRT ARABIA | 100 | 1 | 1080p | 351 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 319 ms |
| TRT Spor | 100 | 5 | 1080p | 545 ms |

## En verimli kaynaklar

- 218 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 107 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 81 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 78 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 69 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 56 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 42 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 443
- timeout: 209
- http 404: 33
- http 502: 25
- ffprobe: 23
- variant: 20
- variant http 403: 15
- connect: 14
- segment http 404: 12
- not media: 11
- vod: 5
- segment http 401: 4

_iptv-org ile zenginleştirilen kanal: 186_
