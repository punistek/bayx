# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 19-12-2026 08:15 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 18 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **759** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 326 |
| tr.m3u otomatik bölüm kaydı | 1085 |
| Test edilen adres | 5577 (derin/FFprobe: 500) |
| Sonuç | ✅ 2356 sağlam · ⚠️ 101 kararsız · 🚫 877 engelli · ❌ 2243 ölü |
| Karantinada (bu tur atlandı) | 5273 |
| Kaynak listesi | 937/965 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10794 (516) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 161 aday |
| Türk listesi sayılan kaynak | 464 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 11493, paid: 6338, banned: 91783, foreign: 52312 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **11** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Haber | sabit | ✅ 1/1 adres sağlam |
| TRT Kurdî | sabit | ✅ 1/1 adres sağlam |
| TRT Müzik | sabit | ✅ 1/1 adres sağlam |
| TRT Spor | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Spor Yıldız | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Türk | sabit | ✅ 1/1 adres sağlam |
| TRT World | sabit | ✅ 1/1 adres sağlam |
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 228
- **TR-YEREL:** 147
- **TR-HABER:** 88
- **TR-MÜZİK:** 76
- **TR-ULUSAL:** 72
- **TR-SPOR:** 42
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 21
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 489 ms |
| Show TV | 100 | 7 | 1080p | 143 ms |
| Show Türk | 100 | 6 | 1080p | 103 ms |
| NOW TV | 100 | 6 | 1080p | 330 ms |
| TV8 | 100 | 6 | 1080p | 129 ms |
| Kanal 7 | 100 | 6 | 1080p | 105 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 191 ms |
| Teve2 | 100 | 7 | 1080p | 120 ms |
| 360 | 100 | 6 | 1080p | 127 ms |
| Beyaz TV | 100 | 7 | 1080p | 128 ms |
| TV4 | 100 | 6 | 1080p | 25 ms |
| GZT TV | 100 | 3 | 1080p | 380 ms |
| Akit TV | 100 | 4 | 1080p | 199 ms |
| Bi Kanal | 100 | 4 | 1080p | 503 ms |
| TYT Türk | 100 | 3 | 1080p | 153 ms |
| TGRT EU | 100 | 7 | 1080p | 125 ms |
| Kanal 1 | 100 | 2 | 1080p | 310 ms |
| tabii TV | 100 | 5 | 1080p | 598 ms |
| ATV ALANYA | 100 | 4 | 1080p | 336 ms |
| TRT ARABIA | 100 | 1 | 1080p | 534 ms |

## En verimli kaynaklar

- 255 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 147 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 122 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 69 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `official:https://www.bloomberght.com/tv`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`

## Ölü/engelli nedenleri

- http 404: 1542
- http 403: 673
- connect: 214
- radio: 213
- http 401: 179
- timeout: 154
- http 502: 22
- not media: 18
- http 421: 16
- segment http 401: 13
- http 500: 12
- segment http 403: 9

_iptv-org ile zenginleştirilen kanal: 186_
