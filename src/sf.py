"""Station F 3D tour section: embeds stationf3d.html (iframe on the web, srcdoc offline)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))


def build():
    live = 'https://noderofcb-pixel.github.io/toshkent-lotlar-pasport/stationf_tour.html'
    src = 'stationf_tour.html' if os.environ.get('WEB') else live
    frame = f'<iframe class="sfi" src="{src}" title="Station F virtual tur" loading="lazy" allowfullscreen></iframe>'
    full = f'<a class="sfo" href="{src}" target="_blank" rel="noopener">To\'liq ekranda ochish ↗</a>'
    src2 = 'terminal_istanbul_tour.html' if os.environ.get('WEB') else live.replace('stationf_tour', 'terminal_istanbul_tour')
    frame2 = f'<iframe class="sfi" src="{src2}" title="Terminal Istanbul virtual tur" loading="lazy" allowfullscreen></iframe>'
    full2 = f'<a class="sfo" href="{src2}" target="_blank" rel="noopener">To\'liq ekranda ochish ↗</a>'
    return f'''<section class="campus sf" id="sf3d">
<div class="wrap">
<div class="sfh"><div><span class="eyebrow">Xorijiy tajriba · Parij</span><h2>Station F — virtual tur</h2>
<p>Dunyodagi eng yirik startap-kampus (Halle Freyssinet, 310 × 58 m, 34 000 m²): 5 nuqtali 360° tur, haqiqiy fotosuratlar, video turlar va 3D sxema.</p></div>{full}</div>
<div class="sfw">{frame}</div>
<p class="csrc">360° panoramalar Wikimedia Commons'dagi erkin litsenziyali suratlar asosida Higgsfield (AI) yordamida chizilgan — haqiqiy panorama emas. Fotolar: Wikimedia Commons (CC BY / CC BY-SA, mualliflar tur ichida ko'rsatilgan). Videolar: YouTube. Tur uchun internet kerak.</p>
</div>
</section>
<section class="campus sf" id="ti3d">
<div class="wrap">
<div class="sfh"><div><span class="eyebrow">Xorijiy tajriba · Istanbul</span><h2>Terminal Istanbul — virtual tur</h2>
<p>Sobiq Atatürk aeroporti terminallari o'rnida 200 000 m² dan ortiq startap-kampus: birinchi bosqich (5 000 m²) 2026-yil avgustida ochilgan, to'liq ishga tushirish — 2027-yil. 5 nuqtali 360° konsept-tur, binoning haqiqiy suratlari va videolar.</p></div>{full2}</div>
<div class="sfw">{frame2}</div>
<p class="csrc">Kampus hali to'liq qurilmagan: 360° panoramalar hozirgi terminal suratlari (Wikimedia Commons) asosida Higgsfield (AI) yordamida chizilgan konsept. Ma'lumotlar: Turkiya Sanoat va texnologiya vazirligi bayonotlari (Daily Sabah/AA, 02.08.2026). Videolar: YouTube.</p>
<div class="cdiv"><span>Savdoga chiqarilgan lotlar</span></div>
</div>
</section>'''


CSS = r'''
.sf{padding-top:36px}
.sfh{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:12px}
.sfh h2{font-size:28px;letter-spacing:-.02em;margin:2px 0 4px}
.sfh p{margin:0;font-size:14px;color:var(--mute);max-width:640px}
.sfo{font-size:13px;font-weight:600;color:var(--blue,#0071E3);white-space:nowrap}
.sfw{border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh1);background:#e9ecef;height:min(620px,72vh)}
.sfi{width:100%;height:100%;border:0;display:block}
@media (max-width:760px){.sfh{flex-direction:column;align-items:flex-start}.sfw{height:520px}}
'''
