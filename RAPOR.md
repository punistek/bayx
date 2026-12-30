# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 30-12-2026 17:26 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 9 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **709** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 342 |
| tr.m3u otomatik bölüm kaydı | 1060 |
| Test edilen adres | 3378 (derin/FFprobe: 500) |
| Sonuç | ✅ 2593 sağlam · ⚠️ 58 kararsız · 🚫 337 engelli · ❌ 390 ölü |
| Karantinada (bu tur atlandı) | 3394 |
| Kaynak listesi | 424/468 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6716 (1002) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 153 aday |
| Türk listesi sayılan kaynak | 343 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11013, paid: 4829, banned: 75838, foreign: 40635 |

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

- **TR-DİĞER:** 197
- **TR-YEREL:** 132
- **TR-MÜZİK:** 86
- **TR-HABER:** 80
- **TR-ULUSAL:** 68
- **TR-SPOR:** 40
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 8

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 5 | 1080p | 365 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 187 ms |
| TV5 | 100 | 1 | 1080p | 648 ms |
| GZT TV | 100 | 2 | 1080p | 399 ms |
| Akit TV | 100 | 2 | 1080p | 392 ms |
| Bi Kanal | 100 | 4 | 1080p | 588 ms |
| TYT Türk | 100 | 2 | 1080p | 698 ms |
| TGRT EU | 100 | 6 | 1080p | 295 ms |
| Ton TV | 100 | 6 | 1080p | 291 ms |
| ATV ALANYA | 100 | 4 | 1080p | 372 ms |
| TRT ARABIA | 100 | 1 | 1080p | 575 ms |
| TRT Arabi | 100 | 6 | 1080p | 62 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 242 ms |
| HT Spor | 100 | 6 | 1080p | 123 ms |
| TJK TV | 100 | 4 | 1080p | 490 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 467 ms |
| Red Bull TV | 100 | 6 | 1080p | 305 ms |
| TOP BARÇA SPAIN | 100 | 1 | 1080p | 187 ms |
| Motorsport TV | 100 | 1 | 1080p | 664 ms |
| Halk TV | 100 | 6 | 1080p | 497 ms |

## En verimli kaynaklar

- 184 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 114 sağlam · `official:https://www.bloomberght.com/tv`
- 92 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 78 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 65 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 62 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 53 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`

## Ölü/engelli nedenleri

- http 403: 265
- connect: 233
- variant http 403: 57
- http 404: 56
- timeout: 53
- not media: 9
- http 401: 8
- http 421: 7
- http 429: 7
- variant http 404: 4
- ffprobe: 4
- segment http 401: 4

_iptv-org ile zenginleştirilen kanal: 186_
