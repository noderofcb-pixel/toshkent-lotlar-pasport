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

    return f'''<section class="campus" id="campus">
<div class="wrap">
<nav class="cnav"><a href="#campus" class="on" data-t="campus">Startap-kampus</a><a href="#lots" data-t="lots">Savdodagi lotlar</a></nav>
<div class="chero"><img src="{F['cover']}" alt="Aviasozlar saroyi startap-kampusi: umumiy ko'rinish">
<div class="chcap"><span class="eyebrow">Konsepsiya</span><h2>Startap-kampus.<br>Aviasozlar saroyi.</h2><p>Toshkent shahri, Yashnobod tumani, Aviasozlar ko'chasi, 28</p></div></div>

<div class="cstats">
<div><b>21 622 m²</b><span>yer uchastkasi · 2,16 ga</span></div>
<div><b>20 029 m²</b><span>asosiy bino, umumiy maydon</span></div>
<div><b>16 659 m²</b><span>asosiy bino, foydali maydon</span></div>
<div><b>9 qavat</b><span>−1 dan 8-qavatgacha</span></div>
<div><b>340 m²</b><span>qo'shimcha bino</span></div>
</div>

<div class="crail" aria-label="Vizualizatsiyalar">
<figure><img loading="lazy" src="{F['r1']}" alt="Bosh kirish, vizualizatsiya"><figcaption>Bosh kirish</figcaption></figure>
<figure><img loading="lazy" src="{F['r2']}" alt="Tashqi zinapoya va terrasa"><figcaption>Terrasa va tashqi zinapoya</figcaption></figure>
<figure class="tall"><img loading="lazy" src="{F['facade']}" alt="Fasad"><figcaption>Fasad</figcaption></figure>
<figure><img loading="lazy" src="{F['site']}" alt="Hudud, yuqoridan ko'rinish"><figcaption>Hudud va obodonlashtirish</figcaption></figure>
<figure><img loading="lazy" src="{F['aerial']}" alt="Yer uchastkasi chegarasi"><figcaption>Yer uchastkasi chegarasi (shartli)</figcaption></figure>
</div>

<div class="cblock">
<div class="ctitle"><span class="eyebrow">Kampus sig'imi va rezidentlar</span><h3>Bir binoda butun ekotizim.</h3></div>
<div class="cgrid">{cap_i}</div>
<div class="cimpact">{cap_m}</div>
</div>

<div class="cblock">
<div class="ctitle"><span class="eyebrow">Qavatlar bo'yicha funksiyalar</span><h3>Qavatni tanlang.</h3><p class="csub">Sobiq repetitsiya va raqs zallari to'liq laboratoriyalarga ajratiladi.</p></div>
<div class="floors"><div class="fstack" role="group" aria-label="Qavatlar">{''.join(floors_btn)}</div><div class="fpanels">{''.join(floors_panel)}</div></div>
</div>
</div>

<div class="chall"><div class="wrap">
<div class="ctitle dark"><span class="eyebrow">Markaziy zal</span><h3>Kampusning asosiy sahnasi.</h3>
<p class="csub">Binoning markazidagi sahnali katta zal zamonaviy ko'rinishda yangilanadi. Parter va sahna 2-qavatda, balkonlar 3- va 4-qavatlarda.</p></div>
<div class="hgrid"><img loading="lazy" src="{F['h1']}" alt="Markaziy zal, konferensiya"><img loading="lazy" src="{F['h2']}" alt="Markaziy zal, pitch-sessiya"><img loading="lazy" class="tall" src="{F['h3']}" alt="Markaziy zal sahnasi"></div>
<ul class="hfun"><li>Konferensiyalar va sammitlar</li><li>Demo Day va pitch-sessiyalar</li><li>Rasmiy tadbirlar va qabullar</li><li>Trening va ma'ruzalar</li></ul>
</div></div>

<div class="wrap">
<div class="cblock">
<div class="ctitle"><span class="eyebrow">Xorijiy namunalar</span><h3>Xorijiy tajriba.</h3></div>
<div class="bench">
<article><img loading="lazy" src="{F['stationf']}" alt="Station F, Parij"><div class="bb"><span class="eyebrow">Fransiya · Parij · 2017</span><h4>Station F</h4>
<p class="bp">Hamkorlar: OpenAI, Anthropic, Google, Microsoft, Meta</p>
<div class="bs"><div><b>34 000 m²</b><span>umumiy maydon</span></div><div><b>3 ga</b><span>kampus hududi</span></div><div><b>1 000+</b><span>startaplar</span></div><div><b>3</b><span>yakkashohlar</span></div></div></div></article>
<article><img loading="lazy" src="{F['terminal']}" alt="Terminal Istanbul"><div class="bb"><span class="eyebrow">Turkiya · Istanbul</span><h4>Terminal Istanbul</h4>
<p class="bp">Hamkorlar: Techstars, SSCI (Shanxay), GITEX</p>
<div class="bs"><div><b>200 000 m²</b><span>kampus maydoni, 2027</span></div><div><b>1 000+</b><span>kampusdagi startaplar, 2027</span></div></div></div></article>
</div></div>

<div class="cblock">
<div class="ctitle"><span class="eyebrow">Manzil va maqomi</span><h3>Yer va bino maqomi.</h3></div>
<div class="legal">
<div class="lcard"><h5>Manzil</h5><p>Toshkent shahri, Yashnobod tumani, Aviasozlar ko'chasi, 28.</p><h5>Maqomi</h5><p>Noturar bino — Madaniyat va texnika saroyi. Yer uchastkasi ijara huquqida.</p></div>
<div class="lcard"><h5>Kadastr ko'chirmasi · 14.02.2025</h5>
<ol class="kad"><li><b>Yer uchastkasi</b><code>10:04:45:01:02:0006</code><span>Ijara shartnomasi 12.02.2025, № 66/25; huquq egasi — «Yashnobod tuman hokimiyati» DM</span></li>
<li><b>Asosiy bino</b><code>10:04:45:01:02:00006</code><span>20 028,77 m², shundan foydali — 16 658,90 m²; operativ boshqaruv</span></li>
<li><b>Qo'shimcha bino</b><code>10:04:45:01:02:00007</code><span>340 m², shundan foydali — 285 m²; operativ boshqaruv</span></li></ol></div>
</div>
<p class="csrc">Manba: «Startap-kampus konsepsiyasi. Aviasozlar saroyi» taqdimoti (v16). Vizualizatsiyalar konseptual.</p>
</div>
</div>
<div class="wrap"><div class="cdiv"><span>Savdoga chiqarilgan lotlar</span></div></div>
</section>'''


