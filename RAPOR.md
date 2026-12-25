# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 26-12-2026 02:03 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 20 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **709** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 339 |
| tr.m3u otomatik bölüm kaydı | 1058 |
| Test edilen adres | 3403 (derin/FFprobe: 500) |
| Sonuç | ✅ 2657 sağlam · ⚠️ 64 kararsız · 🚫 220 engelli · ❌ 462 ölü |
| Karantinada (bu tur atlandı) | 3592 |
| Kaynak listesi | 371/468 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6939 (1025) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 0 · 151 aday |
| Türk listesi sayılan kaynak | 316 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | paid: 5315, banned: 49297, credential: 1483, foreign: 53971 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **45** · Çalışmayan: **10**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **45**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- KRT TV — 1 kayıt · http 503
- A News — 1 kayıt · http 503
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
| TRT 1 | sabit | ✅ 1/2 adres sağlam |
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 204
- **TR-YEREL:** 136
- **TR-MÜZİK:** 84
- **TR-HABER:** 77
- **TR-ULUSAL:** 66
- **TR-SPOR:** 49
- **TR-ÇOCUK:** 32
- **TR-BELGESEL:** 31
- **TR-DİNİ:** 15
- **TR-DİZİ:** 9
- **TR-SİNEMA:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 277 ms |
| Kanal D | 100 | 6 | 1080p | 572 ms |
| Show Türk | 100 | 5 | 1080p | 231 ms |
| NOW TV | 100 | 6 | 1080p | 143 ms |
| Kanal 7 | 100 | 6 | 1080p | 145 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 725 ms |
| 360 | 100 | 6 | 1080p | 143 ms |
| TV4 | 100 | 6 | 1080p | 52 ms |
| TV5 | 100 | 1 | 1080p | 812 ms |
| GZT TV | 100 | 2 | 1080p | 443 ms |
| Meltem TV | 100 | 6 | 1080p | 677 ms |
| Bi Kanal | 100 | 4 | 1080p | 562 ms |
| TYT Türk | 100 | 2 | 1080p | 765 ms |
| Flash TV | 100 | 2 | 1080p | 184 ms |
| Ton TV | 100 | 6 | 1080p | 379 ms |
| ATV ALANYA | 100 | 4 | 1080p | 661 ms |
| TRT ARABIA | 100 | 1 | 1080p | 373 ms |
| TRT Arabi | 100 | 6 | 1080p | 67 ms |
| TRT Spor | 100 | 6 | 1080p | 620 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 92 ms |

## En verimli kaynaklar

- 204 sağlam · `https://raw.githubusercontent.com/umutderler66/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 86 sağlam · `official:https://www.bloomberght.com/tv`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/akcia.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 75 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 71 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 68 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 56 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 55 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`

## Ölü/engelli nedenleri

- timeout: 161
- connect: 153
- http 403: 142
- http 404: 72
- variant http 403: 60
- http 503: 25
- http 410: 20
- segment http 403: 13
- ffprobe: 7
- segment http 404: 7
- vod: 7
- http 429: 6

_iptv-org ile zenginleştirilen kanal: 186_
