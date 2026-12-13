# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 13-12-2026 16:30 (TSİ) · **Test bölgesi:** github · **Süre:** 10 dk 26 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **727** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 316 |
| tr.m3u otomatik bölüm kaydı | 1043 |
| Test edilen adres | 3351 (derin/FFprobe: 500) |
| Sonuç | ✅ 2120 sağlam · ⚠️ 73 kararsız · 🚫 322 engelli · ❌ 836 ölü |
| Karantinada (bu tur atlandı) | 6424 |
| Kaynak listesi | 893/919 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9719 (432) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 155 · 151 aday |
| Türk listesi sayılan kaynak | 423 |
| Yabancı olduğu için indirilmeyen dosya | 3687 |
| Elenen | credential: 45672, paid: 5925, banned: 91179, foreign: 49317 |

## Zırhlı kanallar

- Kimlik: **55** kanal (56 kayıt)
- Sağlam: **55** · Çalışmayan: **0**
- Kendi adresi bozuk ama otomatik yedekle kurtarılan: **19**

## Resmî kaynaklar

Kanalların kendi sitelerinden: **19** kanal sağlam · **10** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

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
| TRT 1 | sabit | ✅ 1/2 adres sağlam |
| TRT 2 | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT 3 | sabit | ⏳ test edilmedi (süre doldu, karantinada ya da adres ön elemede düştü) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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
| TV8 | sayfa | ❌ adres bulundu ama yayın açılmadı (segment http 401) |
| Teve2 | sayfa | ✅ 1/1 adres sağlam |

</details>

## Gruplara göre sağlam kanallar

- **TR-DİĞER:** 225
- **TR-YEREL:** 138
- **TR-HABER:** 88
- **TR-MÜZİK:** 76
- **TR-ULUSAL:** 65
- **TR-SPOR:** 39
- **TR-BELGESEL:** 35
- **TR-ÇOCUK:** 31
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 7
- **TR-DİZİ:** 4

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 7 | 1080p | 181 ms |
| Show Türk | 100 | 6 | 1080p | 37 ms |
| NOW TV | 100 | 6 | 1080p | 295 ms |
| TV8 | 100 | 6 | 1080p | 33 ms |
| TV8,5 | 100 | 6 | 1080p | 523 ms |
| Kanal 7 | 100 | 5 | 1080p | 41 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 162 ms |
| 360 | 100 | 6 | 1080p | 99 ms |
| TV4 | 100 | 5 | 1080p | 286 ms |
| GZT TV | 100 | 3 | 1080p | 137 ms |
| Akit TV | 100 | 3 | 1080p | 110 ms |
| Bi Kanal | 100 | 4 | 1080p | 394 ms |
| TYT Türk | 100 | 3 | 1080p | 50 ms |
| Show Max | 100 | 6 | 1080p | 236 ms |
| Kanal 1 | 100 | 2 | 1080p | 107 ms |
| Euro Star | 100 | 4 | 1080p | 837 ms |
| tabii TV | 100 | 6 | 1080p | 835 ms |
| Ton TV | 100 | 6 | 1080p | 287 ms |
| NDR | 100 | 1 | 1080p | 640 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 282 ms |

## En verimli kaynaklar

- 248 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 113 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 92 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 83 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 68 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 60 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`
- 48 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 45 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal.m3u`
- 40 sağlam · `https://raw.githubusercontent.com/hussobaba/tbrt_medya/HEAD/Huseyin_cvk_tv.m3u8`
- 39 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/discovered.m3u`
- 36 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/historico-links/antes-de-alteracoes/2026-11-14_20-55-41_UTC/Backup.m3u8`
- 33 sağlam · `https://raw.githubusercontent.com/Yusufdkci/iptv/main/liste.m3u`
- 32 sağlam · `https://raw.githubusercontent.com/kodlama155-ctrl/tv/main/turkuvaz_discovered.m3u`
- 31 sağlam · `https://raw.githubusercontent.com/said19605353gemini-cell/OrsayIPTV/main/lists/Yerel_Genel.m3u`

## Ölü/engelli nedenleri

- http 404: 577
- http 403: 262
- connect: 107
- timeout: 48
- not media: 28
- segment http 403: 23
- segment http 401: 17
- http 401: 17
- variant: 15
- vod: 11
- http 500: 11
- variant http 404: 7

_iptv-org ile zenginleştirilen kanal: 186_
