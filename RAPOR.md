# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 16-12-2026 09:05 (TSİ) · **Test bölgesi:** github · **Süre:** 10 dk 16 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **737** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 325 |
| tr.m3u otomatik bölüm kaydı | 1062 |
| Test edilen adres | 3462 (derin/FFprobe: 500) |
| Sonuç | ✅ 2377 sağlam · ⚠️ 66 kararsız · 🚫 539 engelli · ❌ 480 ölü |
| Karantinada (bu tur atlandı) | 2845 |
| Kaynak listesi | 593/618 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6251 (700) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 160 · 151 aday |
| Türk listesi sayılan kaynak | 400 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 11191, paid: 3684, banned: 71297, foreign: 19353 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **20**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **10** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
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

- **TR-DİĞER:** 215
- **TR-YEREL:** 147
- **TR-HABER:** 86
- **TR-MÜZİK:** 75
- **TR-ULUSAL:** 67
- **TR-SPOR:** 44
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 5

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 607 ms |
| Show Türk | 100 | 6 | 1080p | 57 ms |
| NOW TV | 100 | 6 | 1080p | 359 ms |
| TV8 | 100 | 6 | 1080p | 72 ms |
| TV8,5 | 100 | 6 | 1080p | 509 ms |
| Kanal 7 | 100 | 6 | 1080p | 66 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 162 ms |
| 360 | 100 | 6 | 1080p | 120 ms |
| TV4 | 100 | 6 | 1080p | 6 ms |
| GZT TV | 100 | 3 | 1080p | 219 ms |
| Akit TV | 100 | 4 | 1080p | 484 ms |
| Bi Kanal | 100 | 4 | 1080p | 410 ms |
| TYT Türk | 100 | 4 | 1080p | 80 ms |
| Show Max | 100 | 6 | 1080p | 467 ms |
| Kanal 1 | 100 | 2 | 1080p | 296 ms |
| Ton TV | 100 | 6 | 1080p | 246 ms |
| NDR | 100 | 1 | 1080p | 706 ms |
| TRT ARABIA | 100 | 1 | 1080p | 417 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 91 ms |
| TRT Spor | 100 | 6 | 1080p | 499 ms |

## En verimli kaynaklar

- 258 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 193 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 116 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 67 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 64 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 35 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 35 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/fontes-originais/gkhncksn-TURK_KANALLARI.m3u`

## Ölü/engelli nedenleri

- http 403: 503
- connect: 262
- http 404: 75
- timeout: 58
- segment http 401: 16
- variant: 14
- http 401: 11
- not media: 9
- segment http 404: 8
- ffprobe: 8
- vod: 8
- http 421: 7

_iptv-org ile zenginleştirilen kanal: 186_
