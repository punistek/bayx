# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 21-12-2026 00:49 (TSİ) · **Test bölgesi:** github · **Süre:** 17 dk 58 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **714** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 313 |
| tr.m3u otomatik bölüm kaydı | 1027 |
| Test edilen adres | 3878 (derin/FFprobe: 500) |
| Sonuç | ✅ 2209 sağlam · ⚠️ 137 kararsız · 🚫 394 engelli · ❌ 1138 ölü |
| Karantinada (bu tur atlandı) | 6504 |
| Kaynak listesi | 925/952 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10326 (430) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 145 aday |
| Türk listesi sayılan kaynak | 473 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 66988, paid: 6439, banned: 96622, foreign: 60253 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **24**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **9** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ✅ 1/1 adres sağlam |
| TRT Haber | sabit | ✅ 1/1 adres sağlam |
| TRT Kurdî | sabit | ✅ 1/1 adres sağlam |
| TRT Müzik | sabit | ✅ 1/1 adres sağlam |
| TRT Spor | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Spor Yıldız | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Türk | sabit | ✅ 1/1 adres sağlam |
| TRT World | sabit | ✅ 1/1 adres sağlam |
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 216
- **TR-YEREL:** 132
- **TR-HABER:** 79
- **TR-MÜZİK:** 77
- **TR-ULUSAL:** 67
- **TR-SPOR:** 40
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 593 ms |
| Show TV | 100 | 7 | 1080p | 300 ms |
| Show Türk | 100 | 6 | 1080p | 262 ms |
| NOW TV | 100 | 6 | 1080p | 268 ms |
| TV8 | 100 | 6 | 1080p | 164 ms |
| Kanal 7 | 100 | 5 | 1080p | 107 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 217 ms |
| Teve2 | 100 | 7 | 1080p | 162 ms |
| 360 | 100 | 5 | 1080p | 215 ms |
| Beyaz TV | 100 | 6 | 1080p | 172 ms |
| TV4 | 100 | 6 | 1080p | 71 ms |
| GZT TV | 100 | 3 | 1080p | 409 ms |
| Akit TV | 100 | 2 | 1080p | 154 ms |
| Bi Kanal | 100 | 4 | 1080p | 615 ms |
| TYT Türk | 100 | 3 | 1080p | 98 ms |
| TGRT EU | 100 | 6 | 1080p | 479 ms |
| Kanal 1 | 100 | 2 | 1080p | 250 ms |
| Ton TV | 100 | 6 | 1080p | 398 ms |
| ATV ALANYA | 100 | 4 | 1080p | 438 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 429 ms |

## En verimli kaynaklar

- 189 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 95 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 70 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/gcyildiz50-source/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 58 sağlam · `official:https://www.bloomberght.com/tv`
- 57 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- connect: 381
- timeout: 324
- http 403: 321
- http 404: 188
- http 503: 82
- http 401: 58
- vod: 39
- not media: 23
- variant http 404: 16
- http 500: 16
- http 400: 12
- http 504: 12

_iptv-org ile zenginleştirilen kanal: 186_
