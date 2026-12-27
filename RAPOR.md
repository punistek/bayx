# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 27-12-2026 20:25 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 47 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **715** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 337 |
| tr.m3u otomatik bölüm kaydı | 1062 |
| Test edilen adres | 2875 (derin/FFprobe: 500) |
| Sonuç | ✅ 2448 sağlam · ⚠️ 77 kararsız · 🚫 265 engelli · ❌ 85 ölü |
| Karantinada (bu tur atlandı) | 5281 |
| Kaynak listesi | 582/632 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 8100 (730) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 153 aday |
| Türk listesi sayılan kaynak | 365 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 11609, paid: 5484, banned: 86411, foreign: 60459 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **45** · Çalışmayan: **10**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **45**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- KRT TV — 1 kayıt · variant http 403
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

- **TR-DİĞER:** 211
- **TR-YEREL:** 131
- **TR-MÜZİK:** 87
- **TR-HABER:** 72
- **TR-ULUSAL:** 65
- **TR-SPOR:** 42
- **TR-BELGESEL:** 40
- **TR-ÇOCUK:** 34
- **TR-DİNİ:** 17
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 314 ms |
| Kanal D | 100 | 6 | 1080p | 246 ms |
| Show TV | 100 | 6 | 1080p | 143 ms |
| Show Türk | 100 | 4 | 1080p | 184 ms |
| NOW TV | 100 | 6 | 1080p | 492 ms |
| Kanal 7 | 100 | 4 | 1080p | 772 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 217 ms |
| Teve2 | 100 | 6 | 1080p | 199 ms |
| 360 | 100 | 6 | 1080p | 319 ms |
| TV5 | 100 | 1 | 1080p | 835 ms |
| GZT TV | 100 | 2 | 1080p | 465 ms |
| Bi Kanal | 100 | 4 | 1080p | 219 ms |
| TYT Türk | 100 | 2 | 1080p | 181 ms |
| Show Max | 100 | 6 | 1080p | 173 ms |
| Ton TV | 100 | 6 | 1080p | 395 ms |
| ATV ALANYA | 100 | 4 | 1080p | 416 ms |
| TRT ARABIA | 100 | 1 | 1080p | 486 ms |
| TRT Arabi | 100 | 6 | 1080p | 351 ms |
| HT Spor | 100 | 6 | 1080p | 143 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 423 ms |

## En verimli kaynaklar

- 250 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 98 sağlam · `official:https://www.bloomberght.com/tv`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 55 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 46 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 42 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`

## Ölü/engelli nedenleri

- http 403: 208
- variant http 403: 56
- timeout: 28
- http 404: 20
- ffprobe: 7
- http 502: 7
- connect: 7
- variant: 4
- segment http 404: 4
- http 429: 3
- not media: 2
- variant http 404: 1

_iptv-org ile zenginleştirilen kanal: 186_
