# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 19-12-2026 01:07 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 9 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **716** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 322 |
| tr.m3u otomatik bölüm kaydı | 1038 |
| Test edilen adres | 2733 (derin/FFprobe: 500) |
| Sonuç | ✅ 2273 sağlam · ⚠️ 55 kararsız · 🚫 247 engelli · ❌ 158 ölü |
| Karantinada (bu tur atlandı) | 3609 |
| Kaynak listesi | 589/616 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6286 (734) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 169 · 155 aday |
| Türk listesi sayılan kaynak | 404 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9623, paid: 3881, banned: 66775, foreign: 18840 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **19**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **11** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
- **TR-YEREL:** 139
- **TR-HABER:** 80
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 65
- **TR-SPOR:** 42
- **TR-BELGESEL:** 40
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 141 ms |
| Show TV | 100 | 7 | 1080p | 848 ms |
| Show Türk | 100 | 6 | 1080p | 135 ms |
| NOW TV | 100 | 6 | 1080p | 357 ms |
| TV8 | 100 | 6 | 1080p | 139 ms |
| TV8,5 | 100 | 6 | 1080p | 762 ms |
| Kanal 7 | 100 | 6 | 1080p | 106 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 202 ms |
| Teve2 | 100 | 7 | 1080p | 137 ms |
| 360 | 100 | 6 | 1080p | 308 ms |
| TV4 | 100 | 6 | 1080p | 52 ms |
| GZT TV | 100 | 3 | 1080p | 428 ms |
| Akit TV | 100 | 3 | 1080p | 164 ms |
| Bi Kanal | 100 | 4 | 1080p | 154 ms |
| TYT Türk | 100 | 3 | 1080p | 301 ms |
| TGRT EU | 100 | 7 | 1080p | 495 ms |
| Kanal 1 | 100 | 2 | 1080p | 326 ms |
| ATV ALANYA | 100 | 3 | 1080p | 444 ms |
| TRT ARABIA | 100 | 1 | 1080p | 673 ms |
| TRT Arabi | 100 | 6 | 1080p | 371 ms |

## En verimli kaynaklar

- 254 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 109 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 73 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 61 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `official:https://www.bloomberght.com/tv`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 38 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 236
- http 404: 63
- connect: 42
- timeout: 25
- segment http 401: 6
- segment http 404: 5
- segment not media: 5
- http 502: 4
- vod: 4
- ffprobe: 3
- segment http 403: 3
- variant http 404: 2

_iptv-org ile zenginleştirilen kanal: 186_
