# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 16-12-2026 20:24 (TSİ) · **Test bölgesi:** github · **Süre:** 16 dk 18 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **728** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 320 |
| tr.m3u otomatik bölüm kaydı | 1048 |
| Test edilen adres | 4909 (derin/FFprobe: 500) |
| Sonuç | ✅ 2101 sağlam · ⚠️ 182 kararsız · 🚫 1043 engelli · ❌ 1583 ölü |
| Karantinada (bu tur atlandı) | 4876 |
| Kaynak listesi | 815/831 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9729 (490) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 159 · 146 aday |
| Türk listesi sayılan kaynak | 371 |
| Yabancı olduğu için indirilmeyen dosya | 1229 |
| Elenen | credential: 56022, paid: 6164, banned: 87818, foreign: 79326 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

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
| TRT 2 | sabit | ✅ 1/1 adres sağlam |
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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 212
- **TR-YEREL:** 145
- **TR-HABER:** 85
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 65
- **TR-SPOR:** 41
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show Türk | 100 | 6 | 1080p | 64 ms |
| TV8 | 100 | 6 | 1080p | 40 ms |
| TV8,5 | 100 | 6 | 1080p | 546 ms |
| Kanal 7 | 100 | 6 | 1080p | 42 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 161 ms |
| 360 | 100 | 6 | 1080p | 178 ms |
| TV4 | 100 | 6 | 1080p | 2 ms |
| GZT TV | 100 | 3 | 1080p | 279 ms |
| Akit TV | 100 | 2 | 1080p | 128 ms |
| Bi Kanal | 100 | 4 | 1080p | 398 ms |
| TYT Türk | 100 | 3 | 1080p | 74 ms |
| Show Max | 100 | 6 | 1080p | 392 ms |
| TGRT EU | 100 | 7 | 1080p | 121 ms |
| Kanal 1 | 100 | 2 | 1080p | 298 ms |
| tabii TV | 100 | 6 | 1080p | 853 ms |
| Ton TV | 100 | 6 | 1080p | 250 ms |
| NDR | 100 | 1 | 1080p | 799 ms |
| TRT ARABIA | 100 | 1 | 1080p | 307 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 118 ms |
| HT Spor | 100 | 2 | 1080p | 842 ms |

## En verimli kaynaklar

- 255 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 109 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 78 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 70 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 69 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 61 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 36 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 34 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`

## Ölü/engelli nedenleri

- http 403: 911
- connect: 423
- http 404: 365
- timeout: 340
- radio: 192
- http 401: 100
- http 520: 61
- http 502: 43
- not media: 23
- vod: 22
- segment http 401: 19
- http 400: 18

_iptv-org ile zenginleştirilen kanal: 186_
