# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 30-12-2026 02:47 (TSİ) · **Test bölgesi:** github · **Süre:** 16 dk 8 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **744** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 348 |
| tr.m3u otomatik bölüm kaydı | 1101 |
| Test edilen adres | 3937 (derin/FFprobe: 500) |
| Sonuç | ✅ 2612 sağlam · ⚠️ 67 kararsız · 🚫 254 engelli · ❌ 1004 ölü |
| Karantinada (bu tur atlandı) | 6464 |
| Kaynak listesi | 779/828 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10345 (588) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 153 aday |
| Türk listesi sayılan kaynak | 412 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 46639, paid: 7408, banned: 95675, foreign: 96593 |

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

Kanalların kendi sitelerinden: **19** kanal sağlam · **6** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 222
- **TR-YEREL:** 133
- **TR-MÜZİK:** 89
- **TR-HABER:** 79
- **TR-ULUSAL:** 68
- **TR-SPOR:** 45
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 17
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 9

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 142 ms |
| TRT Türk | 100 | 6 | 1080p | 329 ms |
| A2 | 100 | 6 | 1080p | 292 ms |
| Kanal D | 100 | 6 | 1080p | 134 ms |
| Show TV | 100 | 6 | 1080p | 138 ms |
| NOW TV | 100 | 6 | 1080p | 453 ms |
| TV8 | 100 | 6 | 1080p | 140 ms |
| TV8,5 | 100 | 6 | 1080p | 774 ms |
| Kanal 7 | 100 | 4 | 1080p | 722 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 209 ms |
| 360 | 100 | 6 | 1080p | 304 ms |
| TV5 | 100 | 1 | 1080p | 832 ms |
| GZT TV | 100 | 2 | 1080p | 445 ms |
| Bi Kanal | 100 | 4 | 1080p | 204 ms |
| TYT Türk | 100 | 2 | 1080p | 753 ms |
| TGRT EU | 100 | 6 | 1080p | 360 ms |
| Ton TV | 100 | 6 | 1080p | 331 ms |
| TRT ARABIA | 100 | 1 | 1080p | 248 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 329 ms |
| VT KISUM TRT | 100 | 1 | 1080p | 208 ms |

## En verimli kaynaklar

- 265 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 110 sağlam · `official:https://www.bloomberght.com/tv`
- 95 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 56 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`

## Ölü/engelli nedenleri

- radio: 606
- connect: 166
- http 403: 158
- timeout: 89
- variant http 403: 65
- http 404: 59
- not media: 36
- segment http 403: 20
- http 401: 10
- http 410: 10
- variant http 501: 9
- http 429: 7

_iptv-org ile zenginleştirilen kanal: 186_
