# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 12-12-2026 09:07 (TSİ) · **Test bölgesi:** github · **Süre:** 17 dk 18 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **721** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 311 |
| tr.m3u otomatik bölüm kaydı | 1032 |
| Test edilen adres | 5107 (derin/FFprobe: 500) |
| Sonuç | ✅ 1958 sağlam · ⚠️ 148 kararsız · 🚫 867 engelli · ❌ 2134 ölü |
| Karantinada (bu tur atlandı) | 5325 |
| Kaynak listesi | 1005/1032 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10376 (367) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 156 · 145 aday |
| Türk listesi sayılan kaynak | 473 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 68862, paid: 6085, banned: 94884, foreign: 61981 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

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

- **TR-DİĞER:** 220
- **TR-YEREL:** 136
- **TR-HABER:** 87
- **TR-MÜZİK:** 82
- **TR-ULUSAL:** 65
- **TR-BELGESEL:** 37
- **TR-SPOR:** 33
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 5
- **TR-DİZİ:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 315 ms |
| Show Türk | 100 | 6 | 1080p | 155 ms |
| NOW TV | 100 | 6 | 1080p | 290 ms |
| TV8 | 100 | 6 | 1080p | 112 ms |
| Kanal 7 | 100 | 5 | 1080p | 121 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 214 ms |
| 360 | 100 | 6 | 1080p | 234 ms |
| TV4 | 100 | 5 | 1080p | 342 ms |
| GZT TV | 100 | 3 | 1080p | 381 ms |
| Akit TV | 100 | 3 | 1080p | 144 ms |
| Bi Kanal | 100 | 5 | 1080p | 698 ms |
| TYT Türk | 100 | 4 | 1080p | 104 ms |
| Kanal 1 | 100 | 2 | 1080p | 142 ms |
| Ton TV | 100 | 5 | 1080p | 407 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 606 ms |
| TRT Arabi | 100 | 6 | 1080p | 197 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 151 ms |
| HT Spor | 100 | 6 | 1080p | 164 ms |
| Trace Sport Stars | 100 | 2 | 1080p | 325 ms |
| Red Bull TV | 100 | 2 | 1080p | 410 ms |

## En verimli kaynaklar

- 241 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 111 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 63 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 53 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 48 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 47 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 37 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 34 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 34 sağlam · `https://raw.githubusercontent.com/MediaVizo/Premium1/HEAD/Giri%C5%9F%20Paketi.m3u8`
- 33 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`

## Ölü/engelli nedenleri

- http 404: 830
- connect: 655
- http 403: 568
- timeout: 382
- http 401: 238
- not media: 55
- vod: 41
- http 400: 25
- segment http 403: 22
- variant http 404: 21
- variant http 403: 21
- http 421: 20

_iptv-org ile zenginleştirilen kanal: 186_
