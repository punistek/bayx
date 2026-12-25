# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 25-12-2026 09:04 (TSİ) · **Test bölgesi:** github · **Süre:** 10 dk 55 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **724** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 323 |
| tr.m3u otomatik bölüm kaydı | 1055 |
| Test edilen adres | 2692 (derin/FFprobe: 500) |
| Sonuç | ✅ 2403 sağlam · ⚠️ 51 kararsız · 🚫 142 engelli · ❌ 96 ölü |
| Karantinada (bu tur atlandı) | 3563 |
| Kaynak listesi | 497/529 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6199 (943) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 152 aday |
| Türk listesi sayılan kaynak | 402 |
| Yabancı olduğu için indirilmeyen dosya | 3688 |
| Elenen | credential: 9250, paid: 4042, banned: 66717, foreign: 9053 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **47** · Çalışmayan: **8**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **47**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- K Y TV — 1 kayıt · variant http 403
- KABE TV — 1 kayıt · variant http 403
- S F R TV — 1 kayıt · variant http 403
- TAR M T RK — 1 kayıt · variant http 403

</details>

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

- **TR-DİĞER:** 204
- **TR-YEREL:** 139
- **TR-MÜZİK:** 81
- **TR-HABER:** 80
- **TR-ULUSAL:** 72
- **TR-SPOR:** 44
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 194 ms |
| TRT Türk | 100 | 6 | 1080p | 12 ms |
| A2 | 100 | 6 | 1080p | 214 ms |
| Kanal D | 100 | 6 | 1080p | 246 ms |
| Show TV | 100 | 6 | 1080p | 285 ms |
| Show Türk | 100 | 5 | 1080p | 188 ms |
| NOW TV | 100 | 6 | 1080p | 267 ms |
| Kanal 7 | 100 | 6 | 1080p | 562 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 171 ms |
| Teve2 | 100 | 6 | 1080p | 142 ms |
| 360 | 100 | 6 | 1080p | 168 ms |
| Beyaz TV | 100 | 6 | 1080p | 94 ms |
| TV4 | 100 | 6 | 1080p | 57 ms |
| TV5 | 100 | 2 | 1080p | 496 ms |
| GZT TV | 100 | 2 | 1080p | 302 ms |
| Bi Kanal | 100 | 4 | 1080p | 202 ms |
| TYT Türk | 100 | 2 | 1080p | 115 ms |
| Show Max | 100 | 6 | 1080p | 61 ms |
| TGRT EU | 100 | 6 | 1080p | 447 ms |
| tabii TV | 100 | 6 | 1080p | 352 ms |

## En verimli kaynaklar

- 251 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 163 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 103 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 82 sağlam · `official:https://www.bloomberght.com/tv`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/HEAD/Uno.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 61 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 55 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 37 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`

## Ölü/engelli nedenleri

- variant http 403: 81
- http 403: 56
- timeout: 30
- http 404: 28
- segment http 404: 12
- http 502: 10
- ffprobe: 8
- variant: 3
- http 401: 2
- connect: 2
- segment http 403: 2
- variant http 404: 1

_iptv-org ile zenginleştirilen kanal: 186_
