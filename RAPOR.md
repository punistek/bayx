# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 02-01-2027 09:19 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 11 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **708** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 342 |
| tr.m3u otomatik bölüm kaydı | 1060 |
| Test edilen adres | 2996 (derin/FFprobe: 500) |
| Sonuç | ✅ 2526 sağlam · ⚠️ 61 kararsız · 🚫 127 engelli · ❌ 282 ölü |
| Karantinada (bu tur atlandı) | 3935 |
| Kaynak listesi | 445/491 indirildi |
| Site çözücüleri (7 spor kaynağı) | 79 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6875 (1008) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 153 aday |
| Türk listesi sayılan kaynak | 353 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11419, paid: 5561, banned: 79052, foreign: 54429 |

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

- **TR-DİĞER:** 196
- **TR-YEREL:** 135
- **TR-HABER:** 80
- **TR-MÜZİK:** 79
- **TR-ULUSAL:** 67
- **TR-SPOR:** 44
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 22
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 204 ms |
| ATV | 100 | 6 | 1080p | 223 ms |
| Kanal D | 100 | 6 | 1080p | 123 ms |
| Show TV | 100 | 6 | 1080p | 129 ms |
| Show Türk | 100 | 5 | 1080p | 133 ms |
| NOW TV | 100 | 6 | 1080p | 248 ms |
| Kanal 7 | 100 | 6 | 1080p | 706 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 197 ms |
| 360 | 100 | 6 | 1080p | 321 ms |
| TV5 | 100 | 1 | 1080p | 771 ms |
| GZT TV | 100 | 2 | 1080p | 412 ms |
| Akit TV | 100 | 3 | 1080p | 128 ms |
| TYT Türk | 100 | 2 | 1080p | 845 ms |
| ATV Avrupa | 100 | 4 | 1080p | 548 ms |
| Ton TV | 100 | 6 | 1080p | 359 ms |
| TRT ARABIA | 100 | 1 | 1080p | 866 ms |
| TV8 Int | 100 | 1 | 1080p | 530 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 427 ms |
| TRT Spor | 100 | 6 | 1080p | 409 ms |
| HT Spor | 100 | 6 | 1080p | 128 ms |

## En verimli kaynaklar

- 244 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 130 sağlam · `official:https://www.bloomberght.com/tv`
- 122 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 107 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 95 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 86 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 58 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 57 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 51 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`

## Ölü/engelli nedenleri

- connect: 109
- timeout: 69
- http 403: 60
- variant http 403: 57
- http 404: 37
- http 429: 18
- http 410: 10
- segment http 520: 8
- segment http 403: 8
- vod: 5
- http 502: 5
- variant http 404: 4

_iptv-org ile zenginleştirilen kanal: 186_
