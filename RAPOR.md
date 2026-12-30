# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 31-12-2026 02:50 (TSİ) · **Test bölgesi:** github · **Süre:** 16 dk 3 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **702** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 325 |
| tr.m3u otomatik bölüm kaydı | 1038 |
| Test edilen adres | 3957 (derin/FFprobe: 500) |
| Sonuç | ✅ 2401 sağlam · ⚠️ 54 kararsız · 🚫 199 engelli · ❌ 1303 ölü |
| Karantinada (bu tur atlandı) | 6533 |
| Kaynak listesi | 740/785 indirildi |
| Site çözücüleri (7 spor kaynağı) | 63 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10434 (758) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 162 · 150 aday |
| Türk listesi sayılan kaynak | 351 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 56585, paid: 7114, banned: 103290, foreign: 84709 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **44** · Çalışmayan: **11**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **44**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- KRT TV — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- DMAX — 1 kayıt · variant http 403
- K Y TV — 1 kayıt · variant http 403
- KABE TV — 1 kayıt · variant http 403
- S F R TV — 1 kayıt · variant http 403
- TAR M T RK — 1 kayıt · variant http 403

</details>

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
| TRT 1 | sabit | ✅ 1/2 adres sağlam |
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
- **TR-YEREL:** 130
- **TR-MÜZİK:** 83
- **TR-HABER:** 76
- **TR-ULUSAL:** 68
- **TR-SPOR:** 41
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 17
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 6 | 1080p | 137 ms |
| Show Türk | 100 | 4 | 1080p | 333 ms |
| NOW TV | 100 | 6 | 1080p | 364 ms |
| Kanal 7 | 100 | 4 | 1080p | 881 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 193 ms |
| 360 | 100 | 6 | 1080p | 224 ms |
| TV5 | 100 | 1 | 1080p | 651 ms |
| GZT TV | 100 | 2 | 1080p | 320 ms |
| Akit TV | 100 | 2 | 1080p | 436 ms |
| Bi Kanal | 100 | 4 | 1080p | 394 ms |
| TYT Türk | 100 | 2 | 1080p | 818 ms |
| Ton TV | 100 | 6 | 1080p | 338 ms |
| ATV ALANYA | 100 | 4 | 1080p | 379 ms |
| TRT ARABIA | 100 | 1 | 1080p | 816 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 323 ms |
| VT KISUM TRT | 100 | 1 | 1080p | 372 ms |
| HT Spor | 100 | 6 | 1080p | 310 ms |
| TJK TV | 100 | 3 | 1080p | 425 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 268 ms |
| TOP BARÇA SPAIN | 100 | 1 | 1080p | 245 ms |

## En verimli kaynaklar

- 180 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 118 sağlam · `official:https://www.bloomberght.com/tv`
- 89 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 86 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 61 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 55 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- radio: 447
- timeout: 204
- connect: 192
- http 404: 148
- http 429: 139
- http 403: 130
- suspect panel server header: 75
- variant http 403: 55
- not media: 29
- variant: 14
- segment http 403: 13
- ffprobe: 12

_iptv-org ile zenginleştirilen kanal: 186_
