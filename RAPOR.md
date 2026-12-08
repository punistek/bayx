# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 08-12-2026 05:08 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 57 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **647** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 293 |
| tr.m3u otomatik bölüm kaydı | 940 |
| Test edilen adres | 2576 (derin/FFprobe: 500) |
| Sonuç | ✅ 1906 sağlam · ⚠️ 38 kararsız · 🚫 229 engelli · ❌ 403 ölü |
| Karantinada (bu tur atlandı) | 2661 |
| Kaynak listesi | 486/510 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 5181 (769) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 148 · 150 aday |
| Türk listesi sayılan kaynak | 381 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 10721, paid: 3539, banned: 66376, foreign: 8673 |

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

- **TR-DİĞER:** 189
- **TR-YEREL:** 123
- **TR-HABER:** 79
- **TR-MÜZİK:** 70
- **TR-ULUSAL:** 62
- **TR-SPOR:** 36
- **TR-BELGESEL:** 34
- **TR-ÇOCUK:** 26
- **TR-DİNİ:** 17
- **TR-DİZİ:** 7
- **TR-SİNEMA:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT Türk | 100 | 6 | 1080p | 98 ms |
| Kanal D | 100 | 7 | 1080p | 146 ms |
| Show TV | 100 | 7 | 1080p | 295 ms |
| Show Türk | 100 | 6 | 1080p | 128 ms |
| NOW TV | 100 | 6 | 1080p | 495 ms |
| TV8 | 100 | 6 | 1080p | 293 ms |
| TV8,5 | 100 | 6 | 1080p | 332 ms |
| Kanal 7 | 100 | 5 | 1080p | 127 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 219 ms |
| 360 | 100 | 6 | 1080p | 180 ms |
| TV4 | 100 | 3 | 1080p | 382 ms |
| GZT TV | 100 | 4 | 1080p | 368 ms |
| Akit TV | 100 | 2 | 1080p | 179 ms |
| Meltem TV | 100 | 6 | 1080p | 170 ms |
| Bi Kanal | 100 | 5 | 1080p | 213 ms |
| TYT Türk | 100 | 3 | 1080p | 309 ms |
| Kanal 1 | 100 | 2 | 1080p | 340 ms |
| TRT Arabi | 100 | 6 | 1080p | 253 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 373 ms |
| HT Spor | 100 | 6 | 1080p | 244 ms |

## En verimli kaynaklar

- 251 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 95 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 94 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 51 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 41 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 33 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 31 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 31 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/adicoes/2026-11-15_03-30-19_UTC_run-43672643963/Tv.m3u8`
- 29 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%202.m3u`

## Ölü/engelli nedenleri

- connect: 250
- http 403: 188
- http 404: 64
- timeout: 24
- segment http 401: 17
- variant http 403: 15
- not media: 13
- http 503: 11
- http 530: 10
- http 521: 6
- http 401: 6
- too little data: 6

_iptv-org ile zenginleştirilen kanal: 186_
