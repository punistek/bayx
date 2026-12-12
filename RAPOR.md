# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 13-12-2026 01:19 (TSİ) · **Test bölgesi:** github · **Süre:** 18 dk 18 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **735** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 313 |
| tr.m3u otomatik bölüm kaydı | 1048 |
| Test edilen adres | 5119 (derin/FFprobe: 500) |
| Sonuç | ✅ 2054 sağlam · ⚠️ 137 kararsız · 🚫 480 engelli · ❌ 2448 ölü |
| Karantinada (bu tur atlandı) | 5309 |
| Kaynak listesi | 1071/1098 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10372 (277) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 155 · 153 aday |
| Türk listesi sayılan kaynak | 464 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 77755, paid: 6238, banned: 92263, foreign: 83253 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **19**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **12** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ❌ adres bulundu ama yayın açılmadı (http 401) |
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
| TRT 3 | sabit | ❌ adres bulundu ama yayın açılmadı (connect) |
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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 232
- **TR-YEREL:** 137
- **TR-HABER:** 88
- **TR-MÜZİK:** 78
- **TR-ULUSAL:** 66
- **TR-SPOR:** 37
- **TR-BELGESEL:** 36
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 19
- **TR-DİZİ:** 6
- **TR-SİNEMA:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 154 ms |
| Show Türk | 100 | 6 | 1080p | 118 ms |
| NOW TV | 100 | 6 | 1080p | 294 ms |
| TV8 | 100 | 6 | 1080p | 91 ms |
| TV8,5 | 100 | 5 | 1080p | 372 ms |
| Kanal 7 | 100 | 5 | 1080p | 132 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 184 ms |
| 360 | 100 | 6 | 1080p | 125 ms |
| TV4 | 100 | 5 | 1080p | 240 ms |
| GZT TV | 100 | 3 | 1080p | 185 ms |
| Akit TV | 100 | 4 | 1080p | 190 ms |
| Bi Kanal | 100 | 5 | 1080p | 480 ms |
| TYT Türk | 100 | 4 | 1080p | 118 ms |
| Kanal 1 | 100 | 2 | 1080p | 128 ms |
| tabii TV | 100 | 5 | 1080p | 867 ms |
| Ton TV | 100 | 6 | 1080p | 327 ms |
| TRT ARABIA | 100 | 1 | 1080p | 570 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 488 ms |
| TRT Arabi | 100 | 5 | 1080p | 176 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 144 ms |

## En verimli kaynaklar

- 249 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 107 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 93 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 81 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 47 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 47 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`
- 32 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 32 sağlam · `https://raw.githubusercontent.com/drsof1968/iptv/HEAD/francaises.m3u8`

## Ölü/engelli nedenleri

- http 404: 790
- connect: 615
- timeout: 457
- http 403: 374
- radio: 274
- not media: 86
- http 401: 72
- http 400: 29
- http 500: 28
- variant http 404: 26
- variant http 403: 22
- vod: 18

_iptv-org ile zenginleştirilen kanal: 186_
