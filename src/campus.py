"""Builds the Aviasozlar saroyi start-up campus section (Uzbek Latin) as an HTML fragment + CSS."""
import base64, html, json, os
E = html.escape
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'campus_img')

def img(name):
    if os.environ.get('WEB'):
        return 'campus_img/' + name + '.jpg'
    with open(os.path.join(D, name + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

FLOORS = [
    ('8', "Ma'muriy ofislar", "Yuqori qavatlar ma'muriy ofislarga ajratiladi.", ["Ma'muriy ofislar"], 'p8', []),
    ('7', "Ma'muriy ofislar", "Yuqori qavatlar ma'muriy ofislarga ajratiladi.", ["Ma'muriy ofislar"], 'p7', []),
    ('6', "Ma'muriy ofislar va venchur fondlar", "Yuqori qavatlar ma'muriy ofislarga ajratiladi. 6-qavatda venchur fondlar ofislari ham joylashadi.",
     ["Ma'muriy ofislar", "Venchur fondlar ofislari"], 'p6', []),
    ('5', "Yopiq tadbirlar uchun ivent-xoll", "Yopiq formatdagi tadbirlar va uchrashuvlar uchun alohida ivent-xoll.", ["Yopiq ivent-xoll"], 'p5', []),
    ('4', "Korporativ ofislar, akseleratorlar va kovorking",
     "Korporatsiyalar ofislari, akseleratorlar va kovorking qavati. Sobiq sport zali o'rnida ring, mini-fitnes va BeFit + Matcha zonasi tashkil etiladi.",
     ["Korporativ ofislar", "Akseleratorlar", "Kovorking", "Fitnes-zona: ring, mini-fitnes, BeFit + Matcha"], 'p4', ['f4r0', 'f4r1']),
    ('3', "Inkubatorlar va ta'lim zonalari",
     "Inkubatorlar, oliy ta'lim muassasalari (OTM) zonalari va maktab o'quvchilari uchun dasturlar qavati.",
     ["Inkubatorlar", "Maktab o'quvchilari zonasi (School 21, robototexnika kurslari va b.)", "OTM zonalari", "Markaziy zal balkoni"], 'p3', ['f3r0', 'f3r1']),
    ('2', "Kovorking va markaziy zal",
     "Mozaikali foyeda ochiq kovorking tashkil etiladi. Qavat markazida — markaziy zalning parteri va sahnasi.",
     ["Kovorking (mozaikali foye)", "Markaziy zal: parter", "Sahna"], 'p2', ['f2r0', 'f2r1', 'f2r2', 'f2r3']),
    ('1', "Kirish zonasi va xizmatlar",
     "Kampusning kirish zonasi. Chetlardagi kabinetlarda rezidentlar uchun One Stop Shop va boshqa xizmatlar joylashadi.",
     ["Kirish zonasi", "One Stop Shop va xizmatlar (banklar, IP va b.)", "Founder Cafe"], 'p1', ['f1r']),
    ('−1', "Quyi qavat: server xonasi va GPU-klasterlar",
     "Kampusning hisoblash infratuzilmasi: server xonasi, GPU-klasterlar va muhandislik tizimlari xonalari.",
     ["Server xonasi va GPU-klasterlar", "Monitoring va boshqaruv xonasi", "Elektr ta'minoti va sovutish"], 'p-1', ['f-1r']),
]

CAP_INFRA = [("20–25", "korporatsiyalar uchun ofislar"), ("15–20", "venchur fondlar uchun ofislar"),
             ("10–12", "akselerator va inkubatorlar ofisi"), ("6 + 3", "laboratoriyalar va sinov zonalari"),
             ("500 gacha", "startaplarning dasturlarda ishtiroki"), ("8–10", "universitetlar bilan hamkorlik loyihalari")]
CAP_IMPACT = [("1 500+", "yangi yaratiladigan startaplar"), ("10 000+", "yangi ish o'rinlari"),
              ("$400M+", "jalb qilinadigan investitsiyalar"), ("150+", "xorijiy bozorlardagi startaplar")]


def build():
    F = {}
    for k in ['cover', 'r1', 'r2', 'r3', 'site', 'aerial', 'facade', 'h1', 'h2', 'h3', 'stationf', 'terminal']:
        F[k] = img(k)
    floors_btn, floors_panel = [], []
    for i, (no, title, purpose, zones, plan, renders) in enumerate(FLOORS):
        on = ' on' if no == '1' else ''
        floors_btn.append(f'<button type="button" class="fl{on}" data-f="{i}" aria-pressed="{"true" if on else "false"}"><b>{E(no)}</b><span>{E(title)}</span></button>')
        rs = ''.join(f'<img loading="lazy" src="{img(r)}" alt="{E(title)} — vizualizatsiya">' for r in renders)
        zl = ''.join(f'<li><i>{j+1}</i>{E(z)}</li>' for j, z in enumerate(zones))
        floors_panel.append(f'''<div class="fp{on}" data-f="{i}">
<div class="fph"><span class="fno">{E(no)}{'' if no=='−1' else '-'}{'' if no=='−1' else 'qavat'}</span><h4>{E(title)}</h4><p>{E(purpose)}</p></div>
<div class="fpg"><figure class="plan"><img loading="lazy" src="{img(plan)}" alt="{E(no)}-qavat rejasi"><figcaption>Reja · raqamlar zonalarga mos</figcaption></figure>
<div class="fpz"><h5>Zonalar</h5><ol class="zl">{zl}</ol>{f'<div class="rs n{len(renders)}">{rs}</div>' if renders else ''}</div></div></div>''')
    cap_i = ''.join(f'<div class="cc"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in CAP_INFRA)
    cap_m = ''.join(f'<div class="cc"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in CAP_IMPACT)

    tabs = [('ov', "Umumiy ko'rinish"), ('cap', "Sig'im"), ('fl', 'Qavatlar'), ('hall', 'Markaziy zal'), ('bench', 'Xorijiy tajriba'), ('legal', 'Maqomi')]
    tabbar = ''.join(f'<button type="button" data-tab="{k}" class="{"on" if i==0 else ""}" role="tab" aria-selected="{"true" if i==0 else "false"}">{E(v)}</button>' for i, (k, v) in enumerate(tabs))
    return f'''<section class="campus" id="campus">
<div class="wrap">
<div class="cbox">
<div class="chero"><nav class="cnav"><a href="#campus" class="on" data-t="campus">Startap-kampus</a><a href="#eco" data-t="eco">Barqarorlik</a><a href="#sf3d" data-t="sf3d">Station F</a><a href="#ti3d" data-t="ti3d">Terminal Istanbul</a><a href="#lots" data-t="lots">Savdodagi lotlar</a></nav><img src="{F['cover']}" alt="Aviasozlar saroyi startap-kampusi: umumiy ko'rinish">
<div class="chcap"><div><span class="eyebrow">Konsepsiya</span><h2>Startap-kampus. Aviasozlar saroyi.</h2><p>Toshkent shahri, Yashnobod tumani, Aviasozlar ko'chasi, 28</p></div>
<div class="cstats">
<div><b>2,16 ga</b><span>yer uchastkasi</span></div>
<div><b>20 029 m²</b><span>umumiy maydon</span></div>
<div><b>16 659 m²</b><span>foydali maydon</span></div>
<div><b>9 qavat</b><span>−1…8</span></div>
</div></div><div class="ctabs" role="tablist" aria-label="Kampus bo'limlari">{tabbar}</div></div>


<div class="cpanes">

<div class="cpane on" data-tab="ov"><div class="crail" aria-label="Vizualizatsiyalar">
<figure><img loading="lazy" src="{F['r1']}" alt="Bosh kirish"><figcaption>Bosh kirish</figcaption></figure>
<figure><img loading="lazy" src="{F['r2']}" alt="Terrasa va tashqi zinapoya"><figcaption>Terrasa va tashqi zinapoya</figcaption></figure>
<figure class="tall"><img loading="lazy" src="{F['facade']}" alt="Fasad"><figcaption>Fasad</figcaption></figure>
<figure><img loading="lazy" src="{F['site']}" alt="Hudud"><figcaption>Hudud va obodonlashtirish</figcaption></figure>
<figure><img loading="lazy" src="{F['aerial']}" alt="Yer uchastkasi chegarasi"><figcaption>Yer uchastkasi chegarasi (shartli)</figcaption></figure>
</div></div>

<div class="cpane" data-tab="cap"><div class="cgrid">{cap_i}{cap_m.replace('class="cc"', 'class="cc dk"')}</div></div>

<div class="cpane" data-tab="fl"><div class="floors"><div class="fstack" role="group" aria-label="Qavatlar">{''.join(floors_btn)}</div><div class="fpanels">{''.join(floors_panel)}</div></div>
<p class="cnote">Sobiq repetitsiya va raqs zallari to'liq laboratoriyalarga ajratiladi.</p></div>

<div class="cpane" data-tab="hall"><div class="hall">
<div class="htxt"><h4>Kampusning asosiy sahnasi</h4><p>Binoning markazidagi sahnali katta zal zamonaviy ko'rinishda yangilanadi. Parter va sahna 2-qavatda, balkonlar 3- va 4-qavatlarda.</p>
<ul class="hfun"><li>Konferensiyalar va sammitlar</li><li>Demo Day va pitch-sessiyalar</li><li>Rasmiy tadbirlar va qabullar</li><li>Trening va ma'ruzalar</li></ul></div>
<div class="hgrid"><img loading="lazy" src="{F['h1']}" alt="Markaziy zal, konferensiya"><img loading="lazy" src="{F['h2']}" alt="Markaziy zal, pitch-sessiya"><img loading="lazy" src="{F['h3']}" alt="Markaziy zal sahnasi"></div>
</div></div>

<div class="cpane" data-tab="bench"><div class="bench">
<article><img loading="lazy" src="{F['stationf']}" alt="Station F, Parij"><div class="bb"><span class="eyebrow">Fransiya · Parij · 2017</span><h4>Station F</h4>
<p class="bp">Hamkorlar: OpenAI, Anthropic, Google, Microsoft, Meta</p>
<div class="bs"><div><b>34 000 m²</b><span>umumiy maydon</span></div><div><b>3 ga</b><span>kampus hududi</span></div><div><b>1 000+</b><span>startaplar</span></div><div><b>3</b><span>yakkashohlar</span></div></div></div></article>
<article><img loading="lazy" src="{F['terminal']}" alt="Terminal Istanbul"><div class="bb"><span class="eyebrow">Turkiya · Istanbul</span><h4>Terminal Istanbul</h4>
<p class="bp">Hamkorlar: Techstars, SSCI (Shanxay), GITEX</p>
<div class="bs"><div><b>200 000 m²</b><span>kampus maydoni, 2027</span></div><div><b>1 000+</b><span>startaplar, 2027</span></div></div></div></article>
</div></div>

<div class="cpane" data-tab="legal"><div class="legal">
<div class="lcard"><h5>Manzil</h5><p>Toshkent shahri, Yashnobod tumani, Aviasozlar ko'chasi, 28.</p><h5>Maqomi</h5><p>Noturar bino — Madaniyat va texnika saroyi. Yer uchastkasi ijara huquqida. Qo'shimcha bino — 340 m².</p></div>
<div class="lcard"><h5>Kadastr ko'chirmasi · 14.02.2025</h5>
<ol class="kad"><li><b>Yer uchastkasi</b><code>10:04:45:01:02:0006</code><span>Ijara shartnomasi 12.02.2025, № 66/25; huquq egasi — «Yashnobod tuman hokimiyati» DM</span></li>
<li><b>Asosiy bino</b><code>10:04:45:01:02:00006</code><span>20 028,77 m², shundan foydali — 16 658,90 m²; operativ boshqaruv</span></li>
<li><b>Qo'shimcha bino</b><code>10:04:45:01:02:00007</code><span>340 m², shundan foydali — 285 m²; operativ boshqaruv</span></li></ol></div>
</div></div>

</div>
<p class="csrc">Manba: «Startap-kampus konsepsiyasi. Aviasozlar saroyi» taqdimoti (v16). Vizualizatsiyalar konseptual.</p>
</div>
</div>
</section>'''


CSS = r'''
/* ===== Startap-kampus section (compact) ===== */
.campus{padding:16px 0 0}
.cbox{background:var(--card);border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh1)}
.cpanes{padding:20px 22px 4px}
.csrc{padding-bottom:18px}
.eyebrow{display:block;font-size:13px;font-weight:600;color:#BF4800}
.chero{position:relative;overflow:hidden;background:#111;height:460px}
.chero>img{width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block}
.chero::before{content:"";position:absolute;inset:0 0 auto;height:110px;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0));pointer-events:none;z-index:1}
.glass{background:rgba(30,30,32,.42);-webkit-backdrop-filter:saturate(180%) blur(18px);backdrop-filter:saturate(180%) blur(18px);border:.5px solid rgba(255,255,255,.22)}
.cnav{position:absolute;top:16px;left:50%;transform:translateX(-50%);z-index:3;display:flex;gap:2px;border-radius:999px;padding:3px;max-width:calc(100% - 24px);overflow-x:auto;scrollbar-width:none;background:rgba(30,30,32,.42);-webkit-backdrop-filter:saturate(180%) blur(18px);backdrop-filter:saturate(180%) blur(18px);border:.5px solid rgba(255,255,255,.22)}
.cnav a{font-size:13px;font-weight:500;color:rgba(255,255,255,.9);padding:7px 16px;border-radius:999px;text-decoration:none;white-space:nowrap;transition:background .2s}
.cnav a:hover{background:rgba(255,255,255,.12)}
.cnav a.on{background:#fff;color:var(--ink);font-weight:600}
.chcap{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:90px 28px 72px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.8));color:#fff;display:flex;justify-content:space-between;align-items:flex-end;gap:20px}
.chcap .eyebrow{color:#FFB77A}
.chcap h2{font-size:clamp(24px,3vw,34px);line-height:1.1;letter-spacing:-.025em;margin:4px 0 4px;font-weight:700}
.chcap p{margin:0;font-size:14px;color:rgba(255,255,255,.8)}
.cstats{display:flex;gap:8px;flex:none}
.cstats div{background:rgba(255,255,255,.14);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-radius:12px;padding:8px 12px;min-width:96px}
.cstats b{display:block;font-size:17px;font-weight:700;letter-spacing:-.015em;font-variant-numeric:tabular-nums}
.cstats span{display:block;font-size:11.5px;color:rgba(255,255,255,.75)}
.ctabs{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);z-index:3;display:flex;gap:2px;border-radius:12px;padding:3px;max-width:calc(100% - 24px);overflow-x:auto;scrollbar-width:none;background:rgba(30,30,32,.42);-webkit-backdrop-filter:saturate(180%) blur(18px);backdrop-filter:saturate(180%) blur(18px);border:.5px solid rgba(255,255,255,.22)}
.ctabs::-webkit-scrollbar,.cnav::-webkit-scrollbar{display:none}
.ctabs button{font:inherit;font-size:13px;font-weight:500;border:0;background:transparent;color:rgba(255,255,255,.9);padding:0 14px;height:34px;border-radius:9px;cursor:pointer;white-space:nowrap;transition:background .2s var(--ease),color .2s,transform .16s var(--ease)}
.ctabs button:hover{background:rgba(255,255,255,.12)}
.ctabs button.on{background:#fff;color:var(--ink);font-weight:600}
.ctabs button:active{transform:scale(.97)}
.cpane{display:none}.cpane.on{display:block;animation:fpin .22s var(--ease)}
@keyframes fpin{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
.crail{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 8px;scrollbar-width:thin}
.crail figure{margin:0;flex:none;width:340px;scroll-snap-align:start}
.crail figure.tall{width:170px}
.crail img{width:100%;height:220px;object-fit:cover;border-radius:var(--r-md);display:block}
.crail figcaption{font-size:12px;color:var(--mute);padding:6px 4px 0}
.cgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.cc{background:var(--card);border-radius:14px;padding:12px 14px;box-shadow:var(--sh1)}
.cc b{display:block;font-size:22px;font-weight:700;letter-spacing:-.02em}
.cc span{display:block;font-size:12.5px;color:var(--mute);line-height:1.3;margin-top:2px}
.cc.dk{background:var(--ink)}.cc.dk b{background:linear-gradient(90deg,#FFB77A,#FF7AA8 60%,#A58BFF);-webkit-background-clip:text;background-clip:text;color:transparent}.cc.dk span{color:rgba(255,255,255,.7)}
.floors{display:grid;grid-template-columns:210px 1fr;gap:16px;background:var(--card);border-radius:var(--r-lg);padding:16px;box-shadow:var(--sh1)}
.fstack{display:flex;flex-direction:column;gap:4px}
.fl{font:inherit;text-align:left;display:flex;align-items:center;gap:10px;border:0;background:var(--bg);border-radius:10px;padding:5px 10px;cursor:pointer;color:var(--ink);min-height:36px;transition:background .16s ease,transform .16s var(--ease)}
.fl:active{transform:scale(.98)}
.fl b{flex:none;width:28px;height:24px;border-radius:7px;display:grid;place-items:center;background:#fff;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.fl span{font-size:12px;line-height:1.25;color:var(--ink2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.fl.on{background:var(--ink)}.fl.on span{color:#fff}.fl.on b{background:#BF4800;color:#fff;box-shadow:none}
@media (hover:hover) and (pointer:fine){.fl:not(.on):hover{background:#EBEBEF}}
.fp{display:none}.fp.on{display:block;animation:fpin .22s var(--ease)}
.fph{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.fph .fno{font-size:12px;font-weight:600;color:#BF4800}
.fph h4{font-size:19px;letter-spacing:-.015em;margin:0;line-height:1.2}
.fph p{flex-basis:100%;margin:2px 0 0;color:var(--mute);font-size:13.5px}
.fpg{display:grid;grid-template-columns:1.2fr 1fr;gap:14px;align-items:start}
.plan{margin:0;background:#fff;border-radius:12px;border:.5px solid var(--line);padding:6px}
.plan img{width:100%;max-height:300px;object-fit:contain;display:block;border-radius:6px}
.plan figcaption{padding:4px 2px 0;font-size:11px}
.fpz h5{margin:0 0 4px;font-size:12px;color:var(--mute);font-weight:600}
.zl{list-style:none;padding:0;margin:0 0 10px}
.zl li{display:flex;gap:8px;align-items:center;padding:5px 0;border-top:.5px solid var(--line);font-size:13.5px}
.zl i{flex:none;width:20px;height:20px;border-radius:50%;background:#1D3E7A;color:#fff;font-style:normal;font-size:11px;font-weight:700;display:grid;place-items:center}
.rs{display:grid;gap:6px;grid-template-columns:repeat(4,1fr)}
.rs.n1{grid-template-columns:1fr}.rs.n2{grid-template-columns:1fr 1fr}
.rs img{width:100%;height:84px;object-fit:cover;border-radius:8px;display:block}
.rs.n1 img{height:150px}.rs.n2 img{height:110px}
.cnote{font-size:12.5px;color:var(--mute2);margin:8px 2px 0}
.hall{display:grid;grid-template-columns:300px 1fr;gap:16px;background:#000;color:#F5F5F7;border-radius:var(--r-lg);padding:18px}
.htxt h4{font-size:20px;margin:0 0 6px;letter-spacing:-.015em}.htxt p{font-size:13.5px;color:#A1A1A6;margin:0 0 10px}
.hfun{list-style:none;display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:0}
.hfun li{background:#1C1C1E;border-radius:999px;padding:5px 11px;font-size:12.5px}
.hgrid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.hgrid img{width:100%;height:190px;object-fit:cover;border-radius:12px;display:block}
.bench{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.bench article{display:grid;grid-template-columns:42% 1fr;background:var(--card);border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh1)}
.bench img{width:100%;height:100%;min-height:180px;object-fit:cover;display:block}
.bb{padding:14px 16px}.bb h4{font-size:20px;letter-spacing:-.015em;margin:2px 0}
.bp{margin:0 0 8px;color:var(--mute);font-size:12.5px}
.bs{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.bs div{background:var(--bg);border-radius:10px;padding:6px 9px}.bs b{display:block;font-size:15px}.bs span{font-size:11.5px;color:var(--mute)}
.legal{display:grid;grid-template-columns:1fr 1.7fr;gap:14px}
.lcard{background:var(--card);border-radius:var(--r-lg);padding:16px 18px;box-shadow:var(--sh1)}
.lcard h5{margin:0 0 2px;font-size:12px;color:var(--mute);font-weight:600}.lcard p{margin:0 0 10px;font-size:14px}
.kad{list-style:none;padding:0;margin:0}
.kad li{display:grid;grid-template-columns:120px 1fr;gap:0 12px;padding:7px 0;border-top:.5px solid var(--line);font-size:13px}
.kad b{grid-row:span 2}.kad code{font:600 12.5px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#1D3E7A}.kad span{color:var(--mute)}
.csrc{text-align:center;font-size:11.5px;color:var(--mute2);margin:12px 0 0}
.cdiv{display:flex;align-items:center;gap:16px;margin:28px 0 0;color:var(--mute);font-size:13px;font-weight:600}
.cdiv::before,.cdiv::after{content:"";flex:1;height:.5px;background:var(--line)}
@media (max-width:900px){.chero{height:520px}.chcap{flex-direction:column;align-items:flex-start;padding:80px 16px 66px}.cpanes{padding:16px 14px 4px}.cnav,.ctabs{left:12px;transform:none;max-width:calc(100% - 24px)}.cstats{flex-wrap:wrap}.cgrid{grid-template-columns:1fr 1fr}.floors,.fpg,.bench,.legal,.hall{grid-template-columns:1fr}.bench article{grid-template-columns:1fr}.fstack{flex-direction:row;flex-wrap:wrap}.fl span{display:none}.hgrid img{height:140px}}
@media print{.campus{display:none!important}}
'''

JS = r'''
document.querySelectorAll('.ctabs button').forEach(b=>b.onclick=()=>{const k=b.dataset.tab,s=b.closest('section');
 s.querySelectorAll('.ctabs button').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});
 s.querySelectorAll('.cpane').forEach(p=>p.classList.toggle('on',p.dataset.tab===k));});
document.querySelectorAll('.cnav a').forEach(a=>a.addEventListener('click',e=>{const el=document.getElementById(a.dataset.t);if(!el)return;e.preventDefault();el.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'','#'+a.dataset.t);}));
document.querySelectorAll('.fl').forEach(b=>b.onclick=()=>{const f=b.dataset.f;
 document.querySelectorAll('.fl').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});
 document.querySelectorAll('.fp').forEach(p=>p.classList.toggle('on',p.dataset.f===f));});
'''
