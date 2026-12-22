"""Station F 3D tour section: embeds stationf3d.html (iframe on the web, srcdoc offline)."""
import html, os
HERE = os.path.dirname(os.path.abspath(__file__))


def build():
    if os.environ.get('WEB'):
        frame = '<iframe class="sfi" src="stationf3d.html" title="Station F 3D tur" loading="lazy" allowfullscreen></iframe>'
        full = '<a class="sfo" href="stationf3d.html" target="_blank" rel="noopener">To\'liq ekranda ochish ↗</a>'
    else:
        doc = open(os.path.join(HERE, '..', 'stationf3d.html'), encoding='utf-8').read()
        frame = f'<iframe class="sfi" srcdoc="{html.escape(doc)}" title="Station F 3D tur" loading="lazy" allowfullscreen></iframe>'
        full = ''
    return f'''<section class="campus sf" id="sf3d">
<div class="wrap">
<div class="sfh"><div><span class="eyebrow">Xorijiy tajriba · Parij</span><h2>Station F — 3D tur</h2>
<p>Dunyodagi eng yirik startap-kampus: Halle Freyssinet binosi, 310 × 58 m, 34 000 m². Share, Create va Chill zonalari bo'ylab tur.</p></div>{full}</div>
<div class="sfw">{frame}</div>
<p class="csrc">Sxematik model: o'lchamlar va zonalar ochiq manbalar (Wilmotte & Associés, Station F, Architizer) asosida; ichki jihozlar shartli. 3D uchun internet kerak (three.js).</p>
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
