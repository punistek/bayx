# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 19-12-2026 20:09 (TSİ) · **Test bölgesi:** github · **Süre:** 10 dk 46 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **705** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 312 |
| tr.m3u otomatik bölüm kaydı | 1017 |
| Test edilen adres | 2646 (derin/FFprobe: 500) |
| Sonuç | ✅ 2204 sağlam · ⚠️ 67 kararsız · 🚫 265 engelli · ❌ 110 ölü |
| Karantinada (bu tur atlandı) | 4702 |
| Kaynak listesi | 559/583 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7292 (748) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 150 aday |
| Türk listesi sayılan kaynak | 426 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9167, paid: 4062, banned: 75671, foreign: 21425 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **23**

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

- **TR-DİĞER:** 205
- **TR-YEREL:** 133
- **TR-HABER:** 82
- **TR-MÜZİK:** 77
- **TR-ULUSAL:** 66
- **TR-SPOR:** 39
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 100 ms |
| Show Türk | 100 | 6 | 1080p | 45 ms |
| NOW TV | 100 | 6 | 1080p | 270 ms |
| TV8 | 100 | 6 | 1080p | 99 ms |
| Kanal 7 | 100 | 6 | 1080p | 64 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 180 ms |
| 360 | 100 | 5 | 1080p | 101 ms |
| TV4 | 100 | 6 | 1080p | 2 ms |
| GZT TV | 100 | 3 | 1080p | 75 ms |
| Akit TV | 100 | 2 | 1080p | 100 ms |
| Bi Kanal | 100 | 4 | 1080p | 507 ms |
| TYT Türk | 100 | 3 | 1080p | 117 ms |
| TGRT EU | 100 | 7 | 1080p | 126 ms |
| Kanal 1 | 100 | 2 | 1080p | 109 ms |
| tabii TV | 100 | 6 | 1080p | 917 ms |
| Ton TV | 100 | 6 | 1080p | 244 ms |
| NDR | 100 | 1 | 1080p | 795 ms |
| TRT ARABIA | 100 | 1 | 1080p | 591 ms |
| TRT Arabi | 100 | 6 | 1080p | 361 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 71 ms |

## En verimli kaynaklar

- 250 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 118 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `official:https://www.bloomberght.com/tv`
- 47 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 37 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`

## Ölü/engelli nedenleri

- http 403: 232
- http 404: 52
- variant: 17
- variant http 403: 14
- segment http 401: 13
- timeout: 10
- variant http 404: 9
- http 401: 4
- http 502: 4
- connect: 4
- segment http 404: 3
- vod: 3

_iptv-org ile zenginleştirilen kanal: 186_
