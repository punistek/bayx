# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 23-12-2026 16:54 (TSİ) · **Test bölgesi:** github · **Süre:** 15 dk 28 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **741** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 324 |
| tr.m3u otomatik bölüm kaydı | 1065 |
| Test edilen adres | 3745 (derin/FFprobe: 500) |
| Sonuç | ✅ 2304 sağlam · ⚠️ 163 kararsız · 🚫 388 engelli · ❌ 890 ölü |
| Karantinada (bu tur atlandı) | 5799 |
| Kaynak listesi | 880/909 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9488 (581) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 151 aday |
| Türk listesi sayılan kaynak | 449 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 70650, paid: 6220, banned: 87344, foreign: 66096 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **7** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 220
- **TR-YEREL:** 134
- **TR-MÜZİK:** 85
- **TR-HABER:** 83
- **TR-ULUSAL:** 67
- **TR-SPOR:** 42
- **TR-BELGESEL:** 40
- **TR-ÇOCUK:** 35
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 112 ms |
| NOW TV | 100 | 6 | 1080p | 286 ms |
| TV8 | 100 | 6 | 1080p | 259 ms |
| Kanal 7 | 100 | 6 | 1080p | 120 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 200 ms |
| 360 | 100 | 6 | 1080p | 349 ms |
| TV4 | 100 | 6 | 1080p | 52 ms |
| GZT TV | 100 | 3 | 1080p | 537 ms |
| Akit TV | 100 | 4 | 1080p | 160 ms |
| Bi Kanal | 100 | 4 | 1080p | 654 ms |
| TYT Türk | 100 | 3 | 1080p | 355 ms |
| Show Max | 100 | 6 | 1080p | 97 ms |
| Kanal 1 | 100 | 2 | 1080p | 151 ms |
| Ton TV | 100 | 6 | 1080p | 363 ms |
| ATV ALANYA | 100 | 4 | 1080p | 459 ms |
| TRT ARABIA | 100 | 1 | 1080p | 597 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 149 ms |
| TRT Spor | 100 | 4 | 1080p | 569 ms |
| HT Spor | 100 | 6 | 1080p | 394 ms |
| Trace Sport Stars | 100 | 3 | 1080p | 244 ms |

## En verimli kaynaklar

- 265 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 97 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 82 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 72 sağlam · `official:https://www.bloomberght.com/tv`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`

## Ölü/engelli nedenleri

- http 403: 379
- connect: 368
- http 404: 254
- timeout: 125
- http 520: 48
- radio: 21
- not media: 14
- vod: 7
- http 421: 7
- http 429: 6
- http 400: 6
- segment http 404: 5

_iptv-org ile zenginleştirilen kanal: 186_
