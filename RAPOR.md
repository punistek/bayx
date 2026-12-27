# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 27-12-2026 16:18 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 3 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **729** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 346 |
| tr.m3u otomatik bölüm kaydı | 1084 |
| Test edilen adres | 3498 (derin/FFprobe: 500) |
| Sonuç | ✅ 2812 sağlam · ⚠️ 73 kararsız · 🚫 289 engelli · ❌ 324 ölü |
| Karantinada (bu tur atlandı) | 5071 |
| Kaynak listesi | 740/788 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8513 (737) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 157 aday |
| Türk listesi sayılan kaynak | 345 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 56949, paid: 6508, banned: 92166, foreign: 71536 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **46** · Çalışmayan: **9**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **46**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- K Y TV — 1 kayıt · variant http 403
- KABE TV — 1 kayıt · variant http 403
- S F R TV — 1 kayıt · variant http 403
- TAR M T RK — 1 kayıt · variant http 403

</details>

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **7** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT Çocuk | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TV100 | — | ⚠️ sayfa açılmadı |
| TV8 | sayfa | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 213
- **TR-YEREL:** 125
- **TR-MÜZİK:** 83
- **TR-HABER:** 81
- **TR-ULUSAL:** 68
- **TR-SPOR:** 51
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 33
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 9

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| TRT 1 | 100 | 6 | 1080p | 38 ms |
| Show TV | 100 | 6 | 1080p | 98 ms |
| Show Türk | 100 | 4 | 1080p | 86 ms |
| NOW TV | 100 | 6 | 1080p | 103 ms |
| TV8,5 | 100 | 6 | 1080p | 98 ms |
| Kanal 7 | 100 | 6 | 1080p | 95 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 161 ms |
| Teve2 | 100 | 6 | 1080p | 145 ms |
| 360 | 100 | 6 | 1080p | 37 ms |
| TV4 | 100 | 6 | 1080p | 96 ms |
| TV5 | 100 | 1 | 1080p | 604 ms |
| GZT TV | 100 | 2 | 1080p | 250 ms |
| Bi Kanal | 100 | 4 | 1080p | 107 ms |
| TYT Türk | 100 | 2 | 1080p | 115 ms |
| Show Max | 100 | 6 | 1080p | 66 ms |
| tabii TV | 100 | 5 | 1080p | 780 ms |
| Ton TV | 100 | 6 | 1080p | 284 ms |
| TRT ARABIA | 100 | 1 | 1080p | 247 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 351 ms |
| TRT Spor | 100 | 6 | 1080p | 96 ms |

## En verimli kaynaklar

- 251 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 98 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 96 sağlam · `official:https://www.bloomberght.com/tv`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Tomas.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Uno.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/akcia.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 56 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`

## Ölü/engelli nedenleri

- http 403: 212
- timeout: 159
- connect: 76
- variant http 403: 74
- http 404: 56
- http 410: 10
- segment http 404: 5
- ffprobe: 4
- http 401: 3
- vod: 3
- not media: 3
- variant http 404: 2

_iptv-org ile zenginleştirilen kanal: 186_
