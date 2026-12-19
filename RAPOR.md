# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 20-12-2026 00:26 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 35 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **706** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 324 |
| tr.m3u otomatik bölüm kaydı | 1030 |
| Test edilen adres | 2649 (derin/FFprobe: 500) |
| Sonuç | ✅ 2228 sağlam · ⚠️ 74 kararsız · 🚫 263 engelli · ❌ 84 ölü |
| Karantinada (bu tur atlandı) | 3396 |
| Kaynak listesi | 493/519 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 5989 (865) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 148 aday |
| Türk listesi sayılan kaynak | 406 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9068, paid: 3692, banned: 70705, foreign: 9944 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **24**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **7** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT 1 | sabit | ✅ 1/2 adres sağlam |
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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 206
- **TR-YEREL:** 135
- **TR-HABER:** 81
- **TR-MÜZİK:** 79
- **TR-ULUSAL:** 64
- **TR-BELGESEL:** 39
- **TR-SPOR:** 38
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 146 ms |
| Show Türk | 100 | 6 | 1080p | 105 ms |
| NOW TV | 100 | 6 | 1080p | 269 ms |
| TV8 | 100 | 6 | 1080p | 141 ms |
| Kanal 7 | 100 | 5 | 1080p | 114 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 209 ms |
| 360 | 100 | 5 | 1080p | 246 ms |
| Beyaz TV | 100 | 6 | 1080p | 158 ms |
| TV4 | 100 | 6 | 1080p | 57 ms |
| GZT TV | 100 | 3 | 1080p | 452 ms |
| Akit TV | 100 | 3 | 1080p | 134 ms |
| Bi Kanal | 100 | 4 | 1080p | 596 ms |
| TYT Türk | 100 | 3 | 1080p | 267 ms |
| TGRT EU | 100 | 6 | 1080p | 203 ms |
| Kanal 1 | 100 | 2 | 1080p | 141 ms |
| Ton TV | 100 | 6 | 1080p | 330 ms |
| ATV ALANYA | 100 | 4 | 1080p | 429 ms |
| TRT ARABIA | 100 | 1 | 1080p | 352 ms |
| TRT Arabi | 100 | 6 | 1080p | 152 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 134 ms |

## En verimli kaynaklar

- 253 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 104 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 71 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 50 sağlam · `official:https://www.bloomberght.com/tv`
- 47 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 245
- http 404: 35
- timeout: 18
- segment http 403: 15
- ffprobe: 7
- http 429: 6
- segment not media: 5
- variant http 404: 4
- segment http 404: 4
- segment http 401: 3
- connect: 3
- not media: 1

_iptv-org ile zenginleştirilen kanal: 186_
