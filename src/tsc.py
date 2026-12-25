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
 ('A', "Shimoliy korpus", '100 × 12 m', '6', '≈7 200 m²', "Kovorking, akseleratorlar, startap va venchur fond ofislari", "1-qavat qabul va ochiq kovorking · 2-qavat kovorking · 3-qavat akselerator va inkubatorlar · 4–5-qavat startap ofislari · 6-qavat venchur fondlar · tomda shisha «focus» paviloni"),
 ('B', "Markaziy korpus (Forum)", '55 × 43 m', '3', '≈7 100 m²', "Atrium, ochiq ish makoni, kofe-launj, ustaxonalar", "Forum-atrium va munozara zinapoyasi · ochiq ish makoni · kofe-launj · muzokara xonalari va qo'ng'iroq kabinalari · prototiplash ustaxonalari · yozgi terrasa"),
 ('C', "G'arbiy blok", '39 × 17 m', '3', '≈2 000 m²', "Mediamarkaz va investorlar klubi", "Studiya va xromakey · podkast va efir · montaj · trening xonalari · investorlar launji · kengash zali"),
 ('D', "Sharqiy korpus", '96 × 14 m', '5 + minora', '≈6 700 m²', "Laboratoriyalar, o'quv auditoriyalari, korporatsiyalar ofislari", "IoT va AI laboratoriyalari · ko'rgazma · auditoriyalar · korporatsiyalar ofislari · server va GPU-zona · 7 qavatli zinapoya minorasi"),
 ('E', "Shisha zal", '≈30 × 49 m', '1 (9,5 m)', '≈1 500 m²', "Pitch, Demo Day va taqdimotlar zali", "Sahna va LED ekran · hakamlar stoli · ≈600 o'rin · foye va networking · kofe-bar · tomda PV-soyabon"),
 ('F', "Xizmatlar korpusi", '≈27 × 16 m', '3', '≈1 300 m²', "One Stop Shop, direksiya, VIP-muzokaralar", "One Stop Shop · banklar va intellektual mulk xizmatlari · direksiya · rezidentlarga ko'mak · VIP-muzokaralar · IT Park xizmat nuqtasi"),
]
CAP = [('8,15 ga', "hudud (xarita o'lchovi, shartli)"), ('20–25', 'korporatsiyalar ofislari'), ('15–20', 'venchur fondlar ofislari'), ('10–12', 'akselerator va inkubatorlar'), ('6 + 3', 'laboratoriya va sinov zonalari'), ('8–10', 'universitetlar bilan loyihalar'),
       ('500 gacha', 'startap dasturlarda bir vaqtda'), ('1 500+', 'yangi startaplar'), ('150+', 'xorijiy bozorlarga chiqqan startaplar'), ('10 000+', "yangi ish o'rinlari"), ('$400 mln+', 'jalb qilinadigan investitsiyalar')]
GAL = [('evening', 'Kampus kechqurun', 'Markaziy maydon va A korpus'), ('aerial', 'Tepadan', "Quyosh panelli tomlar, avtoturargoh soyaboni"), ('plaza', 'Markaziy maydon', "Yoritilgan yo'laklar, soyabonlar"),
       ('facade', 'Fasad', "Station F uslubidagi katta romli oynalar"), ('forum', 'E · Shisha zal', "Pitch va Demo Day: sahna, LED ekran, ≈600 o'rin"), ('coworking', 'A · Kovorking', 'Ochiq ish joylari va jamoa xonalari'),
       ('stairhall', 'B · Forum', 'Atrium va munozara zinapoyasi'), ('labs', 'D · Laboratoriyalar', 'Robototexnika va IoT'), ('media', 'C · Mediamarkaz', 'Studiya va xromakey'),
       ('glasshouse', 'E · Foye', 'Networking zonasi'), ('vip', 'F · VIP-muzokaralar', 'Investorlar bilan uchrashuvlar'), ('roof', 'Tom terrasasi', "D korpus tomida"), ('quay', "Anhor sohili", "Suv ustidagi sahna va tribuna")]
