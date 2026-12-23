# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 24-12-2026 02:11 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 41 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **689** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 303 |
| tr.m3u otomatik bölüm kaydı | 992 |
| Test edilen adres | 3070 (derin/FFprobe: 500) |
| Sonuç | ✅ 2321 sağlam · ⚠️ 50 kararsız · 🚫 389 engelli · ❌ 310 ölü |
| Karantinada (bu tur atlandı) | 3205 |
| Kaynak listesi | 497/529 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6219 (933) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 155 aday |
| Türk listesi sayılan kaynak | 398 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 9131, paid: 3715, banned: 66329, foreign: 8685 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **8** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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

- **TR-DİĞER:** 194
- **TR-YEREL:** 129
- **TR-HABER:** 80
- **TR-MÜZİK:** 73
- **TR-ULUSAL:** 65
- **TR-SPOR:** 41
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 116 ms |
| Show Türk | 100 | 6 | 1080p | 70 ms |
| NOW TV | 100 | 6 | 1080p | 324 ms |
| TV8 | 100 | 6 | 1080p | 89 ms |
| Kanal 7 | 100 | 6 | 1080p | 78 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 184 ms |
| 360 | 100 | 6 | 1080p | 263 ms |
| TV4 | 100 | 6 | 1080p | 41 ms |
| GZT TV | 100 | 3 | 1080p | 511 ms |
| Akit TV | 100 | 4 | 1080p | 175 ms |
| Bi Kanal | 100 | 4 | 1080p | 190 ms |
| TYT Türk | 100 | 3 | 1080p | 87 ms |
| Kanal 1 | 100 | 2 | 1080p | 309 ms |
| Ton TV | 100 | 6 | 1080p | 323 ms |
| ATV ALANYA | 100 | 4 | 1080p | 366 ms |
| TRT ARABIA | 100 | 1 | 1080p | 716 ms |
| TRT Arabi | 100 | 6 | 1080p | 468 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 161 ms |
| TRT Spor | 100 | 4 | 1080p | 576 ms |
| Trace Sport Stars | 100 | 2 | 1080p | 408 ms |

## En verimli kaynaklar

- 248 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 74 sağlam · `official:https://www.bloomberght.com/tv`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 63 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 34 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`

## Ölü/engelli nedenleri

- http 403: 354
- connect: 101
- timeout: 56
- http 404: 52
- segment http 404: 39
- segment http 403: 15
- variant: 15
- variant http 403: 13
- http 521: 6
- not media: 6
- ffprobe: 6
- http 429: 5

_iptv-org ile zenginleştirilen kanal: 186_
