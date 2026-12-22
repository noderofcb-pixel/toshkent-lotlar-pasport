# Toshkent: savdodagi lotlar grafik pasporti

Toshkent shahrida e-auksion.uz orqali savdoga chiqarilgan davlat aktivlari (bino maydoni 500 m² va undan katta, 63 ta lot) bo'yicha grafik pasportlar. Sahifaning tepasida «Aviasozlar saroyi» startap-kampus konsepsiyasi joylashgan.

**Ochiq havola:** https://noderofcb-pixel.github.io/toshkent-lotlar-pasport/

Saytdagi lot suratlari va xaritalar e-auksion.uz va Yandex'dan internet orqali yuklanadi. Startap-kampus rasmlari `campus_img/` papkasida.

## Sahifa tarkibi

- **Startap-kampus (Aviasozlar saroyi):** asosiy ko'rsatkichlar, vizualizatsiyalar, kampus sig'imi, qavatlar bo'yicha interaktiv rejalar, markaziy zal, xorijiy tajriba (Station F, Terminal Istanbul), kadastr ma'lumotlari.
- **Savdodagi lotlar:**
  - Yandex xaritasi fonida lotlar, metro bekatlari va IT yo'nalishidagi OTMlar;
  - tuman, savdo holati va qidiruv bo'yicha filtrlar;
  - OTMga yoki metroga yaqinlik, qiymat va tartib raqami bo'yicha saralash.
- **Har bir lot pasporti:**
  - suratlar galereyasi;
  - qiymat va maydonlar;
  - ikkita xarita: yaqin ko'rinish hamda eng yaqin metro va OTMgacha masofa;
  - piyoda yurish vaqti;
  - e-auksion.uz'dagi savdo holati.
- **Chop etish:** har bir pasport bitta A4 sahifaga chiqadi (63 bet).

## Ma'lumot manbalari

| Ma'lumot | Manba |
| --- | --- |
| Lotlar ro'yxati, qiymat, maydon | `src/data/Savdoda.xlsx` |
| Koordinata, suratlar, savdo holati | e-auksion.uz (19.12.2026, 17:40 holatiga) |
| Metro bekatlari (49), OTMlar (62) | OpenStreetMap, 2026 yil dekabr |
| Xaritalar | Yandex Static Maps |
| Startap-kampus | «Startap-kampus konsepsiyasi. Aviasozlar saroyi» taqdimoti (v16) |

Masofalar to'g'ri chiziq bo'yicha hisoblangan. Piyoda yurish vaqti taxminiy: masofa × 1,3 ÷ 80 m/daqiqa.

## Qayta yig'ish

```bash
WEB=1 OUT=index.html python3 src/build.py   # sayt versiyasi
python3 src/build.py                      # internetsiz versiya (src/emb/ kerak)
```

Skript `src/template.html` va `src/data/` asosida `index.html` faylini yaratadi.

- `src/emb/lotlar_suratlar.json` va `src/emb/lotlar_xaritalar.json` mavjud bo'lsa, suratlar va xaritalar sahifa ichiga joylanadi.
- Bu fayllar bo'lmasa, sahifa suratlar va xaritalarni internetdan yuklaydi.
- Bu ikki fayl hajmi katta (~37 MB) bo'lgani uchun repozitoriyga kiritilmagan.

## Tuzilma

```
index.html            tayyor sahifa (GitHub Pages)
campus_img/           startap-kampus rasmlari
src/build.py          sahifani yig'uvchi skript
src/template.html     dizayn va interaktivlik (HTML/CSS/JS)
src/campus.py         startap-kampus bo'limi
src/data/             lotlar, savdo holati, metro va OTM ma'lumotlari
```
