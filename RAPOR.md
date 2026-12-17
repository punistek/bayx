# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 18-12-2026 01:11 (TSİ) · **Test bölgesi:** github · **Süre:** 10 dk 49 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **724** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 316 |
| tr.m3u otomatik bölüm kaydı | 1040 |
| Test edilen adres | 3147 (derin/FFprobe: 500) |
| Sonuç | ✅ 2208 sağlam · ⚠️ 60 kararsız · 🚫 645 engelli · ❌ 234 ölü |
| Karantinada (bu tur atlandı) | 4068 |
| Kaynak listesi | 813/843 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7159 (592) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 169 · 154 aday |
| Türk listesi sayılan kaynak | 387 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 65582, paid: 4657, banned: 77323, foreign: 38411 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **17** kanal sağlam · **14** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ❌ adres bulundu ama yayın açılmadı (http 401) |
| Bloomberg HT | tarayıcı | ✅ 2/2 adres sağlam |
| CNN Türk | sayfa | ❌ adres bulundu ama yayın açılmadı (http 403) |
| Haber Global | — | ⚠️ sayfa açılmadı |
| Habertürk | sayfa | ✅ 1/1 adres sağlam |
| Halk TV | — | ⚠️ sayfa açılmadı |
| Kanal 7 | — | ⚠️ sayfa açılmadı |
| Kanal D | sayfa | ✅ 1/1 adres sağlam |
| NTV | sayfa | ✅ 2/2 adres sağlam |
| Show TV | sayfa | ✅ 1/1 adres sağlam |
| Star TV | sayfa | ✅ 2/2 adres sağlam |
| TGRT Haber | sayfa | ✅ 1/1 adres sağlam |
| TRT 1 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Haber | sabit | ✅ 1/1 adres sağlam |
| TRT Kurdî | sabit | ✅ 1/1 adres sağlam |
| TRT Müzik | sabit | ✅ 1/1 adres sağlam |
| TRT Spor | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Spor Yıldız | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Türk | sabit | ✅ 1/1 adres sağlam |
| TRT World | sabit | ✅ 1/1 adres sağlam |
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 209
- **TR-YEREL:** 142
- **TR-HABER:** 84
- **TR-MÜZİK:** 78
- **TR-ULUSAL:** 65
- **TR-SPOR:** 42
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 112 ms |
| Show TV | 100 | 7 | 1080p | 563 ms |
| Show Türk | 100 | 6 | 1080p | 496 ms |
| NOW TV | 100 | 6 | 1080p | 315 ms |
| TV8 | 100 | 6 | 1080p | 90 ms |
| TV8,5 | 100 | 6 | 1080p | 608 ms |
| Kanal 7 | 100 | 6 | 1080p | 146 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 183 ms |
| 360 | 100 | 6 | 1080p | 218 ms |
| Beyaz TV | 100 | 7 | 1080p | 130 ms |
| TV4 | 100 | 6 | 1080p | 49 ms |
| GZT TV | 100 | 3 | 1080p | 268 ms |
| Akit TV | 100 | 3 | 1080p | 131 ms |
| Bi Kanal | 100 | 4 | 1080p | 502 ms |
| TYT Türk | 100 | 3 | 1080p | 115 ms |
| Show Max | 100 | 6 | 1080p | 669 ms |
| TGRT EU | 100 | 6 | 1080p | 187 ms |
| Kanal 1 | 100 | 2 | 1080p | 151 ms |
| Ton TV | 100 | 6 | 1080p | 328 ms |
| ATV ALANYA | 100 | 3 | 1080p | 341 ms |

## En verimli kaynaklar

- 249 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 105 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 73 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 62 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 37 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 580
- not media: 48
- http 404: 46
- timeout: 40
- connect: 40
- segment http 401: 27
- segment http 403: 18
- http 401: 16
- http 421: 9
- http 502: 9
- vod: 7
- ffprobe: 6

_iptv-org ile zenginleştirilen kanal: 186_
