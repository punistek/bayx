# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 28-12-2026 19:50 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 36 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **721** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 343 |
| tr.m3u otomatik bölüm kaydı | 1073 |
| Test edilen adres | 3879 (derin/FFprobe: 500) |
| Sonuç | ✅ 2476 sağlam · ⚠️ 103 kararsız · 🚫 245 engelli · ❌ 1055 ölü |
| Karantinada (bu tur atlandı) | 2874 |
| Kaynak listesi | 425/475 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6697 (924) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 152 aday |
| Türk listesi sayılan kaynak | 344 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11035, paid: 4872, banned: 75744, foreign: 40531 |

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

Kanalların kendi sitelerinden: **20** kanal sağlam · **5** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 206
- **TR-YEREL:** 133
- **TR-MÜZİK:** 89
- **TR-HABER:** 79
- **TR-ULUSAL:** 67
- **TR-SPOR:** 42
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 8

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 168 ms |
| A2 | 100 | 6 | 1080p | 163 ms |
| Show TV | 100 | 6 | 1080p | 315 ms |
| Show Türk | 100 | 5 | 1080p | 731 ms |
| NOW TV | 100 | 6 | 1080p | 300 ms |
| TV8 | 100 | 6 | 1080p | 138 ms |
| Kanal 7 | 100 | 5 | 1080p | 745 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 206 ms |
| 360 | 100 | 6 | 1080p | 400 ms |
| TV5 | 100 | 1 | 1080p | 817 ms |
| GZT TV | 100 | 2 | 1080p | 349 ms |
| Bi Kanal | 100 | 4 | 1080p | 138 ms |
| TYT Türk | 100 | 2 | 1080p | 773 ms |
| Show Max | 100 | 6 | 1080p | 428 ms |
| TGRT EU | 100 | 6 | 1080p | 225 ms |
| Ton TV | 100 | 6 | 1080p | 324 ms |
| ATV ALANYA | 100 | 4 | 1080p | 442 ms |
| TRT ARABIA | 100 | 1 | 1080p | 598 ms |
| TRT Spor | 100 | 6 | 1080p | 607 ms |
| HT Spor | 100 | 6 | 1080p | 344 ms |

## En verimli kaynaklar

- 187 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 104 sağlam · `official:https://www.bloomberght.com/tv`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 81 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 61 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 58 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 54 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`

## Ölü/engelli nedenleri

- http 404: 686
- http 403: 171
- connect: 156
- timeout: 125
- variant http 403: 59
- not media: 18
- http 410: 11
- http 401: 10
- http 502: 10
- segment http 404: 7
- vod: 7
- http 500: 7

_iptv-org ile zenginleştirilen kanal: 186_
