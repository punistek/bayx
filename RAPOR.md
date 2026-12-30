# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 30-12-2026 19:24 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 15 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **704** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 326 |
| tr.m3u otomatik bölüm kaydı | 1039 |
| Test edilen adres | 3710 (derin/FFprobe: 500) |
| Sonuç | ✅ 2503 sağlam · ⚠️ 75 kararsız · 🚫 472 engelli · ❌ 660 ölü |
| Karantinada (bu tur atlandı) | 5745 |
| Kaynak listesi | 802/851 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9399 (712) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 149 aday |
| Türk listesi sayılan kaynak | 338 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 73069, paid: 7228, banned: 92178, foreign: 81876 |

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

- **TR-DİĞER:** 198
- **TR-YEREL:** 132
- **TR-MÜZİK:** 83
- **TR-HABER:** 77
- **TR-ULUSAL:** 66
- **TR-BELGESEL:** 40
- **TR-SPOR:** 39
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 9

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 4 | 1080p | 665 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 187 ms |
| GZT TV | 100 | 2 | 1080p | 321 ms |
| Akit TV | 100 | 1 | 1080p | 288 ms |
| Bi Kanal | 100 | 4 | 1080p | 580 ms |
| TYT Türk | 100 | 2 | 1080p | 695 ms |
| TGRT EU | 100 | 6 | 1080p | 182 ms |
| Ton TV | 100 | 6 | 1080p | 290 ms |
| TRT ARABIA | 100 | 1 | 1080p | 743 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 325 ms |
| HT Spor | 100 | 6 | 1080p | 321 ms |
| TJK TV | 100 | 1 | 1080p | 578 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 439 ms |
| TOP BARÇA SPAIN | 100 | 1 | 1080p | 208 ms |
| İDMAN TV | 100 | 3 | 1080p | 147 ms |
| Halk TV | 100 | 6 | 1080p | 635 ms |
| Sözcü TV | 100 | 2 | 1080p | 664 ms |
| CNN Türk | 100 | 4 | 1080p | 169 ms |
| NTV | 100 | 6 | 1080p | 937 ms |
| TV100 | 100 | 6 | 1080p | 631 ms |

## En verimli kaynaklar

- 171 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 116 sağlam · `official:https://www.bloomberght.com/tv`
- 95 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 73 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 59 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 55 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 55 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`

## Ölü/engelli nedenleri

- http 403: 409
- http 404: 164
- connect: 151
- timeout: 134
- suspect panel server header: 73
- variant http 403: 57
- radio: 43
- not media: 36
- http 502: 29
- vod: 8
- segment http 403: 4
- variant: 3

_iptv-org ile zenginleştirilen kanal: 186_
