# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 23-12-2026 02:14 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 32 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **716** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 308 |
| tr.m3u otomatik bölüm kaydı | 1024 |
| Test edilen adres | 3060 (derin/FFprobe: 500) |
| Sonuç | ✅ 2290 sağlam · ⚠️ 46 kararsız · 🚫 288 engelli · ❌ 436 ölü |
| Karantinada (bu tur atlandı) | 5498 |
| Kaynak listesi | 751/780 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8502 (599) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 148 aday |
| Türk listesi sayılan kaynak | 431 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 61617, paid: 5286, banned: 89052, foreign: 40729 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **21**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **10** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 211
- **TR-YEREL:** 133
- **TR-HABER:** 81
- **TR-MÜZİK:** 80
- **TR-ULUSAL:** 66
- **TR-SPOR:** 42
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 107 ms |
| NOW TV | 100 | 6 | 1080p | 217 ms |
| TV8 | 100 | 6 | 1080p | 118 ms |
| Kanal 7 | 100 | 6 | 1080p | 132 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 223 ms |
| 360 | 100 | 6 | 1080p | 319 ms |
| Beyaz TV | 100 | 7 | 1080p | 157 ms |
| TV4 | 100 | 6 | 1080p | 72 ms |
| GZT TV | 100 | 3 | 1080p | 398 ms |
| Akit TV | 100 | 4 | 1080p | 173 ms |
| Bi Kanal | 100 | 4 | 1080p | 646 ms |
| TYT Türk | 100 | 3 | 1080p | 180 ms |
| Show Max | 100 | 6 | 1080p | 136 ms |
| Kanal 1 | 100 | 2 | 1080p | 139 ms |
| tabii TV | 100 | 6 | 1080p | 613 ms |
| Ton TV | 100 | 6 | 1080p | 398 ms |
| ATV ALANYA | 100 | 4 | 1080p | 435 ms |
| TRT ARABIA | 100 | 1 | 1080p | 742 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 167 ms |
| TRT Spor | 100 | 4 | 1080p | 437 ms |

## En verimli kaynaklar

- 187 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 94 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 81 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 68 sağlam · `official:https://www.bloomberght.com/tv`
- 66 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 65 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 63 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 55 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 258
- connect: 111
- timeout: 89
- radio: 88
- http 404: 83
- http 401: 26
- segment http 404: 23
- http 502: 8
- variant http 501: 6
- http 503: 6
- ffprobe: 4
- not media: 4

_iptv-org ile zenginleştirilen kanal: 186_
