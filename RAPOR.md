# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 20-12-2026 15:16 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 31 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **708** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 307 |
| tr.m3u otomatik bölüm kaydı | 1015 |
| Test edilen adres | 3204 (derin/FFprobe: 500) |
| Sonuç | ✅ 2279 sağlam · ⚠️ 55 kararsız · 🚫 508 engelli · ❌ 362 ölü |
| Karantinada (bu tur atlandı) | 5471 |
| Kaynak listesi | 897/927 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8619 (553) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 147 aday |
| Türk listesi sayılan kaynak | 410 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 55958, paid: 5772, banned: 90995, foreign: 54690 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **23**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **9** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 204
- **TR-YEREL:** 137
- **TR-HABER:** 80
- **TR-MÜZİK:** 77
- **TR-ULUSAL:** 69
- **TR-SPOR:** 41
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 114 ms |
| Show Türk | 100 | 6 | 1080p | 96 ms |
| NOW TV | 100 | 6 | 1080p | 300 ms |
| TV8 | 100 | 6 | 1080p | 130 ms |
| Kanal 7 | 100 | 6 | 1080p | 95 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 192 ms |
| Teve2 | 100 | 7 | 1080p | 165 ms |
| 360 | 100 | 6 | 1080p | 203 ms |
| Beyaz TV | 100 | 6 | 1080p | 125 ms |
| TV4 | 100 | 6 | 1080p | 30 ms |
| GZT TV | 100 | 3 | 1080p | 320 ms |
| Akit TV | 100 | 4 | 1080p | 114 ms |
| Bi Kanal | 100 | 4 | 1080p | 529 ms |
| TYT Türk | 100 | 3 | 1080p | 147 ms |
| TGRT EU | 100 | 6 | 1080p | 178 ms |
| Kanal 1 | 100 | 2 | 1080p | 141 ms |
| Ton TV | 100 | 6 | 1080p | 326 ms |
| ATV ALANYA | 100 | 4 | 1080p | 330 ms |
| TRT ARABIA | 100 | 1 | 1080p | 305 ms |
| TRT Arabi | 100 | 6 | 1080p | 439 ms |

## En verimli kaynaklar

- 190 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 103 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 73 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 70 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 62 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 54 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 54 sağlam · `official:https://www.bloomberght.com/tv`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 489
- timeout: 114
- http 404: 103
- connect: 89
- vod: 9
- segment not media: 7
- variant http 404: 6
- ffprobe: 6
- segment http 401: 6
- http 401: 6
- http 502: 5
- segment http 404: 4

_iptv-org ile zenginleştirilen kanal: 186_
