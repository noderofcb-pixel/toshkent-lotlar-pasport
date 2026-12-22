"""Builds the 'Konstitutsiyaviy sud binosi' object section (Uzbek Latin). Reuses the campus section CSS."""
import base64, html, os
E = html.escape
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ks_img')


def img(name):
    if os.environ.get('WEB'):
        return 'ks_img/' + name + '.jpg'
    with open(os.path.join(D, name + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


LAT, LON = 41.310224, 69.261488
METRO = [("Kosmonavtlar", 624), ("O'zbekiston", 702), ("Mustaqillik maydoni", 957)]
OTM = [("Botir Zokirov nomidagi estrada san'ati instituti", 622),
       ("Toshkent davlat iqtisodiyot universiteti", 1015),
       ("Toshkent davlat yuridik universiteti", 1380)]


def walk(m):
    return round(m * 1.3 / 80)


def build():
    F = {k: img(k) for k in ['facade', 'avenue', 'hist1964', 'sat', 'ctx']}
    tabs = [('ks-ov', "Umumiy ko'rinish"), ('ks-hist', 'Tarix va arxitektura'), ('ks-loc', 'Joylashuv'), ('ks-legal', 'Maqomi')]
    tabbar = ''.join(f'<button type="button" data-tab="{k}" class="{"on" if i == 0 else ""}" role="tab" aria-selected="{"true" if i == 0 else "false"}">{E(v)}</button>' for i, (k, v) in enumerate(tabs))

    def rows(items, icon):
        return ''.join(f'<li><span class="kn">{i + 1}</span><span class="kt">{E(n)}</span><b>{d:,} m</b><em>~{walk(d)} daq. piyoda</em></li>'.replace(',', ' ') for i, (n, d) in enumerate(items))

    ymap = f'https://yandex.uz/maps/-/CXhJJDlk'
    return f'''<section class="campus ks" id="ks">
<div class="wrap">
<div class="chero"><img src="{F['facade']}" alt="Konstitutsiyaviy sud binosi, Islom Karimov ko'chasi 41/1 (2026)">
<div class="chcap"><div><span class="eyebrow">Yangi obyekt</span><h2>Konstitutsiyaviy sud binosi.</h2><p>Toshkent shahri, Islom Karimov ko'chasi, 41/1 · Anhor kanali bo'yi</p></div>
<div class="cstats">
<div><b>1964</b><span>qurilgan yili</span></div>
<div><b>7 qavat</b><span>ma'muriy blok</span></div>
<div><b>624 m</b><span>metro «Kosmonavtlar»</span></div>
<div><b>622 m</b><span>eng yaqin OTM</span></div></div></div></div>

<div class="ctabs" role="tablist" aria-label="Obyekt bo'limlari">{tabbar}</div>
<div class="cpanes">

<div class="cpane on" data-tab="ks-ov"><div class="crail" aria-label="Suratlar">
<figure><img loading="lazy" src="{F['facade']}" alt="Bosh fasad, Islom Karimov ko'chasidan"><figcaption>Bosh fasad, Islom Karimov ko'chasidan (2026)</figcaption></figure>
<figure><img loading="lazy" src="{F['avenue']}" alt="Islom Karimov ko'chasi, Toshkent Siti tomon"><figcaption>Islom Karimov ko'chasi, Toshkent Siti tomon (2026)</figcaption></figure>
<figure><img loading="lazy" src="{F['hist1964']}" alt="Bino 1960-yillarda"><figcaption>Ma'muriy blok va majlislar zali, 1960-yillar</figcaption></figure>
<figure><img loading="lazy" src="{F['sat']}" alt="Sun'iy yo'ldosh surati"><figcaption>Sun'iy yo'ldosh surati</figcaption></figure>
</div></div>

<div class="cpane" data-tab="ks-hist"><div class="hall">
<div class="htxt"><h4>Sovet modernizmi namunasi</h4>
<p>Sobiq O'zbekiston Kommunistik partiyasi Markaziy Qo'mitasi binosi 1964-yilda O'zSSRning 40 yilligiga bag'ishlab qurilgan. Bino Islom Karimov prospekti bo'ylab, Anhor bo'yidagi eski qal'a devori ustida joylashgan.</p>
<ul class="hfun">
<li>Yetti qavatli ma'muriy blok va pastroq majlislar zali korpusi; ikkalasi 2-qavatdagi shisha o'tish yo'lagi bilan tutashgan</li>
<li>Me'morlar: V. Berezin, Yu. Xaldeyev, A. Feynleyb, S. Ishanxo'jayev, R. Bleze, Yu. Zakirov; muhandislar: E. Lenneshmidt, A. Asanov</li>
<li>Sovet davrida 6-qavatda Sh. Rashidovning ish xonasi joylashgan</li>
<li>Mustaqillikning dastlabki yillarida — I. Karimovning ish joyi (Oqsaroy qurilgunga qadar) va Prezident apparati</li>
<li>Hozir — Konstitutsiyaviy sud; 60 yildan ortiq vaqt davomida tashqi ko'rinishi deyarli o'zgarmagan</li></ul></div>
<div class="hgrid ksg"><img loading="lazy" src="{F['hist1964']}" alt="Bino 1960-yillarda"></div>
</div></div>

<div class="cpane" data-tab="ks-loc"><div class="legal">
<div class="lcard"><h5>Eng yaqin metro bekatlari</h5><ol class="ksl">{rows(METRO, 'm')}</ol>
<h5>Eng yaqin oliy ta'lim muassasalari</h5><ol class="ksl">{rows(OTM, 'u')}</ol>
<p class="cnote">To'g'ri chiziq bo'yicha masofa; piyoda vaqti ×1,3 koeffitsiyent bilan hisoblangan. Koordinatalar: {LAT}, {LON}. <a href="{ymap}" target="_blank" rel="noopener">Yandex Xaritada ochish</a></p></div>
<div class="lcard"><img class="ksm" loading="lazy" src="{F['ctx']}" alt="Joylashuv xaritasi: obyekt, metro va OTMlar">
<p class="cnote">Qizil — obyekt; ko'k 1–3 — metro; yashil 4–6 — OTM. Qo'shnilar: Strategik islohotlar agentligi, Prezident apparati ishlar boshqarmasi, Tashqi ishlar vazirligi, Anhor kanali va Ilmiy-ma'rifiy majmua.</p></div>
</div></div>

<div class="cpane" data-tab="ks-legal"><div class="legal">
<div class="lcard"><h5>Manzil</h5><p>Toshkent shahri, Islom Karimov ko'chasi, 41/1. OpenStreetMap ma'lumotiga ko'ra — Yakkasaroy tumani, Yunus Rajabiy MFY hududi.</p>
<h5>Hozirgi foydalanuvchi</h5><p>O'zbekiston Respublikasi Konstitutsiyaviy sudi. Bino majmuasining qolgan qismida boshqa davlat tashkilotlari joylashgan.</p></div>
<div class="lcard"><h5>Huquqiy asos</h5><p>Prezidentning 2025-yil 19-dekabrdagi «Konstitutsiyaviy sud faoliyatini yanada takomillashtirish va zamonaviy raqamli texnologiyalarni joriy etishga doir chora-tadbirlar to'g'risida»gi farmoni: Vazirlar Mahkamasi 2026-yil 1-martgacha Konstitutsiyaviy sudni alohida binoga joylashtirish, uni rekonstruksiya qilish va jihozlash bo'yicha hukumat qarorini qabul qiladi.</p>
<h5>Aniqlanishi kerak</h5><p>Yer uchastkasi va bino maydoni, kadastr raqami, balansda saqlovchi va bo'shatish muddati ochiq manbalarda e'lon qilinmagan — kadastr ko'chirmasi so'raladi.</p></div>
</div></div>

</div>
<p class="csrc">Manbalar: Toshkent shahar hokimiyati sayti (tashkent.uz, «Konstitutsiyaviy sud binosi»), kun.uz (19.12.2025), Yandex Xaritalar (panorama 2026, xarita), OpenStreetMap.</p>
<div class="cdiv"><span>Savdoga chiqarilgan lotlar</span></div>
</div>
</section>'''


CSS = r'''
.ks{padding-top:36px}
.ksg img{grid-column:1/-1;height:auto!important;aspect-ratio:auto}
.ksl{list-style:none;margin:6px 0 14px;padding:0;display:grid;gap:6px}
.ksl li{display:grid;grid-template-columns:24px 1fr auto;column-gap:10px;align-items:baseline;font-size:14px}
.ksl .kn{width:22px;height:22px;border-radius:50%;background:var(--fill);font-size:12px;font-weight:600;display:grid;place-items:center}
.ksl b{font-variant-numeric:tabular-nums}
.ksl em{grid-column:2/-1;font-style:normal;font-size:12px;color:var(--mute)}
.ksm{width:100%;border-radius:12px;display:block}
.lcard a{color:var(--blue,#0071E3)}
'''
