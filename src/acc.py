"""Akseleratorlar: Station F programs + accelerator terms database (style: terms-database table)."""
from html import escape as E

SF_SRC = "https://stationf.co/programs"
TERMS_SRC = "https://maccelerator.la/en/blog/news-2/accelerator-terms-database/"

# Station F programs: (name, operator/desc, category)
SFP = [
 ("Founders", "Station F flagman dasturi, erta bosqich", "Station F"),
 ("F/ai", "AI kompaniyalari markazi, faqat tavsiya bilan", "Station F"),
 ("Fighters", "Diplomsiz, noan'anaviy asoschilar", "Station F"),
 ("Landing", "Dastur tanlashdan oldingi zona", "Station F"),
 ("Meta", "Ochiq kodli AI, Hugging Face bilan", "Big Tech"),
 ("Microsoft", "GenAI: GitHub, Mistral, Nvidia", "Big Tech"),
 ("Cisco", "Agentic AI", "Big Tech"),
 ("Huawei", "Sanoat, chakana savdo, elektromobil", "Big Tech"),
 ("TikTok", "Onlayn xavfsizlik", "Big Tech"),
 ("Thales", "Ishonchli va suveren texnologiyalar", "Korporativ"),
 ("LVMH", "La Maison des Startups — luxury", "Korporativ"),
 ("L'Oréal", "Beauty tech", "Korporativ"),
 ("BNP Paribas B!Up", "Fintex, insurtex", "Korporativ"),
 ("Sanofi", "Farmatsevtikada AI", "Korporativ"),
 ("Care Forward", "Doctolib, AP-HP, Roche — sog'liq", "Korporativ"),
 ("PSG Labs", "Sport", "Korporativ"),
 ("Havas", "Adtech, martech", "Korporativ"),
 ("TotalEnergies On", "Elektr energetikasi", "Korporativ"),
 ("Cegid", "Mahsulot va AI", "Korporativ"),
 ("Moove Lab", "Mobillik va avto", "Korporativ"),
 ("Lab RH x Deel", "HR tech", "Korporativ"),
 ("ShakeUp Factory", "Oziq-ovqat", "Korporativ"),
 ("Ville de Demain", "Shahar infratuzilmasi", "Korporativ"),
 ("Marble", "Climate deeptech studiyasi", "Korporativ"),
 ("Future of Tourism", "AlUla x Galeries Lafayette", "Korporativ"),
 ("Lab Quantique", "Kvant hisoblash", "Korporativ"),
 ("HEC", "Biznes-maktab inkubatori", "Universitet"),
 ("INSEAD Launchpad", "Global miqyosga chiqish", "Universitet"),
 ("ESSEC", "Bitiruvchilar startaplari", "Universitet"),
 ("EDHEC", "«Responsible by design»", "Universitet"),
 ("EM Lyon", "Biznes-maktab inkubatori", "Universitet"),
 ("CentraleSupélec 21st", "Muhandislik maktabi", "Universitet"),
 ("Télécom Paris", "IPP tarmog'i", "Universitet"),
 ("Ponts et Chaussées", "Muhandislik maktabi", "Universitet"),
 ("Paris 1 x IAE", "Ijtimoiy mas'uliyat", "Universitet"),
 ("42", "Dasturlash maktabi", "Universitet"),
 ("KOSME", "Janubiy Koreya → Yevropa", "Xalqaro"),
 ("India AI", "Hindiston AI → Yevropa", "Xalqaro"),
 ("UM6P", "Yevropa ↔ Afrika", "Xalqaro"),
 ("Pioneers", "Station F → Silicon Valley", "Xalqaro"),
]

