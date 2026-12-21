# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 21-12-2026 18:14 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 31 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **710** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 320 |
| tr.m3u otomatik bölüm kaydı | 1030 |
| Test edilen adres | 3636 (derin/FFprobe: 500) |
| Sonuç | ✅ 2332 sağlam · ⚠️ 59 kararsız · 🚫 348 engelli · ❌ 897 ölü |
| Karantinada (bu tur atlandı) | 2782 |
| Kaynak listesi | 590/619 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6362 (749) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 153 aday |
| Türk listesi sayılan kaynak | 403 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9123, paid: 4215, banned: 67113, foreign: 18201 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **22**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **20** kanal sağlam · **8** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ✅ 1/1 adres sağlam |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 203
- **TR-YEREL:** 137
- **TR-HABER:** 78
- **TR-MÜZİK:** 76
- **TR-ULUSAL:** 70
- **TR-SPOR:** 42
- **TR-BELGESEL:** 38
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 20
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 152 ms |
| Show Türk | 100 | 6 | 1080p | 148 ms |
| TV8 | 100 | 6 | 1080p | 115 ms |
| Kanal 7 | 100 | 6 | 1080p | 119 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 226 ms |
| Teve2 | 100 | 7 | 1080p | 159 ms |
| 360 | 100 | 6 | 1080p | 438 ms |
| Beyaz TV | 100 | 7 | 1080p | 682 ms |
| TV4 | 100 | 6 | 1080p | 66 ms |
| GZT TV | 100 | 3 | 1080p | 380 ms |
| Akit TV | 100 | 3 | 1080p | 163 ms |
| Bi Kanal | 100 | 4 | 1080p | 637 ms |
| TYT Türk | 100 | 3 | 1080p | 112 ms |
| TGRT EU | 100 | 6 | 1080p | 186 ms |
| Kanal 1 | 100 | 2 | 1080p | 170 ms |
| Ton TV | 100 | 6 | 1080p | 395 ms |
| ATV ALANYA | 100 | 4 | 1080p | 438 ms |
| TRT ARABIA | 100 | 1 | 1080p | 774 ms |
| TRT Arabi | 100 | 6 | 1080p | 845 ms |
| beIN Sports Haber | 100 | 1 | 1080p | 144 ms |

## En verimli kaynaklar

- 261 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 70 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 69 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `official:https://www.bloomberght.com/tv`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 38 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`

## Ölü/engelli nedenleri

- http 404: 696
- http 403: 341
- connect: 101
- timeout: 37
- not media: 17
- http 500: 8
- ffprobe: 5
- vod: 5
- http 502: 4
- http 421: 4
- segment not media: 4
- variant http 404: 3

_iptv-org ile zenginleştirilen kanal: 186_
