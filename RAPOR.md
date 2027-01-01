# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 01-01-2027 09:57 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 45 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **708** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 340 |
| tr.m3u otomatik bölüm kaydı | 1058 |
| Test edilen adres | 2880 (derin/FFprobe: 500) |
| Sonuç | ✅ 2525 sağlam · ⚠️ 64 kararsız · 🚫 131 engelli · ❌ 160 ölü |
| Karantinada (bu tur atlandı) | 3855 |
| Kaynak listesi | 429/473 indirildi |
| Site çözücüleri (7 spor kaynağı) | 63 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6679 (1009) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 153 aday |
| Türk listesi sayılan kaynak | 351 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 10987, paid: 4974, banned: 79188, foreign: 39817 |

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

- **TR-DİĞER:** 194
- **TR-YEREL:** 133
- **TR-HABER:** 80
- **TR-MÜZİK:** 78
- **TR-ULUSAL:** 68
- **TR-SPOR:** 44
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 22
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| ATV | 100 | 6 | 1080p | 223 ms |
| A2 | 100 | 6 | 1080p | 485 ms |
| Kanal D | 100 | 6 | 1080p | 158 ms |
| Show TV | 100 | 6 | 1080p | 159 ms |
| Show Türk | 100 | 5 | 1080p | 146 ms |
| Kanal 7 | 100 | 6 | 1080p | 765 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 217 ms |
| 360 | 100 | 6 | 1080p | 300 ms |
| Beyaz TV | 100 | 6 | 1080p | 166 ms |
| TV5 | 100 | 1 | 1080p | 834 ms |
| GZT TV | 100 | 2 | 1080p | 394 ms |
| Akit TV | 100 | 3 | 1080p | 175 ms |
| TYT Türk | 100 | 2 | 1080p | 869 ms |
| TGRT EU | 100 | 6 | 1080p | 171 ms |
| ATV Avrupa | 100 | 3 | 1080p | 692 ms |
| Ton TV | 100 | 6 | 1080p | 395 ms |
| TRT ARABIA | 100 | 1 | 1080p | 782 ms |
| TV8 Int | 100 | 1 | 1080p | 179 ms |
| TRT Arabi | 100 | 5 | 1080p | 550 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 430 ms |

## En verimli kaynaklar

- 256 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 126 sağlam · `official:https://www.bloomberght.com/tv`
- 122 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 108 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 91 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 57 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 68
- suspect panel server header: 68
- variant http 403: 57
- http 404: 30
- timeout: 28
- ffprobe: 10
- http 429: 9
- variant: 6
- empty playlist: 2
- http 401: 2
- not media: 2
- http 502: 2

_iptv-org ile zenginleştirilen kanal: 186_
