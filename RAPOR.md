# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 07-12-2026 15:11 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 31 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **630** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 282 |
| tr.m3u otomatik bölüm kaydı | 912 |
| Test edilen adres | 3119 (derin/FFprobe: 500) |
| Sonuç | ✅ 1814 sağlam · ⚠️ 53 kararsız · 🚫 669 engelli · ❌ 583 ölü |
| Karantinada (bu tur atlandı) | 5223 |
| Kaynak listesi | 635/660 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8286 (595) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 146 · 146 aday |
| Türk listesi sayılan kaynak | 443 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 44146, paid: 4385, banned: 77517, foreign: 18433 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **7** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 185
- **TR-YEREL:** 119
- **TR-HABER:** 78
- **TR-MÜZİK:** 68
- **TR-ULUSAL:** 61
- **TR-BELGESEL:** 35
- **TR-SPOR:** 32
- **TR-ÇOCUK:** 24
- **TR-DİNİ:** 17
- **TR-DİZİ:** 7
- **TR-SİNEMA:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 230 ms |
| Show TV | 100 | 7 | 1080p | 301 ms |
| Show Türk | 100 | 6 | 1080p | 97 ms |
| NOW TV | 100 | 6 | 1080p | 248 ms |
| TV8 | 100 | 6 | 1080p | 329 ms |
| Kanal 7 | 100 | 5 | 1080p | 475 ms |
| Kanal 7 Avrupa | 100 | 5 | 1080p | 201 ms |
| 360 | 100 | 6 | 1080p | 135 ms |
| TV4 | 100 | 3 | 1080p | 461 ms |
| GZT TV | 100 | 3 | 1080p | 417 ms |
| Akit TV | 100 | 2 | 1080p | 172 ms |
| Meltem TV | 100 | 6 | 1080p | 177 ms |
| Bi Kanal | 100 | 5 | 1080p | 260 ms |
| TYT Türk | 100 | 3 | 1080p | 183 ms |
| Show Max | 100 | 6 | 1080p | 600 ms |
| Kanal 1 | 100 | 2 | 1080p | 254 ms |
| Ton TV | 100 | 5 | 1080p | 407 ms |
| TRT ARABIA | 100 | 1 | 1080p | 896 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 145 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 112 ms |

## En verimli kaynaklar

- 224 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 94 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 53 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 36 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 33 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 32 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 31 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/adicoes/2026-11-15_03-30-19_UTC_run-43672643963/Tv.m3u8`
- 29 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%202.m3u`

## Ölü/engelli nedenleri

- http 403: 457
- connect: 252
- http 401: 179
- http 404: 125
- timeout: 81
- empty playlist: 21
- not media: 19
- http 503: 19
- variant http 403: 17
- segment http 401: 13
- http 530: 10
- too little data: 10

_iptv-org ile zenginleştirilen kanal: 186_
