# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 01-01-2027 23:01 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 53 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **700** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 340 |
| tr.m3u otomatik bölüm kaydı | 1050 |
| Test edilen adres | 3685 (derin/FFprobe: 500) |
| Sonuç | ✅ 2418 sağlam · ⚠️ 101 kararsız · 🚫 306 engelli · ❌ 860 ölü |
| Karantinada (bu tur atlandı) | 3139 |
| Kaynak listesi | 433/477 indirildi |
| Site çözücüleri (7 spor kaynağı) | 63 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6768 (1006) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 153 aday |
| Türk listesi sayılan kaynak | 354 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11098, paid: 5011, banned: 83625, foreign: 39664 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **45** · Çalışmayan: **10**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **45**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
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

- **TR-DİĞER:** 198
- **TR-YEREL:** 133
- **TR-MÜZİK:** 80
- **TR-HABER:** 78
- **TR-ULUSAL:** 65
- **TR-BELGESEL:** 41
- **TR-SPOR:** 39
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 21
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| ATV | 100 | 6 | 1080p | 217 ms |
| Kanal D | 100 | 6 | 1080p | 153 ms |
| Show TV | 100 | 6 | 1080p | 716 ms |
| Show Türk | 100 | 4 | 1080p | 412 ms |
| Kanal 7 | 100 | 3 | 1080p | 705 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 771 ms |
| 360 | 100 | 6 | 1080p | 248 ms |
| TV5 | 100 | 1 | 1080p | 873 ms |
| GZT TV | 100 | 2 | 1080p | 421 ms |
| Akit TV | 100 | 2 | 1080p | 291 ms |
| TYT Türk | 100 | 2 | 1080p | 907 ms |
| TGRT EU | 100 | 6 | 1080p | 198 ms |
| ATV Avrupa | 100 | 4 | 1080p | 158 ms |
| Ton TV | 100 | 6 | 1080p | 362 ms |
| TRT ARABIA | 100 | 1 | 1080p | 247 ms |
| TV8 Int | 100 | 1 | 1080p | 319 ms |
| TRT Arabi | 100 | 5 | 1080p | 58 ms |
| HT Spor | 100 | 6 | 1080p | 247 ms |
| TJK TV | 100 | 1 | 1080p | 709 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 192 ms |

## En verimli kaynaklar

- 243 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 128 sağlam · `official:https://www.bloomberght.com/tv`
- 108 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 92 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 58 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 57 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 51 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`

## Ölü/engelli nedenleri

- http 404: 329
- connect: 250
- http 403: 247
- timeout: 125
- variant http 403: 55
- http 421: 26
- not media: 26
- vod: 19
- http 500: 18
- http 429: 15
- ffprobe: 10
- variant http 404: 8

_iptv-org ile zenginleştirilen kanal: 186_
