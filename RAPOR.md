# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 18-12-2026 08:26 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 38 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **746** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 318 |
| tr.m3u otomatik bölüm kaydı | 1064 |
| Test edilen adres | 2813 (derin/FFprobe: 500) |
| Sonuç | ✅ 2317 sağlam · ⚠️ 73 kararsız · 🚫 145 engelli · ❌ 278 ölü |
| Karantinada (bu tur atlandı) | 4641 |
| Kaynak listesi | 615/639 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 7398 (704) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 169 · 151 aday |
| Türk listesi sayılan kaynak | 431 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9532, paid: 4366, banned: 78739, foreign: 22020 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 211
- **TR-YEREL:** 152
- **TR-HABER:** 86
- **TR-MÜZİK:** 81
- **TR-ULUSAL:** 67
- **TR-SPOR:** 43
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 146 ms |
| Show Türk | 100 | 6 | 1080p | 160 ms |
| NOW TV | 100 | 6 | 1080p | 244 ms |
| TV8 | 100 | 6 | 1080p | 53 ms |
| Kanal 7 | 100 | 6 | 1080p | 110 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 221 ms |
| 360 | 100 | 6 | 1080p | 304 ms |
| Beyaz TV | 100 | 7 | 1080p | 171 ms |
| TV4 | 100 | 6 | 1080p | 74 ms |
| GZT TV | 100 | 3 | 1080p | 447 ms |
| Akit TV | 100 | 4 | 1080p | 143 ms |
| Bi Kanal | 100 | 4 | 1080p | 659 ms |
| TYT Türk | 100 | 3 | 1080p | 113 ms |
| Show Max | 100 | 6 | 1080p | 719 ms |
| TGRT EU | 100 | 7 | 1080p | 186 ms |
| Kanal 1 | 100 | 2 | 1080p | 155 ms |
| Ton TV | 100 | 6 | 1080p | 403 ms |
| ATV ALANYA | 100 | 3 | 1080p | 429 ms |
| TRT ARABIA | 100 | 1 | 1080p | 871 ms |
| TRT Arabi | 100 | 6 | 1080p | 701 ms |

## En verimli kaynaklar

- 254 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 152 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 113 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 61 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 38 sağlam · `official:https://www.bloomberght.com/tv`
- 37 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`

## Ölü/engelli nedenleri

- http 403: 127
- radio: 90
- timeout: 78
- http 404: 45
- http 502: 18
- segment http 403: 13
- connect: 12
- not media: 8
- segment http 404: 7
- segment http 401: 4
- ffprobe: 4
- variant: 3

_iptv-org ile zenginleştirilen kanal: 186_
