# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 28-12-2026 09:28 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 23 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **712** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 347 |
| tr.m3u otomatik bölüm kaydı | 1068 |
| Test edilen adres | 2985 (derin/FFprobe: 500) |
| Sonuç | ✅ 2561 sağlam · ⚠️ 73 kararsız · 🚫 249 engelli · ❌ 102 ölü |
| Karantinada (bu tur atlandı) | 3679 |
| Kaynak listesi | 430/478 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6608 (940) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 148 aday |
| Türk listesi sayılan kaynak | 346 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11023, paid: 5020, banned: 75841, foreign: 40689 |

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 199
- **TR-YEREL:** 134
- **TR-MÜZİK:** 82
- **TR-HABER:** 79
- **TR-ULUSAL:** 67
- **TR-SPOR:** 45
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 8

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 253 ms |
| A2 | 100 | 6 | 1080p | 327 ms |
| Show TV | 100 | 6 | 1080p | 149 ms |
| Show Türk | 100 | 5 | 1080p | 165 ms |
| NOW TV | 100 | 6 | 1080p | 213 ms |
| Kanal 7 | 100 | 6 | 1080p | 750 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 256 ms |
| 360 | 100 | 6 | 1080p | 390 ms |
| TV5 | 100 | 1 | 1080p | 870 ms |
| GZT TV | 100 | 2 | 1080p | 423 ms |
| Bi Kanal | 100 | 4 | 1080p | 246 ms |
| TYT Türk | 100 | 2 | 1080p | 193 ms |
| Show Max | 100 | 6 | 1080p | 376 ms |
| TGRT EU | 100 | 6 | 1080p | 202 ms |
| Ton TV | 100 | 6 | 1080p | 587 ms |
| TRT ARABIA | 100 | 1 | 1080p | 268 ms |
| TRT Arabi | 100 | 6 | 1080p | 420 ms |
| TRT Spor | 100 | 6 | 1080p | 449 ms |
| HT Spor | 100 | 6 | 1080p | 236 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 292 ms |

## En verimli kaynaklar

- 251 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 129 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 102 sağlam · `official:https://www.bloomberght.com/tv`
- 101 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`

## Ölü/engelli nedenleri

- http 403: 139
- variant http 403: 86
- http 404: 37
- timeout: 35
- http 401: 12
- segment http 403: 9
- segment http 404: 6
- ffprobe: 6
- connect: 5
- variant http 404: 4
- http 502: 4
- segment not media: 4

_iptv-org ile zenginleştirilen kanal: 186_