CMP = [('aerial', 'Tepadan'), ('street', "Ko'cha tomondan"), ('gate', 'Kirish va avtoturargoh'), ('palace', "G'arbiy blok"), ('roof', 'Tomlar'), ('garden', "Bog'")]
ENERGY = [
 ("Soya", "Janub va g'arbda yog'och lamellar, sharqda jalyuzilar, pitch zali ustida PV-soyabon"),
 ("Qobiq", "Low-E ikki kamerali oynalar, tom izolyatsiyasi, germetik birikmalar"),
 ("Tungi sovutish", "Yozda tunda avtomatik ochiladigan derazalar, Forumda ikki qatlamli shisha «mo'ri» effekti"),
 ("Issiqlik nasoslari", "Gaz o'rniga: qishda isitadi, yozda sovutadi"),
 ("Quyosh PV", "Barcha tomlarda, ~670 kVt (modeldagi taxminiy hisob)"),
 ("Aqlli boshqaruv", "Harakat datchiklari va BMS: yorug'lik, ventilyatsiya, soya bir tizimda"),
]

def build():
    W = os.environ.get('WEB')
    m3d = 'kampus3d.html?v=c' if W else LIVE + 'kampus3d.html?v=c'
    tabs = [('viz', 'Vizualizatsiya'), ('cmp', 'Avval / keyin'), ('m3d', '3D model'), ('bld', 'Binolar'), ('cap', "Sig'im"), ('en', 'Energiya')]
    tabbar = ''.join(f'<button type="button" data-tab="{k}" class="{"on" if i==0 else ""}" role="tab" aria-selected="{"true" if i==0 else "false"}">{E(v)}</button>' for i, (k, v) in enumerate(tabs))
    full = (lambda n: 'tsc_img/' + n + '.jpg') if W else (lambda n: LIVE + 'tsc_img/' + n + '.jpg')
    viz = ''.join(f'<figure class="tv{" big" if i==0 else ""}"><img src="{img("g_"+n if i==0 else "g_"+n+"_t")}" alt="{E(t)}" loading="lazy" data-i="{i}" data-full="{full("g_"+n)}"><figcaption><b>{E(t)}</b>{E(c)}</figcaption></figure>' for i, (n, t, c) in enumerate(GAL))
    cbtn = ''.join(f'<button type="button" data-c="{n}" class="{"on" if i==0 else ""}">{E(t)}</button>' for i, (n, t) in enumerate(CMP))
    csrc = {n: [img('c_'+n+'_now'), img('c_'+n+'_concept')] for n, _ in CMP} if not W else None
    c0 = CMP[0][0]
    rows = ''.join(f'<tr><td><i>{a}</i></td><td><b>{E(n)}</b><small>{E(f)}</small><details><summary>Zonalar</summary><p>{E(z)}</p></details></td><td class="num">{E(s)}</td><td class="num">{E(q)}</td><td class="num">{E(m)}</td></tr>' for a, n, s, q, m, f, z in BLD)
    cap = ''.join(f'<div class="{"r" if i>5 else ""}"><b>{E(a)}</b><span>{E(b)}</span></div>' for i, (a, b) in enumerate(CAP))
    en = ''.join(f'<li><b>{i+1}. {E(t)}</b><span>{E(d)}</span></li>' for i, (t, d) in enumerate(ENERGY))
    import json
    cjs = json.dumps(csrc) if csrc else 'null'
    return f'''<section class="campus tsc" id="tsc"><div class="wrap">
<div class="cbox">
<div class="chero">{NAV}<img src="{img('g_evening')}" alt="Tashkent Startup Campus konsepsiyasi">
<div class="chcap"><div><span class="eyebrow">Yangi loyiha · Konsepsiya, 2-tahrir</span><h2>Tashkent Startup Campus</h2><p>Mavjud binolar saqlanadi: fasad, tom, interyer va hudud yangilanadi. Islom Karimov ko'chasi, Anhor sohili.</p></div>
<div class="cstats"><div><b>6</b><span>bino</span></div><div><b>~27 000 m²</b><span>umumiy maydon</span></div><div><b>~600</b><span>o'rinli pitch zali</span></div><div><b>~670 kVt</b><span>quyosh PV</span></div></div></div>
<div class="ctabs" role="tablist" aria-label="Loyiha bo'limlari">{tabbar}</div></div>
<div class="cpanes">
<div class="cpane on" data-tab="viz"><div class="tvg">{viz}</div><p class="t3n">Vizualizatsiyalar konseptual. Rasmni bosing — to'liq o'lchamda, ← → bilan varaqlang.</p></div>
<div class="cpane" data-tab="cmp"><div class="tcb">{cbtn}</div>
<div class="tcmp" style="--at:50%"><img class="tc0" src="{img('c_'+c0+'_concept')}" alt="Konsepsiya"><div class="tct"><img class="tc1" src="{img('c_'+c0+'_now')}" alt="Mavjud holat"></div><div class="tcl"><span>‹ ›</span></div><em class="l">Mavjud holat</em><em class="r">Konsepsiya</em><input type="range" min="0" max="100" value="50" aria-label="Avval va keyin"></div></div>
<div class="cpane" data-tab="m3d"><div class="t3d"><iframe data-src="{m3d}" title="Kampus 3D modeli" loading="lazy" allowfullscreen></iframe></div>
<p class="t3n">Aylantiring, binoni bosing, «Mavjud / Konsepsiya / Loyiha» va «Kun / Tun» rejimlarini almashtiring, «Yurish» bilan ichkariga kiring. <a href="{m3d}" target="_blank" rel="noopener">To'liq ekranda ochish ↗</a></p></div>
<div class="cpane" data-tab="bld"><table class="ttab"><thead><tr><th></th><th>Bino va vazifasi</th><th>O'lcham</th><th>Qavat</th><th>Maydon</th></tr></thead><tbody>{rows}</tbody></table>
<p class="t3n">O'tish yo'laklari: A–D 17 × 5 m (yer sathida), A–B tunnel 10 × 3 m. Maydonlar tashqi o'lcham × qavatlar bo'yicha taxminiy.</p></div>
<div class="cpane" data-tab="cap"><div class="tkg">{cap}</div><p class="t3n">Ko'k raqamlar — maqsadli ko'rsatkichlar (1-tahrirdan); erishish muddati va hisob-kitobi belgilanishi lozim.</p></div>
<div class="cpane" data-tab="en"><ul class="ten">{en}</ul></div>
</div></div></div></section>
<div class="tlb" id="tlb"><img alt=""><button class="tlp" aria-label="Oldingi">‹</button><button class="tln" aria-label="Keyingi">›</button></div>
<script>
(()=>{{const s=document.getElementById('tsc'),lb=document.getElementById('tlb'),li=lb.querySelector('img');
const G=[...s.querySelectorAll('.tv img')];let k=0;const show=i=>{{k=(i+G.length)%G.length;li.src=G[k].dataset.full;lb.classList.add('on');}};
G.forEach((g,i)=>g.onclick=()=>show(i));
lb.onclick=e=>{{if(e.target.closest('.tlp')){{show(k-1);return}}if(e.target.closest('.tln')){{show(k+1);return}}lb.classList.remove('on')}};
addEventListener('keydown',e=>{{if(!lb.classList.contains('on'))return;if(e.key==='ArrowLeft')show(k-1);else if(e.key==='ArrowRight')show(k+1);else if(e.key==='Escape')lb.classList.remove('on')}});
const C={cjs},cm=s.querySelector('.tcmp'),r=cm.querySelector('input');
r.oninput=()=>cm.style.setProperty('--at',r.value+'%');
s.querySelectorAll('.tcb button').forEach(b=>b.onclick=()=>{{s.querySelectorAll('.tcb button').forEach(x=>x.classList.toggle('on',x===b));const n=b.dataset.c;
cm.querySelector('.tc0').src=C?C[n][1]:'tsc_img/c_'+n+'_concept.jpg';cm.querySelector('.tc1').src=C?C[n][0]:'tsc_img/c_'+n+'_now.jpg';}});
s.querySelectorAll('.ctabs button').forEach(b=>b.addEventListener('click',()=>{{if(b.dataset.tab==='m3d'){{const f=s.querySelector('.t3d iframe');if(!f.src)f.src=f.dataset.src;}}}}));}})();
</script>'''

