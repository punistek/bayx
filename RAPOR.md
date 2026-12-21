# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 21-12-2026 08:40 (TSİ) · **Test bölgesi:** github · **Süre:** 11 dk 58 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **717** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 315 |
| tr.m3u otomatik bölüm kaydı | 1032 |
| Test edilen adres | 2624 (derin/FFprobe: 500) |
| Sonuç | ✅ 2407 sağlam · ⚠️ 51 kararsız · 🚫 81 engelli · ❌ 85 ölü |
| Karantinada (bu tur atlandı) | 3698 |
| Kaynak listesi | 582/611 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6266 (737) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 153 aday |
| Türk listesi sayılan kaynak | 397 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9120, paid: 3875, banned: 66621, foreign: 17635 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **6** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 203
- **TR-YEREL:** 138
- **TR-HABER:** 81
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 72
- **TR-SPOR:** 44
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 118 ms |
| Kanal D | 100 | 7 | 1080p | 116 ms |
| Show Türk | 100 | 6 | 1080p | 400 ms |
| TV8 | 100 | 6 | 1080p | 73 ms |
| Kanal 7 | 100 | 6 | 1080p | 89 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 184 ms |
| Teve2 | 100 | 7 | 1080p | 114 ms |
| 360 | 100 | 6 | 1080p | 174 ms |
| Beyaz TV | 100 | 7 | 1080p | 127 ms |
| TV4 | 100 | 6 | 1080p | 44 ms |
| GZT TV | 100 | 3 | 1080p | 303 ms |
| Akit TV | 100 | 4 | 1080p | 204 ms |
| Bi Kanal | 100 | 4 | 1080p | 508 ms |
| TYT Türk | 100 | 3 | 1080p | 147 ms |
| Kanal 1 | 100 | 2 | 1080p | 192 ms |
| ATV ALANYA | 100 | 4 | 1080p | 321 ms |
| TRT ARABIA | 100 | 1 | 1080p | 469 ms |
| TRT Arabi | 100 | 6 | 1080p | 342 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 227 ms |
| TRT Spor | 100 | 4 | 1080p | 573 ms |

## En verimli kaynaklar

- 195 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 150 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 105 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 70 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 68 sağlam · `https://raw.githubusercontent.com/gcyildiz50-source/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 60 sağlam · `official:https://www.bloomberght.com/tv`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 55 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`

## Ölü/engelli nedenleri

- http 403: 72
- http 404: 44
- timeout: 21
- ffprobe: 6
- segment http 401: 5
- http 502: 5
- segment http 403: 4
- segment http 404: 4
- too little data: 3
- variant http 404: 1
- radio: 1

_iptv-org ile zenginleştirilen kanal: 186_
