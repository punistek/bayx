# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 09-12-2026 06:56 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 15 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **619** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 292 |
| tr.m3u otomatik bölüm kaydı | 911 |
| Test edilen adres | 2353 (derin/FFprobe: 500) |
| Sonuç | ✅ 1855 sağlam · ⚠️ 44 kararsız · 🚫 166 engelli · ❌ 288 ölü |
| Karantinada (bu tur atlandı) | 2777 |
| Kaynak listesi | 476/500 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 5074 (776) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 153 · 149 aday |
| Türk listesi sayılan kaynak | 376 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 10651, paid: 3288, banned: 65941, foreign: 8171 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **10** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ❌ adres bulundu ama yayın açılmadı (http 401) |
| Bloomberg HT | tarayıcı | ✅ 2/2 adres sağlam |
| CNN Türk | sayfa | ❌ adres bulundu ama yayın açılmadı (http 403) |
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
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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

- **TR-DİĞER:** 182
- **TR-YEREL:** 115
- **TR-HABER:** 77
- **TR-MÜZİK:** 65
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
| TRT Türk | 100 | 6 | 1080p | 319 ms |
| ATV | 100 | 6 | 1080p | 179 ms |
| Show TV | 100 | 7 | 1080p | 359 ms |
| Show Türk | 100 | 6 | 1080p | 122 ms |
| NOW TV | 100 | 6 | 1080p | 501 ms |
| TV8 | 100 | 6 | 1080p | 105 ms |
| TV8,5 | 100 | 5 | 1080p | 353 ms |
| Kanal 7 | 100 | 5 | 1080p | 134 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 217 ms |
| 360 | 100 | 6 | 1080p | 188 ms |
| TV4 | 100 | 3 | 1080p | 359 ms |
| GZT TV | 100 | 4 | 1080p | 378 ms |
| Akit TV | 100 | 2 | 1080p | 181 ms |
| Meltem TV | 100 | 6 | 1080p | 193 ms |
| Bi Kanal | 100 | 5 | 1080p | 249 ms |
| TYT Türk | 100 | 3 | 1080p | 128 ms |
| Kanal 1 | 100 | 2 | 1080p | 188 ms |
| Ton TV | 100 | 5 | 1080p | 352 ms |
| AZAD TV | 100 | 1 | 1080p | 922 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 174 ms |

## En verimli kaynaklar

- 248 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 86 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 82 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 36 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 34 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 33 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 32 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 31 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/adicoes/2026-11-15_03-30-19_UTC_run-43672643963/Tv.m3u8`
- 29 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 28 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- connect: 134
- http 403: 125
- http 404: 88
- timeout: 18
- variant http 403: 14
- segment http 403: 13
- http 503: 13
- segment http 401: 8
- not media: 6
- http 401: 6
- too little data: 6
- ffprobe: 5

_iptv-org ile zenginleştirilen kanal: 186_
