# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 31-12-2026 17:39 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 49 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **730** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 334 |
| tr.m3u otomatik bölüm kaydı | 1075 |
| Test edilen adres | 3560 (derin/FFprobe: 500) |
| Sonuç | ✅ 2447 sağlam · ⚠️ 76 kararsız · 🚫 308 engelli · ❌ 729 ölü |
| Karantinada (bu tur atlandı) | 6837 |
| Kaynak listesi | 817/866 indirildi |
| Site çözücüleri (7 spor kaynağı) | 63 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10341 (720) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 162 · 152 aday |
| Türk listesi sayılan kaynak | 352 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 56325, paid: 6472, banned: 102822, foreign: 83257 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **44** · Çalışmayan: **11**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **44**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- TRT Çocuk — 1 kayıt · variant http 403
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

- **TR-DİĞER:** 213
- **TR-YEREL:** 135
- **TR-MÜZİK:** 85
- **TR-HABER:** 78
- **TR-ULUSAL:** 67
- **TR-SPOR:** 42
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 21
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 6 | 1080p | 137 ms |
| Show TV | 100 | 6 | 1080p | 116 ms |
| Show Türk | 100 | 5 | 1080p | 427 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 213 ms |
| Teve2 | 100 | 6 | 1080p | 121 ms |
| 360 | 100 | 6 | 1080p | 242 ms |
| TV5 | 100 | 1 | 1080p | 639 ms |
| GZT TV | 100 | 2 | 1080p | 299 ms |
| Akit TV | 100 | 3 | 1080p | 138 ms |
| TYT Türk | 100 | 2 | 1080p | 605 ms |
| TGRT EU | 100 | 6 | 1080p | 153 ms |
| ATV Avrupa | 100 | 3 | 1080p | 128 ms |
| Ton TV | 100 | 6 | 1080p | 280 ms |
| ATV ALANYA | 100 | 4 | 1080p | 340 ms |
| TRT ARABIA | 100 | 1 | 1080p | 757 ms |
| TV8 Int | 100 | 1 | 1080p | 507 ms |
| TRT Kurdî | 100 | 6 | 1080p | 121 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 324 ms |
| VT KISUM TRT | 100 | 1 | 1080p | 670 ms |
| HT Spor | 100 | 6 | 1080p | 115 ms |

## En verimli kaynaklar

- 257 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 122 sağlam · `official:https://www.bloomberght.com/tv`
- 109 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 97 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`

## Ölü/engelli nedenleri

- radio: 436
- http 403: 235
- variant http 403: 71
- suspect panel server header: 71
- timeout: 59
- connect: 42
- http 404: 33
- not media: 24
- http 429: 10
- http 504: 9
- segment not media: 8
- ffprobe: 7

_iptv-org ile zenginleştirilen kanal: 186_
