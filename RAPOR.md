# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 29-12-2026 05:03 (TSİ) · **Test bölgesi:** github · **Süre:** 13 dk 27 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **744** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 347 |
| tr.m3u otomatik bölüm kaydı | 1100 |
| Test edilen adres | 3351 (derin/FFprobe: 500) |
| Sonuç | ✅ 2669 sağlam · ⚠️ 59 kararsız · 🚫 302 engelli · ❌ 321 ölü |
| Karantinada (bu tur atlandı) | 6513 |
| Kaynak listesi | 803/851 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9808 (577) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 147 aday |
| Türk listesi sayılan kaynak | 385 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 59865, paid: 7063, banned: 103859, foreign: 87160 |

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

Kanalların kendi sitelerinden: **20** kanal sağlam · **11** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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

- **TR-DİĞER:** 218
- **TR-YEREL:** 138
- **TR-MÜZİK:** 86
- **TR-HABER:** 80
- **TR-ULUSAL:** 69
- **TR-SPOR:** 45
- **TR-BELGESEL:** 39
- **TR-ÇOCUK:** 35
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 7

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| A2 | 100 | 6 | 1080p | 311 ms |
| Kanal D | 100 | 6 | 1080p | 441 ms |
| Show TV | 100 | 6 | 1080p | 349 ms |
| Show Türk | 100 | 5 | 1080p | 805 ms |
| NOW TV | 100 | 6 | 1080p | 368 ms |
| TV8 | 100 | 6 | 1080p | 190 ms |
| Kanal 7 | 100 | 6 | 1080p | 785 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 224 ms |
| 360 | 100 | 6 | 1080p | 390 ms |
| TV5 | 100 | 1 | 1080p | 876 ms |
| GZT TV | 100 | 2 | 1080p | 491 ms |
| Bi Kanal | 100 | 4 | 1080p | 221 ms |
| TYT Türk | 100 | 2 | 1080p | 177 ms |
| TGRT EU | 100 | 6 | 1080p | 187 ms |
| Ton TV | 100 | 6 | 1080p | 393 ms |
| ATV ALANYA | 100 | 4 | 1080p | 458 ms |
| TÜRKMENELI TV | 100 | 1 | 1080p | 436 ms |
| TRT Spor | 100 | 6 | 1080p | 434 ms |
| HT Spor | 100 | 6 | 1080p | 377 ms |
| Trace Sport Stars | 100 | 6 | 1080p | 348 ms |

## En verimli kaynaklar

- 189 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 106 sağlam · `official:https://www.bloomberght.com/tv`
- 104 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 99 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 76 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 68 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 62 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 61 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 55 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`

## Ölü/engelli nedenleri

- http 403: 183
- connect: 127
- variant http 403: 79
- timeout: 48
- http 404: 40
- radio: 37
- segment http 403: 17
- http 401: 17
- http 400: 12
- ffprobe: 8
- segment http 404: 7
- http 421: 7

_iptv-org ile zenginleştirilen kanal: 186_