CSS = r'''
/* ===== Startap-kampus section ===== */
.campus{padding:20px 0 0}
.cnav{display:flex;justify-content:center;gap:4px;margin:8px auto 22px;background:var(--fill);border-radius:999px;padding:3px;width:max-content}
.cnav a{font-size:13px;font-weight:500;color:var(--ink);padding:6px 16px;border-radius:999px;text-decoration:none}
.cnav a.on{background:#fff;box-shadow:0 1px 1px rgba(0,0,0,.04),0 3px 8px rgba(0,0,0,.12);font-weight:600}
.eyebrow{display:block;font-size:14px;font-weight:600;color:#BF4800;letter-spacing:0}
.chero{position:relative;border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh2);background:#111;aspect-ratio:16/8}
.chero img{width:100%;height:100%;object-fit:cover;display:block}
.chcap{position:absolute;left:0;right:0;bottom:0;padding:120px 48px 40px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.72));color:#fff}
.chcap .eyebrow{color:#FFB77A}
.chcap h2{font-size:clamp(34px,5vw,60px);line-height:1.04;letter-spacing:-.03em;margin:8px 0 10px;font-weight:700}
.chcap p{margin:0;font-size:18px;color:rgba(255,255,255,.8)}
.cstats{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:18px 0 0}
.cstats div{background:var(--card);border-radius:var(--r-md);padding:18px;box-shadow:var(--sh1)}
.cstats b{display:block;font-size:26px;font-weight:700;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.cstats span{display:block;font-size:12.5px;color:var(--mute);margin-top:4px;line-height:1.35}
.crail{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:22px 2px 10px;margin:0 -2px;scrollbar-width:thin}
.crail figure{margin:0;flex:none;width:min(520px,78%);scroll-snap-align:start}
.crail figure.tall{width:min(300px,52%)}
.crail img{width:100%;height:340px;object-fit:cover;border-radius:var(--r-md);display:block;box-shadow:var(--sh1)}
.crail figcaption{font-size:13px;color:var(--mute);padding:8px 4px 0}
.cblock{margin:56px 0 0}
.ctitle{text-align:center;margin-bottom:26px}
.ctitle h3{font-size:clamp(30px,4vw,44px);line-height:1.08;letter-spacing:-.028em;margin:6px 0 0;font-weight:700}
.csub{color:var(--mute);font-size:17px;margin:10px auto 0;max-width:640px}
.cgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.cc{background:var(--card);border-radius:var(--r-md);padding:20px 22px;box-shadow:var(--sh1)}
.cc b{display:block;font-size:30px;font-weight:700;letter-spacing:-.025em}
.cc span{display:block;font-size:14px;color:var(--mute);margin-top:2px}
.cimpact{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:12px}
.cimpact .cc{background:var(--ink);color:#fff}
.cimpact .cc b{font-size:34px;background:linear-gradient(90deg,#FFB77A,#FF7AA8 60%,#A58BFF);-webkit-background-clip:text;background-clip:text;color:transparent}
.cimpact .cc span{color:rgba(255,255,255,.7)}
.floors{display:grid;grid-template-columns:260px 1fr;gap:20px;background:var(--card);border-radius:var(--r-lg);padding:22px;box-shadow:var(--sh1)}
.fstack{display:flex;flex-direction:column;gap:6px}
.fl{font:inherit;text-align:left;display:flex;align-items:center;gap:12px;border:0;background:var(--bg);border-radius:12px;padding:9px 12px;cursor:pointer;color:var(--ink);min-height:44px;transition:background .16s ease,transform .16s var(--ease)}
.fl:active{transform:scale(.98)}
.fl b{flex:none;width:34px;height:28px;border-radius:8px;display:grid;place-items:center;background:#fff;font-size:14px;font-weight:700;font-variant-numeric:tabular-nums;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.fl span{font-size:13px;line-height:1.3;color:var(--ink2)}
.fl.on{background:var(--ink)}.fl.on span{color:#fff}.fl.on b{background:#BF4800;color:#fff;box-shadow:none}
@media (hover:hover) and (pointer:fine){.fl:not(.on):hover{background:#EBEBEF}}
.fp{display:none}.fp.on{display:block;animation:fpin .25s var(--ease)}
@keyframes fpin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.fph .fno{font-size:13px;font-weight:600;color:#BF4800}
.fph h4{font-size:28px;letter-spacing:-.022em;margin:4px 0 6px;line-height:1.12}
.fph p{margin:0 0 16px;color:var(--mute);font-size:15px}
.fpg{display:grid;grid-template-columns:1.25fr 1fr;gap:18px;align-items:start}
.plan{margin:0;background:#fff;border-radius:var(--r-md);border:.5px solid var(--line);padding:10px}
.plan img{width:100%;display:block;border-radius:8px}
.fpz h5{margin:0 0 8px;font-size:13px;color:var(--mute);font-weight:600}
.zl{list-style:none;padding:0;margin:0 0 14px}
.zl li{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-top:.5px solid var(--line);font-size:14.5px}
.zl i{flex:none;width:22px;height:22px;border-radius:50%;background:#1D3E7A;color:#fff;font-style:normal;font-size:12px;font-weight:700;display:grid;place-items:center}
.rs{display:grid;gap:8px}.rs.n2,.rs.n4{grid-template-columns:1fr 1fr}
.rs img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;display:block}
.rs.n1 img{aspect-ratio:16/11}
.chall{background:#000;color:#F5F5F7;margin:64px 0 0;padding:64px 0}
.ctitle.dark .csub{color:#A1A1A6}.ctitle.dark .eyebrow{color:#FFB77A}
.hgrid{display:grid;grid-template-columns:1fr 1fr .7fr;gap:14px}
.hgrid img{width:100%;height:360px;object-fit:cover;border-radius:var(--r-md);display:block}
.hfun{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:10px;padding:0;margin:26px 0 0}
.hfun li{background:#1C1C1E;color:#F5F5F7;border-radius:999px;padding:9px 16px;font-size:14px}
.bench{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.bench article{background:var(--card);border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh1)}
.bench img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.bb{padding:22px 24px 24px}.bb h4{font-size:28px;letter-spacing:-.022em;margin:4px 0 4px}
.bp{margin:0 0 14px;color:var(--mute);font-size:14px}
.bs{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:10px}
.bs div{background:var(--bg);border-radius:12px;padding:10px 12px}.bs b{display:block;font-size:18px;letter-spacing:-.015em}.bs span{font-size:12px;color:var(--mute)}
.legal{display:grid;grid-template-columns:1fr 1.6fr;gap:20px}
.lcard{background:var(--card);border-radius:var(--r-lg);padding:24px 26px;box-shadow:var(--sh1)}
.lcard h5{margin:0 0 4px;font-size:13px;color:var(--mute);font-weight:600}.lcard p{margin:0 0 16px;font-size:15.5px}
.kad{list-style:none;padding:0;margin:0;counter-reset:k}
.kad li{display:grid;grid-template-columns:140px 1fr;gap:2px 14px;padding:12px 0;border-top:.5px solid var(--line);font-size:14px}
.kad b{grid-row:span 2}.kad code{font:600 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#1D3E7A}.kad span{color:var(--mute)}
.csrc{text-align:center;font-size:12px;color:var(--mute2);margin:18px 0 0}
.cdiv{display:flex;align-items:center;gap:16px;margin:64px 0 0;color:var(--mute);font-size:14px;font-weight:600}
.cdiv::before,.cdiv::after{content:"";flex:1;height:.5px;background:var(--line)}
@media (max-width:900px){.cstats{grid-template-columns:repeat(2,1fr)}.cgrid,.cimpact{grid-template-columns:1fr 1fr}.floors,.fpg,.bench,.legal,.hgrid{grid-template-columns:1fr}.fstack{flex-direction:row;flex-wrap:wrap}.fl span{display:none}.chcap{padding:80px 22px 22px}.hgrid img{height:240px}}
@media print{.campus{display:none!important}}
'''

JS = r'''
document.querySelectorAll('.cnav a').forEach(a=>a.addEventListener('click',e=>{const el=document.getElementById(a.dataset.t);if(!el)return;e.preventDefault();el.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'','#'+a.dataset.t);}));
document.querySelectorAll('.fl').forEach(b=>b.onclick=()=>{const f=b.dataset.f;
 document.querySelectorAll('.fl').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});
 document.querySelectorAll('.fp').forEach(p=>p.classList.toggle('on',p.dataset.f===f));});
'''
