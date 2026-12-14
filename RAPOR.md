# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 14-12-2026 11:01 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 40 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **743** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 331 |
| tr.m3u otomatik bölüm kaydı | 1074 |
| Test edilen adres | 4025 (derin/FFprobe: 500) |
| Sonuç | ✅ 2302 sağlam · ⚠️ 64 kararsız · 🚫 410 engelli · ❌ 1249 ölü |
| Karantinada (bu tur atlandı) | 3287 |
| Kaynak listesi | 623/646 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7256 (714) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 159 · 156 aday |
| Türk listesi sayılan kaynak | 392 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 11329, paid: 4195, banned: 81622, foreign: 33741 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **21**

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

- **TR-DİĞER:** 218
- **TR-YEREL:** 148
- **TR-HABER:** 88
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 66
- **TR-SPOR:** 44
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 35
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 26 ms |
| Show TV | 100 | 7 | 1080p | 161 ms |
| Show Türk | 100 | 6 | 1080p | 149 ms |
| TV8 | 100 | 6 | 1080p | 80 ms |
| Kanal 7 | 100 | 6 | 1080p | 116 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 218 ms |
| 360 | 100 | 6 | 1080p | 293 ms |
| TV4 | 100 | 6 | 1080p | 65 ms |
| GZT TV | 100 | 3 | 1080p | 396 ms |
| Akit TV | 100 | 5 | 1080p | 172 ms |
| Bi Kanal | 100 | 5 | 1080p | 616 ms |
| TYT Türk | 100 | 4 | 1080p | 118 ms |
| Show Max | 100 | 6 | 1080p | 304 ms |
| Kanal 1 | 100 | 2 | 1080p | 134 ms |
| Euro Star | 100 | 5 | 1080p | 480 ms |
| Ton TV | 100 | 6 | 1080p | 365 ms |
| NDR | 100 | 1 | 1080p | 930 ms |
| TRT ARABIA | 100 | 1 | 1440p | 678 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 140 ms |
| Trace Sport Stars | 100 | 3 | 1080p | 309 ms |

## En verimli kaynaklar

- 255 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 151 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 117 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 81 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 68 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 35 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 34 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`

## Ölü/engelli nedenleri

- http 404: 827
- http 403: 386
- connect: 137
- timeout: 135
- not media: 60
- variant http 403: 15
- variant: 15
- ffprobe: 11
- http 502: 11
- http 500: 10
- vod: 8
- http 503: 7

_iptv-org ile zenginleştirilen kanal: 186_
