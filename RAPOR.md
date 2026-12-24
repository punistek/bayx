# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 25-12-2026 02:02 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 37 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **728** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 316 |
| tr.m3u otomatik bölüm kaydı | 1044 |
| Test edilen adres | 3442 (derin/FFprobe: 500) |
| Sonuç | ✅ 2400 sağlam · ⚠️ 46 kararsız · 🚫 264 engelli · ❌ 732 ölü |
| Karantinada (bu tur atlandı) | 4863 |
| Kaynak listesi | 716/752 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8249 (715) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 148 aday |
| Türk listesi sayılan kaynak | 441 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 42454, paid: 5384, banned: 80404, foreign: 35244 |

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
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 219
- **TR-YEREL:** 134
- **TR-HABER:** 81
- **TR-MÜZİK:** 81
- **TR-ULUSAL:** 64
- **TR-SPOR:** 43
- **TR-BELGESEL:** 40
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| ATV | 100 | 6 | 1080p | 189 ms |
| A2 | 100 | 6 | 1080p | 158 ms |
| Show TV | 100 | 7 | 1080p | 151 ms |
| Show Türk | 100 | 6 | 1080p | 252 ms |
| NOW TV | 100 | 6 | 1080p | 469 ms |
| TV8 | 100 | 6 | 1080p | 113 ms |
| Kanal 7 | 100 | 6 | 1080p | 190 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 225 ms |
| 360 | 100 | 6 | 1080p | 238 ms |
| Beyaz TV | 100 | 6 | 1080p | 165 ms |
| GZT TV | 100 | 3 | 1080p | 482 ms |
| Akit TV | 100 | 3 | 1080p | 213 ms |
| Bi Kanal | 100 | 4 | 1080p | 614 ms |
| TYT Türk | 100 | 3 | 1080p | 186 ms |
| TGRT EU | 100 | 7 | 1080p | 378 ms |
| Flash TV | 100 | 3 | 1080p | 223 ms |
| Kanal 1 | 100 | 2 | 1080p | 238 ms |
| Ton TV | 100 | 6 | 1080p | 400 ms |
| ATV ALANYA | 100 | 4 | 1080p | 416 ms |
| TRT ARABIA | 100 | 1 | 1080p | 597 ms |

## En verimli kaynaklar

- 251 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 101 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 80 sağlam · `official:https://www.bloomberght.com/tv`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 69 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 59 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`

## Ölü/engelli nedenleri

- radio: 258
- http 403: 237
- connect: 151
- http 404: 111
- timeout: 111
- http 421: 18
- variant http 501: 17
- not media: 13
- http 401: 12
- segment http 401: 10
- http 500: 8
- variant http 404: 7

_iptv-org ile zenginleştirilen kanal: 186_
