# PuuStream IPTV Motoru — Güncelleme Raporu

**Tarih:** 27-12-2026 08:52 (TSİ) · **Test bölgesi:** github · **Süre:** 14 dk 25 sn

✅ **Yayınlandı.** Koruma: kontroller geçti

## Özet

| | |
|---|---|
| Sağlam kanal (en az 1 çalışan kaynak) | **771** |
| Yedek kaynağı olan kanal (≥2 sağlam) | 346 |
| tr.m3u otomatik bölüm kaydı | 1125 |
| Test edilen adres | 4700 (derin/FFprobe: 500) |
| Sonuç | ✅ 2892 sağlam · ⚠️ 104 kararsız · 🚫 476 engelli · ❌ 1228 ölü |
| Karantinada (bu tur atlandı) | 5127 |
| Kaynak listesi | 749/800 indirildi |
| Site çözücüleri (7 spor kaynağı) | 94 aday (sağlık testine tabi) |
| Aday (hafızadan geri çağrılan) | 9771 (642) |
| Resmî site çözücüleri · JSON veritabanı · kardeş sunucu | 31 · 170 · 162 aday |
| Türk listesi sayılan kaynak | 401 |
| Yabancı olduğu için indirilmeyen dosya | 1234 |
| Elenen | credential: 55383, paid: 7104, banned: 86657, foreign: 76443 |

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

Kanalların kendi sitelerinden: **18** kanal sağlam · **12** sorunlu (toplam 32 tanım, official_sources.json). Nasıl: sayfa = sayfa kodundan · tarayıcı = sayfa gerçek tarayıcıda açılıp yakalandı · sabit = kanalın kendi sunucusundaki sabit adres · hafıza = son sağlam adres.

<details><summary>Kanal kanal</summary>

| Kanal | Nasıl bulundu | Sonuç |
|---|---|---|
| 360 | — | ⚠️ sayfa kodunda adres yok |
| Beyaz TV | sayfa | ❌ adres bulundu ama yayın açılmadı (http 401) |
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
| TRT 3 | sabit | ❌ adres bulundu ama yayın açılmadı (connect) |
| TRT Arabi | sabit | ✅ 1/1 adres sağlam |
| TRT Avaz | sabit | ✅ 1/1 adres sağlam |
| TRT Belgesel | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
| TRT Diyanet Çocuk | sabit | ✅ 1/1 adres sağlam |
| TRT Genç | sabit | ❌ adres bulundu ama yayın açılmadı (http 403) |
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

- **TR-DİĞER:** 225
- **TR-YEREL:** 135
- **TR-MÜZİK:** 89
- **TR-HABER:** 84
- **TR-ULUSAL:** 70
- **TR-SPOR:** 53
- **TR-BELGESEL:** 41
- **TR-ÇOCUK:** 37
- **TR-DİNİ:** 19
- **TR-SİNEMA:** 9
- **TR-DİZİ:** 9

## En iyi 20 kanal (puan)

| Kanal | Puan | Sağlam kaynak | Çözünürlük | Açılış |
|---|---|---|---|---|
| Show TV | 100 | 6 | 1080p | 290 ms |
| Show Türk | 100 | 5 | 1080p | 194 ms |
| NOW TV | 100 | 6 | 1080p | 100 ms |
| TV8,5 | 100 | 6 | 1080p | 99 ms |
| Kanal 7 | 100 | 6 | 1080p | 100 ms |
| Kanal 7 Avrupa | 100 | 6 | 1080p | 158 ms |
| Teve2 | 100 | 6 | 1080p | 144 ms |
| 360 | 100 | 6 | 1080p | 143 ms |
| TV4 | 100 | 6 | 1080p | 99 ms |
| TV5 | 100 | 1 | 1080p | 551 ms |
| GZT TV | 100 | 2 | 1080p | 224 ms |
| Meltem TV | 100 | 6 | 1080p | 127 ms |
| Bi Kanal | 100 | 4 | 1080p | 184 ms |
| TYT Türk | 100 | 2 | 1080p | 142 ms |
| tabii TV | 100 | 5 | 1080p | 820 ms |
| Ton TV | 100 | 6 | 1080p | 251 ms |
| ATV ALANYA | 100 | 4 | 1080p | 277 ms |
| TRT ARABIA | 100 | 1 | 1080p | 382 ms |
| TRT NOSTALJİ | 100 | 1 | 1080p | 373 ms |
| TRT Arabi | 100 | 6 | 1080p | 51 ms |

## En verimli kaynaklar

- 244 sağlam · `https://raw.githubusercontent.com/YosemiteSam6/turkiye-iptv-m3u-m3u8/main/kanallar.m3u`
- 149 sağlam · `https://raw.githubusercontent.com/buharkentli009/turkije-iptv/main/Turkey-gecategoriseerd.m3u`
- 100 sağlam · `https://raw.githubusercontent.com/LaurenceBarness/turkce-iptv-listesi-2/main/242319.m3u`
- 94 sağlam · `official:https://www.bloomberght.com/tv`
- 91 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LVint%2B.m3u`
- 89 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal2.m3u`
- 88 sağlam · `https://raw.githubusercontent.com/mehmetey03/METV/refs/heads/main/ulusal3.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Tomas.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/Uno.m3u`
- 77 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/akcia.m3u`
- 66 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%203.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/OlDom/BaltTV/main/LV%2B.m3u`
- 64 sağlam · `https://raw.githubusercontent.com/raalbatros/iptv/HEAD/176.m3u`
- 63 sağlam · `https://gist.githubusercontent.com/mmmvural-ship-it/74d2288a312ebc4f230a58246368d4c7/raw/channels.json`
- 58 sağlam · `https://raw.githubusercontent.com/woodyytalo/playlist.canais.turcos/github/workflows/atualizar-logos.yml/Backup%201.m3u`

## Ölü/engelli nedenleri

- connect: 533
- http 403: 372
- timeout: 227
- http 404: 192
- radio: 143
- variant http 403: 86
- not media: 35
- http 421: 17
- http 500: 15
- vod: 13
- http 400: 13
- segment http 403: 10

_iptv-org ile zenginleştirilen kanal: 186_
