# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 28-12-2026 01:30 (TSİ) · **Test bölgesi:** github · **Süre:** 18 dk 47 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **734** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 337 |
| tr.m3u otomatik bölüm kaydı | 1080 |
| Test edilen adres | 4658 (derin/FFprobe: 500) |
| Sonuç | ✅ 2432 sağlam · ⚠️ 149 kararsız · 🚫 348 engelli · ❌ 1729 ölü |
| Karantinada (bu tur atlandı) | 5733 |
| Kaynak listesi | 801/1059 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 10335 (685) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 0 · 142 aday |
| Türk listesi sayılan kaynak | 340 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 60652, banned: 80275, paid: 6261, foreign: 96342 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **46** · Çalışmayan: **9**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **46**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · http 503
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
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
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
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 220
- **TR-YEREL:** 131
- **TR-MÜZİK:** 83
- **TR-HABER:** 82
- **TR-ULUSAL:** 67
- **TR-SPOR:** 41
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 35
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 9

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 288 ms |
| Show TV | 100 | 6 | 1080p | 304 ms |
| Show Türk | 100 | 5 | 1080p | 232 ms |
| NOW TV | 100 | 6 | 1080p | 294 ms |
| TV8,5 | 100 | 6 | 1080p | 755 ms |
| Kanal 7 | 100 | 5 | 1080p | 744 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 208 ms |
| Teve2 | 100 | 6 | 1080p | 144 ms |
| 360 | 100 | 6 | 1080p | 298 ms |
| TV5 | 100 | 1 | 1080p | 900 ms |
| GZT TV | 100 | 2 | 1080p | 383 ms |
| Bi Kanal | 100 | 4 | 1080p | 209 ms |
| TYT Türk | 100 | 2 | 1080p | 808 ms |
| Show Max | 100 | 6 | 1080p | 710 ms |
| Ton TV | 100 | 6 | 1080p | 340 ms |
| ATV ALANYA | 100 | 4 | 1080p | 433 ms |
| TRT ARABIA | 100 | 1 | 1080p | 552 ms |
| TRT Arabi | 100 | 6 | 1080p | 76 ms |
| KANAL D -B- | 100 | 1 | 1080p | 607 ms |
| A Spor | 100 | 6 | 1080p | 668 ms |

## En verimli kaynaklar

- 249 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 100 sağlam · `official:https://www.bloomberght.com/tv`
- 99 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 97 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 95 sağlam · `https://raw.githubusercontent.com/omerdenizhan/IPTV-M3U/main/m3u/turkiye-iptv-org.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 62 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 57 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`

## Ölü/engelli nedenleri

- connect: 703
- timeout: 395
- http 403: 270
- http 404: 224
- http 503: 112
- http 520: 61
- variant http 403: 54
- not media: 44
- vod: 41
- radio: 31
- http 500: 20
- http 400: 17

_iptv-org ile zenginleştirilen kanal: 186_