# Terms: (program, check text, check $k for sort or None, equity text, equity % or None, fees, region)
T = [
 ("Y Combinator", "$500k ($125k + $375k)", 500, "7% ($125k uchun)", 7, "Yo'q", "AQSh"),
 ("Techstars", "$220k ($20k + $200k)", 220, "≥5% + SAFE", 5, "Yo'q", "AQSh"),
 ("a16z speedrun", "$1M gacha", 1000, "10% ($500k uchun)", 10, "Yo'q", "AQSh"),
 ("South Park Commons", "$1M ($400k + $600k)", 1000, "7% ($400k uchun)", 7, "Yo'q", "AQSh"),
 ("Neo Residency", "$750k + $450k kredit", 750, "Belgilanmagan", None, "—", "AQSh"),
 ("Entrepreneur First", "$250k gacha", 250, "8% (birinchi $125k)", 8, "Yo'q", "Yevropa/AQSh"),
 ("500 Global", "$150k", 150, "6%", 6, "~$37.5k ushlanadi", "AQSh"),
 ("SOSV", "~$550k (o'rtacha)", 550, "10%+", 10, "Ko'rsatilmagan", "AQSh"),
 ("PearX", "$250k – $2M", 250, "—", None, "Yo'q", "AQSh"),
 ("gener8tor", "$100k", 100, "7.5%", 7.5, "Ko'rsatilmagan", "AQSh"),
 ("ERA (NYC)", "$150k", 150, "6%", 6, "—", "AQSh"),
 ("Berkeley SkyDeck", "$210k", 210, "7.5%", 7.5, "$7.5k", "AQSh"),
 ("AngelPad", "$120k + kreditlar", 120, "~7%", 7, "Ko'rsatilmagan", "AQSh"),
 ("Alchemist", "~$30k (sof)", 30, "~5%", 5, "O'qish to'lovi chegiriladi", "AQSh"),
 ("AI Grant", "$250k + $600k kredit", 250, "Belgilanmagan", None, "Yo'q", "AQSh"),
 ("Betaworks Camp", "$500k gacha", 500, "—", None, "Yo'l xarajati sizdan", "AQSh"),
 ("LAUNCH", "$125k", 125, "7%", 7, "E'lon qilinmagan", "AQSh"),
 ("43North", "$1M (5 g'olibga)", 1000, "5%", 5, "Yo'q", "AQSh"),
 ("Startupbootcamp", "EUR 25k xarajatlar", 25, "8% (2024)", 8, "Ko'rsatilmagan", "Yevropa"),
 ("Station F Founders", "Standart investitsiya yo'q", 0, "0%", 0, "Joy EUR 259/oy dan", "Yevropa"),
 ("Founder Institute", "Pul yo'q", 0, "2.5% varrant", 2.5, "$799–1 199", "Global"),
 ("MassChallenge", "Naqd sovrinlar", 0, "0%", 0, "Yo'q", "Global"),
 ("Plug and Play", "Standart chek yo'q", 0, "0%", 0, "Yo'q", "Global"),
 ("NVIDIA Inception", "Yo'q", 0, "0%", 0, "Yo'q", "Global"),
 ("StartX", "Ko'rsatilmagan", 0, "0%", 0, "Yo'q", "AQSh"),
]


def _cpp(k, e):
    if not k or not e:
        return None
    return k / e  # $k per 1%


def build():
    cats = ["Barchasi", "Station F", "Big Tech", "Korporativ", "Universitet", "Xalqaro"]
    chips = ''.join(f'<button type="button" class="{"on" if i==0 else ""}" data-c="{E(c)}">{E(c)} <span>{len(SFP) if i==0 else sum(1 for p in SFP if p[2]==c)}</span></button>' for i, c in enumerate(cats))
    pills = ''.join(f'<div class="ap" data-c="{E(c)}"><b>{E(n)}</b><span>{E(d)}</span></div>' for n, d, c in SFP)
    rows = []
    for p, ck, k, eq, e, fee, reg in T:
        zero = e == 0
        cls = ' class="sfrow"' if p.startswith("Station F") else ''
        eqh = f'<span class="eq{" z" if zero else ""}">{E(eq)}</span>' if eq != '—' else '<i>—</i>'
        rows.append(f'<tr data-k="{k if k is not None else -1}" data-e="{e if e is not None else -1}"{cls}>'
                    f'<td><b>{E(p)}</b><small>{E(reg)}</small></td><td class="num">{E(ck)}</td>'
                    f'<td>{eqh}</td><td class="fee">{E(fee)}</td></tr>')
    return f'''<section class="accl" id="acc"><div class="wrap">
<div class="ahd"><div><span class="eyebrow">Akseleratorlar · 2026</span><h2>Dasturlar va ularning shartlari</h2></div>
<div class="aseg" role="tablist"><button type="button" class="on" data-v="sf">Station F dasturlari <span>{len(SFP)}</span></button><button type="button" data-v="tm">Shartlar bazasi <span>{len(T)}</span></button></div></div>
<div class="acard">
<div class="av on" data-v="sf"><div class="achips">{chips}</div><div class="agrid">{pills}</div>
<a class="asrc" href="{SF_SRC}" target="_blank" rel="noopener">stationf.co/programs ↗</a></div>
<div class="av" data-v="tm"><div class="atw"><table class="at"><thead><tr>
<th data-s="n">Dastur</th><th data-s="k">Investitsiya</th><th data-s="e">Ulush</th><th>To'lovlar</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<div class="anote"><span class="eq z">0%</span> ulush olmaydi · <i>—</i> e'lon qilinmagan · ustun nomini bosib saralang
<a class="asrc" href="{TERMS_SRC}" target="_blank" rel="noopener">M Accelerator, 2026 ↗</a></div></div>
</div></div></section>
<script>
(()=>{{const s=document.getElementById('acc');
s.querySelectorAll('.aseg button').forEach(b=>b.onclick=()=>{{s.querySelectorAll('.aseg button').forEach(x=>x.classList.toggle('on',x===b));s.querySelectorAll('.av').forEach(v=>v.classList.toggle('on',v.dataset.v===b.dataset.v))}});
s.querySelectorAll('.achips button').forEach(b=>b.onclick=()=>{{s.querySelectorAll('.achips button').forEach(x=>x.classList.toggle('on',x===b));const c=b.dataset.c;s.querySelectorAll('.ap').forEach(p=>p.hidden=!(c==='Barchasi'||p.dataset.c===c))}});
const tb=s.querySelector('.at tbody');let last=null,dir=1;
s.querySelectorAll('.at th[data-s]').forEach(th=>th.onclick=()=>{{const k=th.dataset.s;dir=(last===k)?-dir:(k==='n'?1:-1);last=k;
s.querySelectorAll('.at th').forEach(x=>x.classList.remove('up','dn'));th.classList.add(dir>0?'up':'dn');
[...tb.rows].sort((a,b)=>k==='n'?dir*a.cells[0].innerText.localeCompare(b.cells[0].innerText):dir*(parseFloat(a.dataset[k])-parseFloat(b.dataset[k]))).forEach(r=>tb.appendChild(r))}});}})();
</script>'''


