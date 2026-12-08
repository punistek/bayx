# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 08-12-2026 21:25 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 11 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **640** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 295 |
| tr.m3u otomatik bölüm kaydı | 935 |
| Test edilen adres | 2828 (derin/FFprobe: 500) |
| Sonuç | ✅ 1861 sağlam · ⚠️ 53 kararsız · 🚫 293 engelli · ❌ 621 ölü |
| Karantinada (bu tur atlandı) | 2328 |
| Kaynak listesi | 484/506 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 5100 (772) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 153 · 149 aday |
| Türk listesi sayılan kaynak | 379 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 10604, paid: 3324, banned: 66049, foreign: 8381 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 186
- **TR-YEREL:** 124
- **TR-HABER:** 80
- **TR-MÜZİK:** 70
- **TR-ULUSAL:** 59
- **TR-SPOR:** 35
- **TR-BELGESEL:** 34
- **TR-ÇOCUK:** 26
- **TR-DİNİ:** 17
- **TR-DİZİ:** 5
- **TR-SİNEMA:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 164 ms |
| Show Türk | 100 | 6 | 1080p | 65 ms |
| NOW TV | 100 | 6 | 1080p | 264 ms |
| TV8 | 100 | 6 | 1080p | 76 ms |
| TV8,5 | 100 | 4 | 1080p | 296 ms |
| Kanal 7 | 100 | 5 | 1080p | 84 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 179 ms |
| 360 | 100 | 6 | 1080p | 93 ms |
| TV4 | 100 | 3 | 1080p | 205 ms |
| GZT TV | 100 | 4 | 1080p | 236 ms |
| Akit TV | 100 | 2 | 1080p | 173 ms |
| Meltem TV | 100 | 6 | 1080p | 136 ms |
| Bi Kanal | 100 | 5 | 1080p | 202 ms |
| TYT Türk | 100 | 3 | 1080p | 78 ms |
| Kanal 1 | 100 | 2 | 1080p | 186 ms |
| Ton TV | 100 | 5 | 1080p | 276 ms |
| AZAD TV | 100 | 1 | 1080p | 836 ms |
| NDR | 100 | 1 | 1080p | 831 ms |
| TRT ARABIA | 100 | 1 | 1080p | 533 ms |
| TRT Arabi | 100 | 6 | 1080p | 157 ms |

## En verimli kaynaklar

- 243 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 55 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 36 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 32 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 30 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/adicoes/2026-11-15_03-30-19_UTC_run-43672643963/Tv.m3u8`
- 28 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- connect: 342
- http 403: 243
- http 404: 126
- timeout: 44
- not media: 33
- segment http 401: 22
- variant http 403: 19
- http 530: 13
- http 503: 7
- http 521: 6
- http 429: 6
- http 502: 6

_iptv-org ile zenginleştirilen kanal: 186_
