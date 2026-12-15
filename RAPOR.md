# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 15-12-2026 13:14 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 45 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **723** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 331 |
| tr.m3u otomatik bölüm kaydı | 1054 |
| Test edilen adres | 3217 (derin/FFprobe: 500) |
| Sonuç | ✅ 2295 sağlam · ⚠️ 61 kararsız · 🚫 490 engelli · ❌ 371 ölü |
| Karantinada (bu tur atlandı) | 2909 |
| Kaynak listesi | 506/528 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6070 (779) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 161 · 149 aday |
| Türk listesi sayılan kaynak | 402 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9932, paid: 3518, banned: 70922, foreign: 8500 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **23**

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

- **TR-DİĞER:** 211
- **TR-YEREL:** 143
- **TR-HABER:** 85
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 66
- **TR-SPOR:** 43
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 43 ms |
| Show TV | 100 | 7 | 1080p | 349 ms |
| Show Türk | 100 | 6 | 1080p | 282 ms |
| NOW TV | 100 | 6 | 1080p | 590 ms |
| TV8 | 100 | 6 | 1080p | 82 ms |
| TV8,5 | 100 | 6 | 1080p | 729 ms |
| Kanal 7 | 100 | 6 | 1080p | 242 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 212 ms |
| 360 | 100 | 6 | 1080p | 263 ms |
| TV4 | 100 | 6 | 1080p | 50 ms |
| GZT TV | 100 | 3 | 1080p | 330 ms |
| Akit TV | 100 | 4 | 1080p | 183 ms |
| Bi Kanal | 100 | 4 | 1080p | 592 ms |
| TYT Türk | 100 | 3 | 1080p | 107 ms |
| Kanal 1 | 100 | 2 | 1080p | 190 ms |
| Euro Star | 100 | 5 | 1080p | 414 ms |
| Ton TV | 100 | 6 | 1080p | 360 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 211 ms |
| A Spor | 100 | 6 | 1080p | 265 ms |
| TRT Spor | 100 | 6 | 1080p | 599 ms |

## En verimli kaynaklar

- 256 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 143 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 125 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 94 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 78 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 68 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 41 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 38 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 34 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 454
- connect: 179
- http 404: 57
- timeout: 54
- variant http 403: 16
- variant: 15
- not media: 11
- http 401: 11
- ffprobe: 10
- http 530: 10
- segment http 401: 8
- http 502: 7

_iptv-org ile zenginleştirilen kanal: 186_
