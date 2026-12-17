# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 17-12-2026 08:56 (TSİ) · **Test bölgesi:** github · **Süre:** 10 dk 56 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **748** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 317 |
| tr.m3u otomatik bölüm kaydı | 1065 |
| Test edilen adres | 2853 (derin/FFprobe: 500) |
| Sonuç | ✅ 2303 sağlam · ⚠️ 91 kararsız · 🚫 304 engelli · ❌ 155 ölü |
| Karantinada (bu tur atlandı) | 3248 |
| Kaynak listesi | 501/525 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6045 (825) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 159 · 148 aday |
| Türk listesi sayılan kaynak | 409 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9083, paid: 3486, banned: 66355, foreign: 8368 |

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
| TRT 1 | sabit | ✅ 1/2 adres sağlam |
| TRT 2 | sabit | ✅ 1/1 adres sağlam |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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
- **TR-YEREL:** 152
- **TR-HABER:** 87
- **TR-MÜZİK:** 85
- **TR-ULUSAL:** 69
- **TR-SPOR:** 41
- **TR-BELGESEL:** 40
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 20
- **TR-DİZİ:** 6
- **TR-SİNEMA:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 69 ms |
| NOW TV | 100 | 6 | 1080p | 92 ms |
| TV8 | 100 | 6 | 1080p | 55 ms |
| TV8,5 | 100 | 6 | 1080p | 510 ms |
| Kanal 7 | 100 | 6 | 1080p | 79 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 162 ms |
| 360 | 100 | 6 | 1080p | 164 ms |
| TV4 | 100 | 6 | 1080p | 31 ms |
| GZT TV | 100 | 3 | 1080p | 268 ms |
| Akit TV | 100 | 4 | 1080p | 92 ms |
| Bi Kanal | 100 | 4 | 1080p | 464 ms |
| TYT Türk | 100 | 3 | 1080p | 77 ms |
| Show Max | 100 | 6 | 1080p | 316 ms |
| TGRT EU | 100 | 6 | 1080p | 327 ms |
| Kanal 1 | 100 | 2 | 1080p | 235 ms |
| tabii TV | 100 | 6 | 1080p | 716 ms |
| Ton TV | 100 | 6 | 1080p | 288 ms |
| NDR | 100 | 1 | 1080p | 812 ms |
| TRT ARABIA | 100 | 1 | 1080p | 294 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 104 ms |

## En verimli kaynaklar

- 261 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 154 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 103 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 78 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 68 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 43 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 39 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 278
- timeout: 102
- http 502: 35
- segment http 403: 16
- http 401: 9
- http 404: 5
- ffprobe: 4
- segment http 404: 3
- variant: 2
- variant http 404: 1
- segment http 401: 1
- vod: 1

_iptv-org ile zenginleştirilen kanal: 186_
