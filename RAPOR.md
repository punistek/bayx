# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 23-12-2026 09:05 (TSİ) · **Test bölgesi:** github · **Süre:** 11 dk 22 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **699** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 304 |
| tr.m3u otomatik bölüm kaydı | 1003 |
| Test edilen adres | 2597 (derin/FFprobe: 500) |
| Sonuç | ✅ 2347 sağlam · ⚠️ 55 kararsız · 🚫 59 engelli · ❌ 136 ölü |
| Karantinada (bu tur atlandı) | 3539 |
| Kaynak listesi | 495/520 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6080 (840) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 151 aday |
| Türk listesi sayılan kaynak | 397 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 9193, paid: 3712, banned: 66292, foreign: 8984 |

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
| TRT 1 | sabit | ✅ 2/2 adres sağlam |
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

- **TR-DİĞER:** 199
- **TR-YEREL:** 134
- **TR-HABER:** 81
- **TR-MÜZİK:** 74
- **TR-ULUSAL:** 66
- **TR-SPOR:** 44
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 17
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 67 ms |
| NOW TV | 100 | 6 | 1080p | 280 ms |
| TV8 | 100 | 6 | 1080p | 45 ms |
| Kanal 7 | 100 | 6 | 1080p | 104 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 168 ms |
| 360 | 100 | 6 | 1080p | 121 ms |
| TV4 | 100 | 6 | 1080p | 3 ms |
| GZT TV | 100 | 3 | 1080p | 328 ms |
| Akit TV | 100 | 4 | 1080p | 92 ms |
| Bi Kanal | 100 | 4 | 1080p | 391 ms |
| TYT Türk | 100 | 3 | 1080p | 66 ms |
| Show Max | 100 | 6 | 1080p | 57 ms |
| Kanal 1 | 100 | 2 | 1080p | 117 ms |
| tabii TV | 100 | 6 | 1080p | 371 ms |
| Ton TV | 100 | 6 | 1080p | 283 ms |
| NDR | 100 | 1 | 1080p | 684 ms |
| TRT ARABIA | 100 | 1 | 1080p | 475 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 88 ms |
| TRT Spor | 100 | 4 | 1080p | 288 ms |
| HT Spor | 100 | 6 | 1080p | 328 ms |

## En verimli kaynaklar

- 189 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 143 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 75 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 70 sağlam · `official:https://www.bloomberght.com/tv`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 55 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 404: 54
- http 403: 54
- timeout: 40
- segment http 404: 19
- http 502: 8
- segment http 401: 4
- variant: 4
- variant http 404: 3
- ffprobe: 3
- connect: 3
- vod: 1
- not media: 1

_iptv-org ile zenginleştirilen kanal: 186_