CSS = r'''
.accl{padding:24px 0 0}
.ahd{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin:0 0 12px;flex-wrap:wrap}
.ahd h2{font-size:clamp(20px,2.2vw,26px);letter-spacing:-.02em;margin:4px 0 0}
.aseg{display:flex;gap:2px;background:var(--fill);border-radius:10px;padding:2px}
.aseg button{font:inherit;font-size:13px;font-weight:500;border:0;background:transparent;color:var(--ink);padding:0 14px;height:34px;border-radius:8px;cursor:pointer;white-space:nowrap}
.aseg button span,.achips button span{color:var(--mute2);font-variant-numeric:tabular-nums;margin-left:2px}
.aseg button.on{background:#fff;box-shadow:0 1px 1px rgba(0,0,0,.04),0 3px 8px rgba(0,0,0,.12);font-weight:600}
.acard{background:var(--card);border-radius:var(--r-md);box-shadow:var(--sh1);padding:14px}
.av{display:none}.av.on{display:block}
.achips{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.achips button{font:inherit;font-size:12.5px;border:.5px solid var(--line);background:transparent;color:var(--ink);padding:5px 11px;border-radius:999px;cursor:pointer}
.achips button.on{background:var(--ink);color:#fff;border-color:var(--ink)}.achips button.on span{color:rgba(255,255,255,.65)}
.agrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:6px;max-height:228px;overflow:auto;padding-right:2px}
.ap{border-radius:10px;background:var(--fill,rgba(0,0,0,.04));padding:8px 10px;min-width:0}
.ap b{display:block;font-size:13px;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ap span{display:block;font-size:11.5px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ap[data-c="Station F"]{background:#EAF2FE}.ap[data-c="Station F"] b{color:#0B5CD5}
.asrc{display:inline-block;margin-top:10px;font-size:11.5px;color:var(--blue);text-decoration:none}
.atw{max-height:330px;overflow:auto;border-radius:10px;border:.5px solid var(--line)}
.at{width:100%;border-collapse:collapse;font-size:13px}
.at th{position:sticky;top:0;background:#FAFAFC;text-align:left;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--mute);padding:9px 12px;border-bottom:.5px solid var(--line);white-space:nowrap;z-index:1}
.at th[data-s]{cursor:pointer}.at th[data-s]:hover{color:var(--ink)}
.at th.up::after{content:" ↑"}.at th.dn::after{content:" ↓"}
.at td{padding:8px 12px;border-bottom:.5px solid var(--line);vertical-align:middle}
.at tr:last-child td{border-bottom:0}
.at td b{display:block;font-weight:600}.at td small{font-size:11px;color:var(--mute2)}
.at td.num{font-variant-numeric:tabular-nums;font-weight:600;white-space:nowrap}
.at td.fee{color:var(--mute);font-size:12px}
.at i{color:var(--mute2);font-style:normal}
.at tr.sfrow td{background:#F3F8FF}
.eq{display:inline-block;padding:2px 8px;border-radius:6px;background:#F1F1F4;font-size:12px;font-weight:600;white-space:nowrap}
.eq.z{background:#DDF3E4;color:#17663A}
.anote{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:10px;font-size:11.5px;color:var(--mute)}
.anote .asrc{margin:0 0 0 auto}
@media (max-width:700px){.at{font-size:12px}.at td,.at th{padding:7px 8px}.at td.fee{display:none}.at th:last-child{display:none}}
@media print{.accl{display:none!important}}
'''
