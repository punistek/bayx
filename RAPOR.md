# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 29-12-2026 18:09 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 38 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **727** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 341 |
| tr.m3u otomatik bölüm kaydı | 1077 |
| Test edilen adres | 3270 (derin/FFprobe: 500) |
| Sonuç | ✅ 2571 sağlam · ⚠️ 86 kararsız · 🚫 327 engelli · ❌ 286 ölü |
| Karantinada (bu tur atlandı) | 4079 |
| Kaynak listesi | 480/526 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7293 (974) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 154 aday |
| Türk listesi sayılan kaynak | 341 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11165, paid: 4854, banned: 87636, foreign: 42003 |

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

Kanalların kendi sitelerinden: **18** kanal sağlam · **7** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 205
- **TR-YEREL:** 134
- **TR-MÜZİK:** 87
- **TR-HABER:** 80
- **TR-ULUSAL:** 70
- **TR-SPOR:** 43
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 9

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 199 ms |
| Kanal D | 100 | 6 | 1080p | 357 ms |
| Show TV | 100 | 6 | 1080p | 98 ms |
| Show Türk | 100 | 5 | 1080p | 452 ms |
| NOW TV | 100 | 6 | 1080p | 371 ms |
| TV8 | 100 | 6 | 1080p | 113 ms |
| TV8,5 | 100 | 6 | 1080p | 567 ms |
| Kanal 7 | 100 | 5 | 1080p | 535 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 166 ms |
| 360 | 100 | 6 | 1080p | 190 ms |
| TV5 | 100 | 1 | 1080p | 545 ms |
| GZT TV | 100 | 2 | 1080p | 331 ms |
| Bi Kanal | 100 | 4 | 1080p | 101 ms |
| TYT Türk | 100 | 2 | 1080p | 559 ms |
| TGRT EU | 100 | 6 | 1080p | 134 ms |
| Ton TV | 100 | 6 | 1080p | 294 ms |
| ATV ALANYA | 100 | 4 | 1080p | 272 ms |
| NDR | 100 | 1 | 1080p | 843 ms |
| TRT ARABIA | 100 | 1 | 1080p | 321 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 265 ms |

## En verimli kaynaklar

- 260 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 108 sağlam · `official:https://www.bloomberght.com/tv`
- 98 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 61 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`

## Ölü/engelli nedenleri

- http 403: 255
- connect: 156
- variant http 403: 57
- http 404: 55
- timeout: 29
- not media: 13
- http 401: 11
- http 530: 10
- ffprobe: 6
- http 429: 5
- http 421: 5
- segment http 401: 2

_iptv-org ile zenginleştirilen kanal: 186_
