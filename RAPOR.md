# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 10-12-2026 00:01 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 22 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **655** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 294 |
| tr.m3u otomatik bölüm kaydı | 949 |
| Test edilen adres | 4649 (derin/FFprobe: 500) |
| Sonuç | ✅ 1865 sağlam · ⚠️ 61 kararsız · 🚫 309 engelli · ❌ 2414 ölü |
| Karantinada (bu tur atlandı) | 2461 |
| Kaynak listesi | 718/744 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7054 (612) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 153 · 150 aday |
| Türk listesi sayılan kaynak | 374 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 12116, paid: 4678, banned: 84353, foreign: 35053 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **8** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 201
- **TR-YEREL:** 122
- **TR-HABER:** 80
- **TR-MÜZİK:** 67
- **TR-ULUSAL:** 57
- **TR-SPOR:** 36
- **TR-BELGESEL:** 35
- **TR-ÇOCUK:** 28
- **TR-DİNİ:** 19
- **TR-DİZİ:** 6
- **TR-SİNEMA:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 123 ms |
| Show Türk | 100 | 6 | 1080p | 109 ms |
| NOW TV | 100 | 6 | 1080p | 140 ms |
| TV8 | 100 | 6 | 1080p | 73 ms |
| Kanal 7 | 100 | 5 | 1080p | 87 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 191 ms |
| 360 | 100 | 6 | 1080p | 215 ms |
| TV4 | 100 | 4 | 1080p | 353 ms |
| GZT TV | 100 | 4 | 1080p | 267 ms |
| Akit TV | 100 | 2 | 1080p | 188 ms |
| Meltem TV | 100 | 6 | 1080p | 145 ms |
| Bi Kanal | 100 | 5 | 1080p | 120 ms |
| TYT Türk | 100 | 3 | 1080p | 91 ms |
| Kanal 1 | 100 | 2 | 1080p | 189 ms |
| Ton TV | 100 | 5 | 1080p | 336 ms |
| NDR | 100 | 1 | 1080p | 810 ms |
| TRT ARABIA | 100 | 1 | 1080p | 715 ms |
| TRT Arabi | 100 | 6 | 1080p | 208 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 195 ms |
| HT Spor | 100 | 6 | 1080p | 894 ms |

## En verimli kaynaklar

- 248 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 95 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 84 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 60 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 53 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 53 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 46 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 36 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 35 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 31 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/adicoes/2026-11-15_03-30-19_UTC_run-43672643963/Tv.m3u8`
- 29 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 404: 1747
- connect: 345
- http 403: 261
- timeout: 156
- not media: 32
- radio: 21
- variant http 403: 18
- http 503: 17
- variant http 404: 14
- segment http 401: 13
- http 500: 12
- segment http 403: 10

_iptv-org ile zenginleştirilen kanal: 186_
