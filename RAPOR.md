# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 26-12-2026 08:59 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 29 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **728** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 342 |
| tr.m3u otomatik bölüm kaydı | 1078 |
| Test edilen adres | 3744 (derin/FFprobe: 500) |
| Sonuç | ✅ 2880 sağlam · ⚠️ 70 kararsız · 🚫 290 engelli · ❌ 504 ölü |
| Karantinada (bu tur atlandı) | 3453 |
| Kaynak listesi | 444/467 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7141 (900) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 152 aday |
| Türk listesi sayılan kaynak | 338 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11639, paid: 6282, banned: 73789, foreign: 62116 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **47** · Çalışmayan: **8**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **47**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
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

- **TR-DİĞER:** 205
- **TR-YEREL:** 136
- **TR-MÜZİK:** 83
- **TR-HABER:** 80
- **TR-ULUSAL:** 67
- **TR-SPOR:** 53
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 17
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 8

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 117 ms |
| TRT Türk | 100 | 6 | 1080p | 124 ms |
| Show Türk | 100 | 5 | 1080p | 114 ms |
| NOW TV | 100 | 6 | 1080p | 121 ms |
| TV8,5 | 100 | 6 | 1080p | 119 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 183 ms |
| 360 | 100 | 6 | 1080p | 122 ms |
| TV4 | 100 | 6 | 1080p | 38 ms |
| TV5 | 100 | 1 | 1080p | 651 ms |
| GZT TV | 100 | 2 | 1080p | 300 ms |
| Meltem TV | 100 | 6 | 1080p | 143 ms |
| Bi Kanal | 100 | 4 | 1080p | 507 ms |
| TYT Türk | 100 | 2 | 1080p | 194 ms |
| TRT ARABIA | 100 | 1 | 1080p | 480 ms |
| TRT Arabi | 100 | 6 | 1080p | 251 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 95 ms |
| Red Bull TV | 100 | 6 | 1080p | 286 ms |
| SPORT FISHING TV | 100 | 1 | 1080p | 519 ms |
| SPORTS FISHING | 100 | 1 | 1080p | 305 ms |
| TAY TV | 100 | 3 | 1080p | 117 ms |

## En verimli kaynaklar

- 252 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 159 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 104 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 88 sağlam · `official:https://www.bloomberght.com/tv`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Tomas.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Uno.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/akcia.m3u`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`

## Ölü/engelli nedenleri

- timeout: 192
- http 403: 187
- connect: 187
- variant http 403: 82
- http 404: 78
- http 410: 24
- segment http 403: 14
- vod: 8
- ffprobe: 5
- http 401: 4
- http 502: 4
- segment http 401: 3

_iptv-org ile zenginleştirilen kanal: 186_