CSS = r'''
.tsc{padding-top:16px}
.tvg{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.tv.big{grid-column:span 2;grid-row:span 2}
.tv{position:relative;margin:0;border-radius:14px;overflow:hidden;background:#000}
.tv.big{grid-row:span 2}
.tv img{display:block;width:100%;height:100%;object-fit:cover;aspect-ratio:16/10;cursor:zoom-in;transition:transform .5s cubic-bezier(.23,1,.32,1)}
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
@media (max-width:820px){.tv.big{grid-column:span 2;grid-row:auto}.ten{grid-template-columns:1fr}.ttab th:nth-child(3),.ttab td:nth-child(3){display:none}}
.ttab details{margin-top:4px}.ttab summary{font-size:12px;color:var(--blue);cursor:pointer;list-style:none}.ttab summary::-webkit-details-marker{display:none}.ttab summary::before{content:'+ '}.ttab details[open] summary::before{content:'− '}
.ttab details p{font-size:12.5px;color:var(--mute);line-height:1.45;margin:4px 0 0;white-space:normal}
.tcb{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}
.tcb button{font:inherit;font-size:13px;font-weight:600;border:0;border-radius:999px;padding:7px 14px;background:var(--fill,rgba(0,0,0,.05));color:var(--ink);cursor:pointer;transition:background .15s}
.tcb button.on{background:var(--ink);color:#fff}
.tcmp{position:relative;border-radius:14px;overflow:hidden;aspect-ratio:16/10;max-height:72vh;width:100%;background:#000;user-select:none}
.tcmp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tct{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--at)) 0 0)}
.tcl{position:absolute;top:0;bottom:0;left:var(--at);width:2px;margin-left:-1px;background:#fff;pointer-events:none}
.tcl span{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:40px;height:40px;border-radius:50%;background:#fff;color:#111;display:grid;place-items:center;font-weight:700;font-size:14px;box-shadow:0 2px 10px rgba(0,0,0,.3)}
.tcmp em{position:absolute;top:12px;font-style:normal;font-size:12px;font-weight:700;color:#fff;background:rgba(0,0,0,.5);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);padding:4px 10px;border-radius:999px;pointer-events:none}
.tcmp em.l{left:12px}.tcmp em.r{right:12px}
.tcmp input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.tkg{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.tkg div{background:var(--fill,rgba(0,0,0,.04));border-radius:12px;padding:14px}
.tkg b{display:block;font-size:22px;font-weight:700;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.tkg .r b{color:var(--blue)}
.tkg span{font-size:12.5px;color:var(--mute);line-height:1.35;display:block;margin-top:3px}
.tlb button{position:absolute;top:50%;transform:translateY(-50%);width:52px;height:72px;border:0;background:rgba(255,255,255,.12);color:#fff;font-size:34px;cursor:pointer;border-radius:10px}
.tlb .tlp{left:16px}.tlb .tln{right:16px}
@media (max-width:820px){.tv figcaption{font-size:0;padding:22px 10px 8px}.tv figcaption b{font-size:13px;margin:0}.tvg{grid-template-columns:1fr 1fr}.tkg{grid-template-columns:1fr 1fr}.ttab th:nth-child(5),.ttab td:nth-child(5){display:none}}
@media print{.tsc{display:none!important}}
'''
