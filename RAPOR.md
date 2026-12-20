# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 20-12-2026 08:07 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 32 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **712** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 317 |
| tr.m3u otomatik bölüm kaydı | 1029 |
| Test edilen adres | 4368 (derin/FFprobe: 500) |
| Sonuç | ✅ 2290 sağlam · ⚠️ 58 kararsız · 🚫 610 engelli · ❌ 1410 ölü |
| Karantinada (bu tur atlandı) | 4718 |
| Kaynak listesi | 730/755 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9030 (691) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 147 aday |
| Türk listesi sayılan kaynak | 466 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 43140, paid: 5635, banned: 90734, foreign: 27204 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **11** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ❌ adres bulundu ama yayın açılmadı (http 401) |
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
| TRT 2 | sabit | ✅ 1/1 adres sağlam |
| TRT 3 | sabit | ❌ adres bulundu ama yayın açılmadı (connect) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ✅ 1/1 adres sağlam |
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

- **TR-DİĞER:** 206
- **TR-YEREL:** 135
- **TR-HABER:** 83
- **TR-MÜZİK:** 74
- **TR-ULUSAL:** 69
- **TR-SPOR:** 40
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 21
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 123 ms |
| Show TV | 100 | 7 | 1080p | 139 ms |
| Show Türk | 100 | 6 | 1080p | 72 ms |
| NOW TV | 100 | 6 | 1080p | 76 ms |
| TV8 | 100 | 6 | 1080p | 120 ms |
| Kanal 7 | 100 | 6 | 1080p | 77 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 184 ms |
| Teve2 | 100 | 7 | 1080p | 119 ms |
| 360 | 100 | 5 | 1080p | 194 ms |
| Beyaz TV | 100 | 7 | 1080p | 117 ms |
| TV4 | 100 | 6 | 1080p | 34 ms |
| GZT TV | 100 | 3 | 1080p | 287 ms |
| Akit TV | 100 | 3 | 1080p | 161 ms |
| Bi Kanal | 100 | 4 | 1080p | 511 ms |
| TYT Türk | 100 | 3 | 1080p | 149 ms |
| TGRT EU | 100 | 6 | 1080p | 223 ms |
| Kanal 1 | 100 | 1 | 1080p | 140 ms |
| Ton TV | 100 | 6 | 1080p | 292 ms |
| ATV ALANYA | 100 | 4 | 1080p | 340 ms |
| TRT ARABIA | 100 | 1 | 1080p | 443 ms |

## En verimli kaynaklar

- 244 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 107 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 96 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 69 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 60 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `official:https://www.bloomberght.com/tv`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 34 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`

## Ölü/engelli nedenleri

- http 403: 578
- connect: 537
- http 404: 353
- timeout: 190
- radio: 145
- http 520: 48
- not media: 35
- segment http 403: 18
- http 400: 17
- http 502: 12
- http 421: 12
- http 500: 12

_iptv-org ile zenginleştirilen kanal: 186_
