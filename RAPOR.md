# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 22-12-2026 17:07 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 51 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **696** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 309 |
| tr.m3u otomatik bölüm kaydı | 1005 |
| Test edilen adres | 2874 (derin/FFprobe: 500) |
| Sonuç | ✅ 2242 sağlam · ⚠️ 112 kararsız · 🚫 230 engelli · ❌ 290 ölü |
| Karantinada (bu tur atlandı) | 3321 |
| Kaynak listesi | 496/521 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6139 (840) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 151 aday |
| Türk listesi sayılan kaynak | 399 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 9290, paid: 3729, banned: 66302, foreign: 9021 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **23**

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

- **TR-DİĞER:** 198
- **TR-YEREL:** 135
- **TR-HABER:** 79
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 64
- **TR-SPOR:** 43
- **TR-BELGESEL:** 36
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 88 ms |
| TV8 | 100 | 6 | 1080p | 82 ms |
| Kanal 7 | 100 | 6 | 1080p | 113 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 196 ms |
| 360 | 100 | 6 | 1080p | 150 ms |
| Beyaz TV | 100 | 7 | 1080p | 129 ms |
| TV4 | 100 | 6 | 1080p | 37 ms |
| GZT TV | 100 | 3 | 1080p | 327 ms |
| Akit TV | 100 | 3 | 1080p | 150 ms |
| Bi Kanal | 100 | 4 | 1080p | 514 ms |
| TYT Türk | 100 | 3 | 1080p | 146 ms |
| Kanal 1 | 100 | 2 | 1080p | 205 ms |
| ATV ALANYA | 100 | 4 | 1080p | 374 ms |
| NDR | 100 | 1 | 1080p | 866 ms |
| TRT ARABIA | 100 | 1 | 1080p | 398 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 186 ms |
| Trace Sport Stars | 100 | 2 | 1080p | 449 ms |
| Red Bull TV | 100 | 5 | 1080p | 354 ms |
| SPORT FISHING TV | 100 | 1 | 1080p | 453 ms |
| SPORTS FISHING | 100 | 1 | 1080p | 370 ms |

## En verimli kaynaklar

- 193 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 81 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 76 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 67 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 66 sağlam · `official:https://www.bloomberght.com/tv`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 53 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 203
- connect: 155
- timeout: 49
- http 404: 47
- segment http 401: 16
- http 530: 10
- http 401: 5
- http 502: 5
- http 421: 5
- ffprobe: 4
- segment http 404: 4
- segment http 403: 4

_iptv-org ile zenginleştirilen kanal: 186_
