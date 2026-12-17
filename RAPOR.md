# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 17-12-2026 03:15 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 52 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **757** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 327 |
| tr.m3u otomatik bölüm kaydı | 1084 |
| Test edilen adres | 4384 (derin/FFprobe: 500) |
| Sonuç | ✅ 2212 sağlam · ⚠️ 177 kararsız · 🚫 730 engelli · ❌ 1265 ölü |
| Karantinada (bu tur atlandı) | 5718 |
| Kaynak listesi | 1010/1037 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10046 (386) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 159 · 140 aday |
| Türk listesi sayılan kaynak | 459 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 73294, paid: 5558, banned: 87846, foreign: 77447 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **8** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 231
- **TR-YEREL:** 148
- **TR-HABER:** 86
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 68
- **TR-SPOR:** 43
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 20
- **TR-DİZİ:** 7
- **TR-SİNEMA:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 868 ms |
| Show Türk | 100 | 6 | 1080p | 388 ms |
| NOW TV | 100 | 6 | 1080p | 474 ms |
| TV8 | 100 | 6 | 1080p | 131 ms |
| TV8,5 | 100 | 6 | 1080p | 738 ms |
| Kanal 7 | 100 | 6 | 1080p | 99 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 214 ms |
| 360 | 100 | 6 | 1080p | 156 ms |
| TV4 | 100 | 6 | 1080p | 40 ms |
| GZT TV | 100 | 3 | 1080p | 380 ms |
| Akit TV | 100 | 4 | 1080p | 199 ms |
| Bi Kanal | 100 | 4 | 1080p | 622 ms |
| TYT Türk | 100 | 3 | 1080p | 101 ms |
| Show Max | 100 | 6 | 1080p | 461 ms |
| TGRT EU | 100 | 6 | 1080p | 196 ms |
| Kanal 1 | 100 | 2 | 1080p | 222 ms |
| Ton TV | 100 | 6 | 1080p | 334 ms |
| ATV ALANYA | 100 | 3 | 1080p | 397 ms |
| NDR | 100 | 1 | 1080p | 896 ms |
| TRT ARABIA | 100 | 1 | 1080p | 796 ms |

## En verimli kaynaklar

- 259 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 118 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 78 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 70 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 35 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 32 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`

## Ölü/engelli nedenleri

- http 403: 631
- connect: 523
- timeout: 274
- http 404: 123
- radio: 119
- http 503: 85
- http 401: 71
- vod: 36
- http 502: 23
- not media: 19
- segment http 403: 14
- http 400: 13

_iptv-org ile zenginleştirilen kanal: 186_
