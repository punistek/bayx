# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 10-12-2026 17:37 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 7 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **674** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 291 |
| tr.m3u otomatik bölüm kaydı | 965 |
| Test edilen adres | 4204 (derin/FFprobe: 500) |
| Sonuç | ✅ 1900 sağlam · ⚠️ 50 kararsız · 🚫 590 engelli · ❌ 1664 ölü |
| Karantinada (bu tur atlandı) | 4573 |
| Kaynak listesi | 961/989 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8721 (450) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 153 · 146 aday |
| Türk listesi sayılan kaynak | 400 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 56766, paid: 6578, banned: 95236, foreign: 66422 |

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 208
- **TR-YEREL:** 126
- **TR-HABER:** 82
- **TR-MÜZİK:** 73
- **TR-ULUSAL:** 58
- **TR-SPOR:** 37
- **TR-BELGESEL:** 34
- **TR-ÇOCUK:** 27
- **TR-DİNİ:** 19
- **TR-DİZİ:** 6
- **TR-SİNEMA:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 180 ms |
| NOW TV | 100 | 6 | 1080p | 200 ms |
| TV8 | 100 | 6 | 1080p | 40 ms |
| Kanal 7 | 100 | 5 | 1080p | 69 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 159 ms |
| 360 | 100 | 6 | 1080p | 196 ms |
| TV4 | 100 | 4 | 1080p | 161 ms |
| GZT TV | 100 | 3 | 1080p | 291 ms |
| Akit TV | 100 | 2 | 1080p | 95 ms |
| Meltem TV | 100 | 6 | 1080p | 127 ms |
| Bi Kanal | 100 | 5 | 1080p | 189 ms |
| TYT Türk | 100 | 3 | 1080p | 74 ms |
| Kanal 1 | 100 | 2 | 1080p | 292 ms |
| tabii TV | 100 | 6 | 1080p | 798 ms |
| Ton TV | 100 | 5 | 1080p | 292 ms |
| TRT ARABIA | 100 | 1 | 1080p | 672 ms |
| TRT Arabi | 100 | 6 | 1080p | 134 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 73 ms |
| HT Spor | 100 | 6 | 1080p | 878 ms |
| Trace Sport Stars | 100 | 2 | 1080p | 168 ms |

## En verimli kaynaklar

- 243 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 50 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 45 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 37 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 35 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 31 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/adicoes/2026-11-15_03-30-19_UTC_run-43672643963/Tv.m3u8`
- 29 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 541
- connect: 468
- http 404: 390
- timeout: 253
- radio: 229
- not media: 89
- http 520: 48
- segment not media: 23
- segment http 401: 21
- http 503: 19
- http 421: 17
- vod: 17

_iptv-org ile zenginleştirilen kanal: 186_
