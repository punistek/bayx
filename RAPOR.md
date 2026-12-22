# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 22-12-2026 03:40 (TSİ) · **Test bölgesi:** github · **Süre:** 11 dk 6 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **698** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 317 |
| tr.m3u otomatik bölüm kaydı | 1015 |
| Test edilen adres | 2711 (derin/FFprobe: 500) |
| Sonuç | ✅ 2337 sağlam · ⚠️ 42 kararsız · 🚫 201 engelli · ❌ 131 ölü |
| Karantinada (bu tur atlandı) | 3484 |
| Kaynak listesi | 495/520 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6139 (853) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 150 aday |
| Türk listesi sayılan kaynak | 401 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9255, paid: 3725, banned: 66319, foreign: 9140 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **21**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **9** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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

- **TR-DİĞER:** 198
- **TR-YEREL:** 135
- **TR-HABER:** 78
- **TR-MÜZİK:** 76
- **TR-ULUSAL:** 66
- **TR-SPOR:** 43
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 321 ms |
| Show Türk | 100 | 6 | 1080p | 66 ms |
| TV8 | 100 | 6 | 1080p | 67 ms |
| Kanal 7 | 100 | 6 | 1080p | 90 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 176 ms |
| Teve2 | 100 | 7 | 1080p | 158 ms |
| 360 | 100 | 6 | 1080p | 211 ms |
| Beyaz TV | 100 | 7 | 1080p | 112 ms |
| TV4 | 100 | 6 | 1080p | 20 ms |
| GZT TV | 100 | 3 | 1080p | 321 ms |
| Akit TV | 100 | 4 | 1080p | 126 ms |
| Bi Kanal | 100 | 4 | 1080p | 459 ms |
| TYT Türk | 100 | 3 | 1080p | 64 ms |
| Kanal 1 | 100 | 2 | 1080p | 262 ms |
| tabii TV | 100 | 6 | 1080p | 464 ms |
| Ton TV | 100 | 6 | 1080p | 350 ms |
| NDR | 100 | 1 | 1080p | 782 ms |
| TRT ARABIA | 100 | 1 | 1080p | 418 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 112 ms |
| TRT Spor | 100 | 4 | 1080p | 439 ms |

## En verimli kaynaklar

- 263 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 103 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 76 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 69 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 68 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 64 sağlam · `official:https://www.bloomberght.com/tv`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`

## Ölü/engelli nedenleri

- http 403: 188
- http 404: 63
- timeout: 43
- segment http 404: 7
- ffprobe: 5
- http 401: 5
- variant http 404: 4
- http 502: 4
- segment http 401: 3
- variant http 403: 3
- connect: 2
- segment http 403: 2

_iptv-org ile zenginleştirilen kanal: 186_
