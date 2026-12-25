# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 25-12-2026 16:53 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 30 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **740** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 341 |
| tr.m3u otomatik bölüm kaydı | 1091 |
| Test edilen adres | 5103 (derin/FFprobe: 500) |
| Sonuç | ✅ 2482 sağlam · ⚠️ 79 kararsız · 🚫 659 engelli · ❌ 1883 ölü |
| Karantinada (bu tur atlandı) | 3545 |
| Kaynak listesi | 654/686 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8592 (839) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 158 aday |
| Türk listesi sayılan kaynak | 468 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 53438, paid: 5450, banned: 71202, foreign: 19809 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **45** · Çalışmayan: **10**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **45**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- KRT TV — 1 kayıt · variant http 403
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

- **TR-DİĞER:** 217
- **TR-YEREL:** 135
- **TR-MÜZİK:** 82
- **TR-HABER:** 81
- **TR-ULUSAL:** 69
- **TR-SPOR:** 52
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 578 ms |
| A2 | 100 | 6 | 1080p | 155 ms |
| Kanal D | 100 | 6 | 1080p | 122 ms |
| Show TV | 100 | 6 | 1080p | 219 ms |
| Show Türk | 100 | 5 | 1080p | 220 ms |
| NOW TV | 100 | 6 | 1080p | 510 ms |
| Kanal 7 | 100 | 6 | 1080p | 232 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 214 ms |
| 360 | 100 | 6 | 1080p | 290 ms |
| TV4 | 100 | 6 | 1080p | 38 ms |
| GZT TV | 100 | 2 | 1080p | 422 ms |
| Meltem TV | 100 | 6 | 1080p | 154 ms |
| Bi Kanal | 100 | 4 | 1080p | 537 ms |
| TYT Türk | 100 | 2 | 1080p | 660 ms |
| Show Max | 100 | 6 | 1080p | 139 ms |
| TGRT EU | 100 | 6 | 1080p | 310 ms |
| Ton TV | 100 | 6 | 1080p | 307 ms |
| TRT ARABIA | 100 | 1 | 1080p | 777 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 373 ms |
| TRT Arabi | 100 | 6 | 1080p | 495 ms |

## En verimli kaynaklar

- 249 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 100 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/LVint%2B.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 84 sağlam · `official:https://www.bloomberght.com/tv`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 62 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 60 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/LV%2B%2B.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 404: 926
- http 403: 560
- connect: 469
- timeout: 295
- variant http 403: 83
- not media: 48
- http 421: 36
- vod: 21
- http 500: 21
- http 302: 11
- variant http 404: 9
- http 400: 7

_iptv-org ile zenginleştirilen kanal: 186_
