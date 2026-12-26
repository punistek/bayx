# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 26-12-2026 16:10 (TSİ) · **Test bölgesi:** github · **Süre:** 15 dk 7 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **733** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 341 |
| tr.m3u otomatik bölüm kaydı | 1083 |
| Test edilen adres | 5929 (derin/FFprobe: 500) |
| Sonuç | ✅ 2797 sağlam · ⚠️ 76 kararsız · 🚫 531 engelli · ❌ 2525 ölü |
| Karantinada (bu tur atlandı) | 4822 |
| Kaynak listesi | 866/918 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10695 (632) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 148 aday |
| Türk listesi sayılan kaynak | 357 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 58911, paid: 8657, banned: 94191, foreign: 110209 |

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

Kanalların kendi sitelerinden: **18** kanal sağlam · **10** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 208
- **TR-YEREL:** 133
- **TR-MÜZİK:** 88
- **TR-HABER:** 76
- **TR-ULUSAL:** 69
- **TR-SPOR:** 51
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 17
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 6 | 1080p | 103 ms |
| Show Türk | 100 | 5 | 1080p | 262 ms |
| NOW TV | 100 | 6 | 1080p | 154 ms |
| Kanal 7 | 100 | 6 | 1080p | 150 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 169 ms |
| 360 | 100 | 6 | 1080p | 154 ms |
| TV4 | 100 | 6 | 1080p | 6 ms |
| TV5 | 100 | 1 | 1080p | 508 ms |
| GZT TV | 100 | 2 | 1080p | 233 ms |
| Meltem TV | 100 | 6 | 1080p | 130 ms |
| TYT Türk | 100 | 2 | 1080p | 116 ms |
| tabii TV | 100 | 6 | 1080p | 837 ms |
| TRT ARABIA | 100 | 1 | 1080p | 434 ms |
| TRT Arabi | 100 | 6 | 1080p | 234 ms |
| TRT Spor | 100 | 6 | 1080p | 412 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 357 ms |
| SPORT FISHING TV | 100 | 1 | 1080p | 647 ms |
| SPORTS FISHING | 100 | 1 | 1080p | 197 ms |
| TAY TV | 100 | 4 | 1080p | 90 ms |
| TOP BARÇA SPAIN | 100 | 1 | 1080p | 251 ms |

## En verimli kaynaklar

- 246 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 90 sağlam · `official:https://www.bloomberght.com/tv`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Tomas.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Uno.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/akcia.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 62 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 60 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 56 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`

## Ölü/engelli nedenleri

- http 404: 1112
- connect: 565
- http 403: 432
- timeout: 326
- radio: 289
- variant http 403: 84
- not media: 65
- vod: 42
- http 410: 24
- segment not media: 23
- variant http 501: 19
- http 500: 11

_iptv-org ile zenginleştirilen kanal: 186_
