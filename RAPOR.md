# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 20-12-2026 20:29 (TSİ) · **Test bölgesi:** github · **Süre:** 12 dk 29 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **695** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 312 |
| tr.m3u otomatik bölüm kaydı | 1007 |
| Test edilen adres | 2777 (derin/FFprobe: 500) |
| Sonuç | ✅ 2147 sağlam · ⚠️ 129 kararsız · 🚫 315 engelli · ❌ 186 ölü |
| Karantinada (bu tur atlandı) | 3427 |
| Kaynak listesi | 493/518 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 6148 (832) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 172 · 153 aday |
| Türk listesi sayılan kaynak | 400 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 9044, paid: 3700, banned: 66234, foreign: 9418 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **21**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **18** kanal sağlam · **8** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 202
- **TR-YEREL:** 135
- **TR-HABER:** 77
- **TR-MÜZİK:** 77
- **TR-ULUSAL:** 66
- **TR-SPOR:** 39
- **TR-BELGESEL:** 37
- **TR-ÇOCUK:** 30
- **TR-DİNİ:** 18
- **TR-SİNEMA:** 8
- **TR-DİZİ:** 6

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Kanal D | 100 | 7 | 1080p | 115 ms |
| Show Türk | 100 | 6 | 1080p | 206 ms |
| NOW TV | 100 | 6 | 1080p | 276 ms |
| TV8 | 100 | 6 | 1080p | 129 ms |
| Kanal 7 | 100 | 5 | 1080p | 103 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 174 ms |
| Teve2 | 100 | 7 | 1080p | 122 ms |
| 360 | 100 | 5 | 1080p | 237 ms |
| Beyaz TV | 100 | 7 | 1080p | 131 ms |
| TV4 | 100 | 6 | 1080p | 41 ms |
| GZT TV | 100 | 3 | 1080p | 374 ms |
| Akit TV | 100 | 2 | 1080p | 236 ms |
| Bi Kanal | 100 | 4 | 1080p | 521 ms |
| TYT Türk | 100 | 3 | 1080p | 247 ms |
| TGRT EU | 100 | 6 | 1080p | 229 ms |
| Kanal 1 | 100 | 2 | 1080p | 232 ms |
| Ton TV | 100 | 6 | 1080p | 320 ms |
| ATV ALANYA | 100 | 4 | 1080p | 339 ms |
| NDR | 100 | 1 | 1080p | 870 ms |
| TRT ARABIA | 100 | 1 | 1080p | 641 ms |

## En verimli kaynaklar

- 183 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 96 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 72 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 71 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 69 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 67 sağlam · `https://raw.githubusercontent.com/gcyildiz50-source/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 56 sağlam · `official:https://www.bloomberght.com/tv`
- 55 sağlam · `https://onureroz.com/indirmeler/turk/index.m3u`
- 43 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 41 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/tr.m3u`

## Ölü/engelli nedenleri

- http 403: 284
- http 404: 81
- connect: 38
- timeout: 21
- segment http 401: 19
- not media: 13
- segment http 404: 7
- segment http 403: 5
- http 401: 5
- variant http 404: 4
- variant: 4
- http 500: 4

_iptv-org ile zenginleştirilen kanal: 186_
