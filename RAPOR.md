# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 18-12-2026 15:47 (TSİ) · **Test bölgesi:** github · **Süre:** 11 dk 53 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **718** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 325 |
| tr.m3u otomatik bölüm kaydı | 1043 |
| Test edilen adres | 3697 (derin/FFprobe: 500) |
| Sonuç | ✅ 2287 sağlam · ⚠️ 70 kararsız · 🚫 460 engelli · ❌ 880 ölü |
| Karantinada (bu tur atlandı) | 2506 |
| Kaynak listesi | 508/532 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6147 (824) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 169 · 152 aday |
| Türk listesi sayılan kaynak | 414 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9402, paid: 4073, banned: 66769, foreign: 9338 |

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

- **TR-DİĞER:** 208
- **TR-YEREL:** 140
- **TR-HABER:** 83
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 67
- **TR-SPOR:** 41
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 95 ms |
| Show TV | 100 | 7 | 1080p | 297 ms |
| Show Türk | 100 | 6 | 1080p | 369 ms |
| NOW TV | 100 | 6 | 1080p | 338 ms |
| TV8 | 100 | 6 | 1080p | 19 ms |
| TV8,5 | 100 | 6 | 1080p | 510 ms |
| Kanal 7 | 100 | 6 | 1080p | 44 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 543 ms |
| Teve2 | 100 | 7 | 1080p | 102 ms |
| 360 | 100 | 6 | 1080p | 191 ms |
| Beyaz TV | 100 | 6 | 1080p | 398 ms |
| TV4 | 100 | 6 | 1080p | 6 ms |
| GZT TV | 100 | 3 | 1080p | 218 ms |
| Akit TV | 100 | 4 | 1080p | 84 ms |
| Bi Kanal | 100 | 4 | 1080p | 421 ms |
| TYT Türk | 100 | 3 | 1080p | 58 ms |
| Show Max | 100 | 6 | 1080p | 453 ms |
| TGRT EU | 100 | 7 | 1080p | 146 ms |
| Kanal 1 | 100 | 2 | 1080p | 196 ms |
| tabii TV | 100 | 6 | 1080p | 375 ms |

## En verimli kaynaklar

- 254 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 113 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 101 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 94 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 49 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 40 sağlam · `official:https://www.bloomberght.com/tv`

## Ölü/engelli nedenleri

- http 403: 442
- http 404: 350
- connect: 241
- timeout: 132
- http 421: 26
- not media: 26
- vod: 18
- http 500: 18
- http 502: 13
- segment http 401: 12
- http 530: 9
- variant http 404: 8

_iptv-org ile zenginleştirilen kanal: 186_
