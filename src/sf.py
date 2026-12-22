"""Station F 3D tour section: embeds stationf3d.html (iframe on the web, srcdoc offline)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))


def build():
    live = 'https://noderofcb-pixel.github.io/toshkent-lotlar-pasport/stationf_tour.html'
    src = 'stationf_tour.html' if os.environ.get('WEB') else live
    src2 = 'terminal_istanbul_tour.html' if os.environ.get('WEB') else live.replace('stationf_tour', 'terminal_istanbul_tour')
    frame2 = f'<iframe class="sfi" src="{src2}" title="Terminal Istanbul virtual tur" loading="lazy" allowfullscreen></iframe>'
    full2 = f'<a class="sfo" href="{src2}" target="_blank" rel="noopener">To\'liq ekranda ochish ↗</a>'
    slides = [
        ('sf3d', 'Station F', 'Parij', "Station F — virtual tur",
         "Dunyodagi eng yirik startap-kampus (Halle Freyssinet, 310 × 58 m, 34 000 m²): 5 nuqtali 360° tur, haqiqiy fotosuratlar, video turlar va 3D sxema.",
         src, "360° panoramalar Wikimedia Commons'dagi erkin litsenziyali suratlar asosida Higgsfield (AI) yordamida chizilgan — haqiqiy panorama emas. Fotolar: Wikimedia Commons (CC BY / CC BY-SA). Videolar: YouTube."),
        ('ti3d', 'Terminal Istanbul', 'Istanbul', "Terminal Istanbul — virtual tur",
         "Sobiq Atatürk aeroporti terminallari o'rnida 200 000 m² dan ortiq startap-kampus: birinchi bosqich (5 000 m²) 2026-yil avgustida ochilgan, to'liq ishga tushirish — 2027-yil.",
         src2, "Kampus hali to'liq qurilmagan: 360° panoramalar hozirgi terminal suratlari asosida Higgsfield (AI) chizgan konsept. Ma'lumotlar: Turkiya Sanoat va texnologiya vazirligi (Daily Sabah/AA, 02.08.2026). Videolar: YouTube."),
    ]
    tabs = ''.join(f'<button type="button" role="tab" data-i="{i}" aria-selected="{"true" if i==0 else "false"}" class="{"on" if i==0 else ""}">{n}</button>' for i,(k,n,*_) in enumerate(slides))
    sl = ''.join(f'''<div class="tsl{" on" if i==0 else ""}" data-k="{k}" role="tabpanel" aria-label="{t}">
<div class="sfh"><div><span class="eyebrow">Xorijiy tajriba · {city}</span><h2>{t}</h2><p>{d}</p></div><a class="sfo" href="{u}" target="_blank" rel="noopener">To'liq ekranda ochish ↗</a></div>
<div class="sfw"><iframe class="sfi" {"src" if i==0 else "data-src"}="{u}" title="{t}" loading="lazy" allowfullscreen></iframe></div>
<p class="csrc">{note} Tur uchun internet kerak.</p></div>''' for i,(k,n,city,t,d,u,note) in enumerate(slides))
    return f'''<section class="campus sf" id="tours"><span class="tanc" id="sf3d"></span><span class="tanc" id="ti3d"></span>
<div class="wrap">
<div class="tbar"><div class="ttabs" role="tablist" aria-label="Xorijiy kampuslar">{tabs}</div>
<div class="tnav"><span id="tpos">1 / {len(slides)}</span><button type="button" class="tb" data-d="-1" aria-label="Oldingi">‹</button><button type="button" class="tb" data-d="1" aria-label="Keyingi">›</button></div></div>
<div class="tview"><div class="ttrack">{sl}</div></div>
<div class="cdiv"><span>Savdoga chiqarilgan lotlar</span></div>
</div>
</section>
<script>
(()=>{{const s=document.getElementById('tours'),tr=s.querySelector('.ttrack'),sls=[...s.querySelectorAll('.tsl')],bs=[...s.querySelectorAll('.ttabs button')],pos=document.getElementById('tpos');let cur=0;
function go(i){{cur=(i+sls.length)%sls.length;tr.style.transform='translateX('+(-100*cur)+'%)';
sls.forEach((x,j)=>{{x.classList.toggle('on',j===cur);x.setAttribute('aria-hidden',j!==cur);const f=x.querySelector('iframe');if(j===cur&&f.dataset.src&&!f.src){{f.src=f.dataset.src}}}});
bs.forEach((b,j)=>{{b.classList.toggle('on',j===cur);b.setAttribute('aria-selected',j===cur)}});pos.textContent=(cur+1)+' / '+sls.length;}}
bs.forEach((b,j)=>b.onclick=()=>go(j));s.querySelectorAll('.tb').forEach(b=>b.onclick=()=>go(cur+ +b.dataset.d));
let x0=null;s.querySelector('.sfh')&&s.querySelector('.tview').addEventListener('touchstart',e=>{{if(e.target.closest('iframe'))return;x0=e.touches[0].clientX}},{{passive:true}});
s.querySelector('.tview').addEventListener('touchend',e=>{{if(x0===null)return;const d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>60)go(cur+(d<0?1:-1))}},{{passive:true}});
const pick=h=>{{const j=sls.findIndex(x=>'#'+x.dataset.k===h);if(j>=0)go(j)}};
document.querySelectorAll('a[href="#sf3d"],a[href="#ti3d"]').forEach(a=>a.addEventListener('click',()=>pick(a.getAttribute('href'))));
addEventListener('hashchange',()=>pick(location.hash));pick(location.hash);}})();
</script>'''


CSS = r'''
.sf{padding-top:28px;position:relative}
.tanc{position:absolute;top:0}
.tbar{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:14px}
.ttabs{display:flex;gap:2px;background:var(--fill);border-radius:10px;padding:2px}
.ttabs button{font:inherit;font-size:13px;font-weight:500;border:0;background:transparent;color:var(--ink);padding:0 16px;height:34px;border-radius:8px;cursor:pointer;white-space:nowrap;transition:background .2s}
.ttabs button.on{background:#fff;box-shadow:0 1px 1px rgba(0,0,0,.04),0 3px 8px rgba(0,0,0,.12);font-weight:600}
.tnav{display:flex;align-items:center;gap:8px}
#tpos{font-size:13px;color:var(--mute);font-variant-numeric:tabular-nums;margin-right:4px}
.tb{width:38px;height:38px;border-radius:50%;border:0;background:var(--card);box-shadow:var(--sh1);font-size:22px;line-height:34px;color:var(--ink);cursor:pointer;transition:transform .16s cubic-bezier(.23,1,.32,1)}
.tb:active{transform:scale(.94)}
.tview{overflow:hidden}
.ttrack{display:flex;transition:transform .45s cubic-bezier(.77,0,.175,1)}
.tsl{flex:0 0 100%;min-width:0;transition:opacity .3s}.tsl:not(.on){opacity:.35}
@media (prefers-reduced-motion:reduce){.ttrack{transition:none}}
.sfh{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:12px}
.sfh h2{font-size:28px;letter-spacing:-.02em;margin:2px 0 4px}
.sfh p{margin:0;font-size:14px;color:var(--mute);max-width:640px}
.sfo{font-size:13px;font-weight:600;color:var(--blue,#0071E3);white-space:nowrap}
.sfw{border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh1);background:#e9ecef;height:min(620px,72vh)}
.sfi{width:100%;height:100%;border:0;display:block}
@media (max-width:760px){.sfh{flex-direction:column;align-items:flex-start}.sfw{height:520px}}
'''
