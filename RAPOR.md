# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 02-01-2027 16:50 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 59 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **719** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 337 |
| tr.m3u otomatik bölüm kaydı | 1067 |
| Test edilen adres | 4452 (derin/FFprobe: 500) |
| Sonuç | ✅ 2420 sağlam · ⚠️ 84 kararsız · 🚫 656 engelli · ❌ 1292 ölü |
| Karantinada (bu tur atlandı) | 4773 |
| Kaynak listesi | 696/722 indirildi |
| Site çözücüleri (7 spor kaynağı) | 79 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9169 (794) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 163 · 163 aday |
| Türk listesi sayılan kaynak | 392 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 14274, paid: 6010, banned: 83312, foreign: 62039 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **44** · Çalışmayan: **11**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **44**

<details><summary>Çalışmayan zırhlı kanallar</summary>

- beIN Sports Haber — 1 kayıt · variant http 403
- KRT TV — 1 kayıt · variant http 403
- A News — 1 kayıt · variant http 403
- TH T RK HABER — 1 kayıt · variant http 403
- CARTOON NETWORK NGILIZCE — 1 kayıt · variant http 403
- CARTOON NETWORK T RK E — 1 kayıt · variant http 403
- DMAX — 1 kayıt · variant http 403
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

- **TR-DİĞER:** 203
- **TR-YEREL:** 136
- **TR-HABER:** 82
- **TR-MÜZİK:** 81
- **TR-ULUSAL:** 66
- **TR-SPOR:** 42
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 32
- **TR-DİNİ:** 22
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| ATV | 100 | 6 | 1080p | 922 ms |
| Kanal D | 100 | 6 | 1080p | 879 ms |
| Show TV | 100 | 6 | 1080p | 371 ms |
| Show Türk | 100 | 4 | 1080p | 133 ms |
| NOW TV | 100 | 6 | 1080p | 273 ms |
| Kanal 7 | 100 | 4 | 1080p | 723 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 208 ms |
| 360 | 100 | 5 | 1080p | 348 ms |
| TV4 | 100 | 6 | 1080p | 52 ms |
| TV5 | 100 | 1 | 1080p | 770 ms |
| GZT TV | 100 | 2 | 1080p | 456 ms |
| Akit TV | 100 | 1 | 1080p | 691 ms |
| TYT Türk | 100 | 2 | 1080p | 858 ms |
| ATV Avrupa | 100 | 2 | 1080p | 547 ms |
| Ton TV | 100 | 6 | 1080p | 330 ms |
| TRT ARABIA | 100 | 1 | 1080p | 626 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 545 ms |
| TV8 Int | 100 | 1 | 1080p | 481 ms |
| TRT Spor | 100 | 6 | 1080p | 153 ms |
| HT Spor | 100 | 6 | 1080p | 234 ms |

## En verimli kaynaklar

- 241 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 132 sağlam · `official:https://www.bloomberght.com/tv`
- 108 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 91 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 90 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 87 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 65 sağlam · `https://raw.githubusercontent.com/lee-kimyuang/TBRT_TV/HEAD/Azerbaycan%20Full.m3u8`
- 52 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 52 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B%2B.m3u`
- 50 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup.m3u`
- 44 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`

## Ölü/engelli nedenleri

- http 404: 618
- http 403: 576
- connect: 283
- timeout: 237
- variant http 403: 62
- suspect panel server header: 62
- http 421: 16
- segment http 401: 12
- not media: 11
- http 302: 11
- http 400: 8
- http 500: 8

_iptv-org ile zenginleştirilen kanal: 186_
