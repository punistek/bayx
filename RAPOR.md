# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 27-12-2026 00:57 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 47 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **725** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 339 |
| tr.m3u otomatik bölüm kaydı | 1073 |
| Test edilen adres | 3650 (derin/FFprobe: 500) |
| Sonuç | ✅ 2695 sağlam · ⚠️ 139 kararsız · 🚫 347 engelli · ❌ 469 ölü |
| Karantinada (bu tur atlandı) | 3780 |
| Kaynak listesi | 535/586 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7374 (835) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 154 aday |
| Türk listesi sayılan kaynak | 344 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11865, paid: 6412, banned: 69672, foreign: 70368 |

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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 204
- **TR-YEREL:** 132
- **TR-MÜZİK:** 86
- **TR-HABER:** 77
- **TR-ULUSAL:** 65
- **TR-SPOR:** 50
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 37
- **TR-DİNİ:** 16
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 8

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 4 | 1080p | 91 ms |
| NOW TV | 100 | 6 | 1080p | 96 ms |
| TV8,5 | 100 | 6 | 1080p | 96 ms |
| Kanal 7 | 100 | 6 | 1080p | 109 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 161 ms |
| 360 | 100 | 6 | 1080p | 96 ms |
| TV4 | 100 | 6 | 1080p | 21 ms |
| TV5 | 100 | 1 | 1080p | 520 ms |
| GZT TV | 100 | 2 | 1080p | 275 ms |
| Meltem TV | 100 | 6 | 1080p | 127 ms |
| Bi Kanal | 100 | 4 | 1080p | 203 ms |
| TYT Türk | 100 | 2 | 1080p | 116 ms |
| tabii TV | 100 | 6 | 1080p | 850 ms |
| Ton TV | 100 | 6 | 1080p | 288 ms |
| ATV ALANYA | 100 | 4 | 1080p | 243 ms |
| TRT ARABIA | 100 | 1 | 1080p | 366 ms |
| TRT Arabi | 100 | 6 | 1080p | 371 ms |
| TRT Spor | 100 | 6 | 1080p | 312 ms |
| HT Spor | 100 | 6 | 1080p | 92 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 174 ms |

## En verimli kaynaklar

- 248 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 96 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `official:https://www.bloomberght.com/tv`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Tomas.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Uno.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/akcia.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 64 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 62 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`

## Ölü/engelli nedenleri

- http 403: 243
- connect: 189
- timeout: 146
- variant http 403: 82
- http 404: 80
- http 410: 25
- segment http 403: 10
- segment http 401: 9
- vod: 5
- ffprobe: 4
- http 503: 4
- not media: 3

_iptv-org ile zenginleştirilen kanal: 186_
