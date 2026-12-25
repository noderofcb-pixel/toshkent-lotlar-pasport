"""Tashkent Startup Campus concept section (first on the page): renders, 3D model, buildings, energy."""
import base64, html, os
E = html.escape
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tsc_img')
LIVE = 'https://noderofcb-pixel.github.io/toshkent-lotlar-pasport/'

def img(name):
    if os.environ.get('WEB'):
        return 'tsc_img/' + name + '.jpg'
    with open(os.path.join(D, name + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

NAV = ('<nav class="cnav"><a href="#tsc" class="on" data-t="tsc">TSC konsepsiya</a><a href="#campus" data-t="campus">Aviasozlar saroyi</a>'
       '<a href="#sf3d" data-t="sf3d">Station F</a><a href="#ti3d" data-t="ti3d">Terminal Istanbul</a><a href="#acc" data-t="acc">Akseleratorlar</a><a href="#lots" data-t="lots">Savdodagi lotlar</a></nav>')

BLD = [
 ('A', "Kovorking bloki", '100 × 12 m', '6', "Ochiq ish joylari, jamoa xonalari; tomda shisha «focus room» paviloni"),
 ('B', "Forum", '55 × 43 m', '3', "Markaziy atrium, munozara zinapoyasi (150–200 o'rin), galereyalar, qabul"),
 ('C', "Kafe va dam olish", '39 × 17 m', '3', "Hovliga ochiq kafe, lounge, pergolali tom terrasasi"),
 ('D', "Laboratoriyalar", '96 × 14 m', '5', "Maker-qavat, apparat laboratoriyasi, investor ofislari"),
 ('E', "Pitch va taqdimot zali", '~30 × 49 m', '1 (9,5 m)', "Sahna, LED ekran, hakamlar stoli, ~620 o'rin"),
 ('F', "Mentorlar va xizmatlar", '~27 × 16 m', '3', "Mentorlar, yuridik va buxgalteriya xizmatlari, IT Park xizmat nuqtasi"),
]
ENERGY = [
 ("Soya", "Janub va g'arbda yog'och lamellar, sharqda jalyuzilar, pitch zali ustida PV-soyabon"),
 ("Qobiq", "Low-E ikki kamerali oynalar, tom izolyatsiyasi, germetik birikmalar"),
 ("Tungi sovutish", "Yozda tunda avtomatik ochiladigan derazalar, Forumda ikki qatlamli shisha «mo'ri» effekti"),
 ("Issiqlik nasoslari", "Gaz o'rniga: qishda isitadi, yozda sovutadi"),
 ("Quyosh PV", "Barcha tomlarda, ~670 kVt (modeldagi taxminiy hisob)"),
 ("Aqlli boshqaruv", "Harakat datchiklari va BMS: yorug'lik, ventilyatsiya, soya bir tizimda"),
]

def build():
    m3d = 'kampus3d.html?v=c' if os.environ.get('WEB') else LIVE + 'kampus3d.html?v=c'
    tabs = [('viz', 'Vizualizatsiya'), ('m3d', '3D model'), ('bld', 'Binolar'), ('en', 'Energiya')]
    tabbar = ''.join(f'<button type="button" data-tab="{k}" class="{"on" if i==0 else ""}" role="tab" aria-selected="{"true" if i==0 else "false"}">{E(v)}</button>' for i, (k, v) in enumerate(tabs))
    shots = [('aerial', 'Kampus tepadan', "Tiklangan beton ramkalar, quyosh panelli tomlar, yog'och minoralar va obodonlashtirilgan hovli"),
             ('ablok', 'A blok — kovorking', "Station F uslubidagi baland oynalar, janubiy yog'och lamellar, tomdagi shisha pavilon"),
             ('forum', 'Forum — B bino ichi', "Uch qavatli atrium, munozara zinapoyasi, galereyalar va PV-jalyuzili tom chirog'i")]
    viz = ''.join(f'<figure class="tv{" big" if i==0 else ""}"><img src="{img(n)}" alt="{E(t)}" loading="lazy" data-full="{img(n)}"><span class="aib">AI-vizualizatsiya</span><figcaption><b>{E(t)}</b>{E(c)}</figcaption></figure>' for i, (n, t, c) in enumerate(shots))
    rows = ''.join(f'<tr><td><i>{a}</i></td><td><b>{E(n)}</b><small>{E(r)}</small></td><td class="num">{E(s)}</td><td class="num">{E(f)}</td></tr>' for a, n, s, f, r in BLD)
    en = ''.join(f'<li><b>{i+1}. {E(t)}</b><span>{E(d)}</span></li>' for i, (t, d) in enumerate(ENERGY))
    return f'''<section class="campus tsc" id="tsc"><div class="wrap">
<div class="cbox">
<div class="chero">{NAV}<img src="{img('aerial')}" alt="Tashkent Startup Campus konsepsiyasi">
<div class="chcap"><div><span class="eyebrow">Yangi loyiha · Konsepsiya</span><h2>Tashkent Startup Campus</h2><p>Station F (Wilmotte) va Blavatnik (Herzog &amp; de Meuron) tajribasi: mavjud binolar saqlanadi, markazda Forum.</p></div>
<div class="cstats"><div><b>6</b><span>bino</span></div><div><b>~27 000 m²</b><span>umumiy maydon</span></div><div><b>~620</b><span>o'rinli pitch zali</span></div><div><b>~670 kVt</b><span>quyosh PV</span></div></div></div>
<div class="ctabs" role="tablist" aria-label="Loyiha bo'limlari">{tabbar}</div></div>
<div class="cpanes">
<div class="cpane on" data-tab="viz"><div class="tvg">{viz}</div></div>
<div class="cpane" data-tab="m3d"><div class="t3d"><iframe data-src="{m3d}" title="Kampus 3D modeli" loading="lazy" allowfullscreen></iframe></div>
<p class="t3n">Aylantiring, binoni bosing, «Mavjud / Konsepsiya / Loyiha» va «Kun / Tun» rejimlarini almashtiring, «Yurish» bilan ichkariga kiring. <a href="{m3d}" target="_blank" rel="noopener">To'liq ekranda ochish ↗</a></p></div>
<div class="cpane" data-tab="bld"><table class="ttab"><thead><tr><th></th><th>Bino va vazifasi</th><th>O'lcham</th><th>Qavat</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="cpane" data-tab="en"><ul class="ten">{en}</ul></div>
</div></div></div></section>
<div class="tlb" id="tlb"><img alt=""></div>
<script>
(()=>{{const s=document.getElementById('tsc'),lb=document.getElementById('tlb');
s.querySelectorAll('.tv img').forEach(i=>i.onclick=()=>{{lb.querySelector('img').src=i.dataset.full;lb.classList.add('on');}});lb.onclick=()=>lb.classList.remove('on');
s.querySelectorAll('.ctabs button').forEach(b=>b.addEventListener('click',()=>{{if(b.dataset.tab==='m3d'){{const f=s.querySelector('.t3d iframe');if(!f.src)f.src=f.dataset.src;}}}}));}})();
</script>'''

CSS = r'''
.tsc{padding-top:16px}
.tvg{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:auto auto;gap:12px}
.tv{position:relative;margin:0;border-radius:14px;overflow:hidden;background:#000}
.tv.big{grid-row:span 2}
.tv img{display:block;width:100%;height:100%;object-fit:cover;aspect-ratio:16/9;cursor:zoom-in;transition:transform .5s cubic-bezier(.23,1,.32,1)}
@media (hover:hover) and (pointer:fine){.tv:hover img{transform:scale(1.02)}}
.tv figcaption{position:absolute;left:0;right:0;bottom:0;padding:28px 14px 12px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.72));color:#fff;font-size:12.5px;line-height:1.4}
.tv figcaption b{display:block;font-size:14px;margin-bottom:2px}
.aib{position:absolute;top:10px;left:10px;font-size:10.5px;font-weight:600;color:#fff;background:rgba(0,0,0,.45);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);padding:3px 8px;border-radius:999px}
.t3d{position:relative;height:min(640px,70vh);border-radius:14px;overflow:hidden;background:#0a0b0f}
.t3d iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.t3n{font-size:12.5px;color:var(--mute);margin:10px 2px 4px}.t3n a{color:var(--blue);text-decoration:none}
.ttab{width:100%;border-collapse:collapse;font-size:13.5px}
.ttab th{text-align:left;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--mute);padding:8px 10px;border-bottom:.5px solid var(--line)}
.ttab td{padding:10px;border-bottom:.5px solid var(--line);vertical-align:middle}
.ttab td i{font-style:normal;display:grid;place-items:center;width:28px;height:28px;border-radius:8px;background:var(--ink);color:#fff;font-weight:700;font-size:13px}
.ttab td b{display:block}.ttab td small{color:var(--mute);font-size:12px}
.ttab td.num{white-space:nowrap;font-variant-numeric:tabular-nums}
.ten{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.ten li{background:var(--fill,rgba(0,0,0,.04));border-radius:12px;padding:12px 14px}
.ten b{display:block;font-size:14px;margin-bottom:4px}.ten span{font-size:12.5px;color:var(--mute);line-height:1.4}
.tlb{position:fixed;inset:0;z-index:60;background:rgba(0,0,0,.9);display:none;align-items:center;justify-content:center;cursor:zoom-out}
.tlb.on{display:flex}.tlb img{max-width:95vw;max-height:90vh;border-radius:10px}
@media (max-width:820px){.tvg{grid-template-columns:1fr}.tv.big{grid-row:auto}.ten{grid-template-columns:1fr}.ttab th:nth-child(3),.ttab td:nth-child(3){display:none}}
@media print{.tsc{display:none!important}}
'''
