import json, html, datetime
import os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
L = json.load(open('data/lots_full.json'))
MIN_SQM = 500  # bino maydoni shundan kichik lotlar saytdan chiqariladi (maydoni ko'rsatilmaganlar qoladi)
L = [l for l in L if not (l['sqm'] and l['sqm'] < MIN_SQM)]
P = json.load(open('data/poi.json'))
S = json.load(open('data/status.json'))
import os
WEB = bool(os.environ.get('WEB'))
MAPS = json.load(open('emb/lotlar_xaritalar.json')) if os.path.exists('emb/lotlar_xaritalar.json') and not WEB else {}
PH = json.load(open('emb/lotlar_suratlar.json')) if os.path.exists('emb/lotlar_suratlar.json') and not WEB else {}
def mp(u): return MAPS.get(u, u)
PX = json.load(open('data/pptx_pasport.json')) if os.path.exists('data/pptx_pasport.json') else {}
import base64
def pimg(f):
    if WEB: return 'pptx_img/' + f
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, '..', 'pptx_img', f), 'rb').read()).decode()
PXI = {f: pimg(f) for v in PX.values() for f in v['photos'] + [v['map']]}
def comm(v):
    return ''.join(f'<span class="cm {"y" if on else "n"}">{nm}</span>' for nm, on in (("Suv", v['water']), ("Gaz", v['gas']), ("Elektr", v['elec'])))
STM = {11:("Auksion boshlandi","open"),32:("Sotilmadi","no"),2:("Arizalar qabul qilinmoqda","open"),12:("Auksion yakunlandi","done"),19:("Natijalar rasmiylashtirilmoqda","done"),46:("Balansda saqlovchi imzosi kutilmoqda","done")}
UPD = "22.12.2026, 13:20"

E = html.escape
IC_M = '<svg class="i" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M4.6 11V5.2l3.4 4 3.4-4V11" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></svg>'
IC_U = '<svg class="i" viewBox="0 0 16 16" aria-hidden="true"><path d="M1 6l7-3.5L15 6 8 9.5z" fill="currentColor"/><path d="M4 7.6v3.2c0 .9 1.8 2 4 2s4-1.1 4-2V7.6" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M14.2 6.4v4" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>'
IC_B = '<svg class="i" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 14V3.2L8 1.5v12.5M8 5.5l5.5 1.6V14M1 14h14" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="M4.6 5h1.4M4.6 7.5h1.4M4.6 10h1.4M10 8.6h1.4M10 11h1.4" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>'
IC_L = '<svg class="i" viewBox="0 0 16 16" aria-hidden="true"><path d="M1.5 11.5 5 4l4.5 3 5-2.5-2 8.5H3z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>'
IC_C = '<svg class="i" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 5.2c0-.8.6-1.4 1.4-1.4h1.8l1-1.4h3.6l1 1.4h1.8c.8 0 1.4.6 1.4 1.4v6.4c0 .8-.6 1.4-1.4 1.4H3.4c-.8 0-1.4-.6-1.4-1.4z" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="8" cy="8.3" r="2.5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'


def fnum(x, d=0):
    s = f"{x:,.{d}f}".replace(",", " ")
    return s.replace(".", ",")

def dist(m):
    return f"{m} m" if m < 1000 else f"{fnum(m/1000,1)} km"

def walk(m):
    t = round(m * 1.3 / 80)  # 1.3 — ko'cha egriligi koeffitsienti, 80 m/daq
    if t < 60:
        return f"~{max(t,1)} daqiqa piyoda"
    return f"~{t//60} soat {t%60} daq piyoda"

def grade(m, kind):
    lim = (800, 1500, 3000) if kind == 'm' else (1000, 2000, 4000)
    if m <= lim[0]: return ('a', "A'lo")
    if m <= lim[1]: return ('b', 'Yaxshi')
    if m <= lim[2]: return ('c', "O'rtacha")
    return ('d', 'Uzoq')

def smap_close(l):
    return (f"https://static-maps.yandex.ru/1.x/?lang=uz_UZ&size=650,450&l=map&z=16"
            f"&ll={l['lon']:.6f},{l['lat']:.6f}&pt={l['lon']:.6f},{l['lat']:.6f},pm2rdl")

import math
EC = 0.0818191908426
def mpx(lat, lon, z):
    W = 256 * 2 ** z; f = math.radians(lat)
    y = math.log(math.tan(math.pi/4 + f/2) * ((1 - EC*math.sin(f)) / (1 + EC*math.sin(f))) ** (EC/2))
    return ((lon + 180) / 360 * W, W/2 - y * W / (2*math.pi))

def fitz(pts, w=650, h=450, pad=70, zmax=17):
    for z in range(zmax, 8, -1):
        xs = [mpx(a, o, z)[0] for a, o in pts]; ys = [mpx(a, o, z)[1] for a, o in pts]
        if max(xs)-min(xs) <= w-2*pad and max(ys)-min(ys) <= h-2*pad:
            return z, ((min(xs)+max(xs))/2, (min(ys)+max(ys))/2)
    return 9, None

def unproj(x, y, z):
    W = 256 * 2 ** z; lon = x / W * 360 - 180
    t = math.exp((W/2 - y) * 2 * math.pi / W); lat = 2*math.atan(t) - math.pi/2
    for _ in range(6):
        s = EC*math.sin(lat); lat = 2*math.atan(t * ((1+s)/(1-s))**(EC/2)) - math.pi/2
    return math.degrees(lat), lon

def short(s, n=34):
    return s if len(s) <= n else s[:n-1].rstrip() + '…'

def ctx_fig(l):
    pts = [(l['lat'], l['lon']), (l['mlat'], l['mlon']), (l['ulat'], l['ulon'])]
    z, c = fitz(pts)
    clat, clon = unproj(c[0], c[1], z)
    a = f"{l['lon']:.6f},{l['lat']:.6f}"; m = f"{l['mlon']:.6f},{l['mlat']:.6f}"; u = f"{l['ulon']:.6f},{l['ulat']:.6f}"
    url = (f"https://static-maps.yandex.ru/1.x/?lang=uz_UZ&size=650,450&l=map&z={z}&ll={clon:.6f},{clat:.6f}"
           f"&pt={a},pm2rdl~{m},pm2bll~{u},pm2gnl&pl=c:1E5EFFDD,w:5,{a},{m}~c:16A34ADD,w:5,{a},{u}")
    labs = []
    for (la, lo), txt, cls in [((l['lat'], l['lon']), 'Obyekt', 'cr'), ((l['mlat'], l['mlon']), l['metro'] + ' metro', 'cb'), ((l['ulat'], l['ulon']), short(l['uni']), 'cg')]:
        x, y = mpx(la, lo, z); X = (x - c[0] + 325) / 650 * 100; Y = (y - c[1] + 225) / 450 * 100
        px_ = x - c[0] + 325; wl = len(txt) * 6.6 + 18
        side = 'sr' if px_ + 10 + wl < 645 else ('sl' if px_ - 10 - wl > 5 else 'sc')
        labs.append(f'<span class="ml {cls} {side}" style="left:{X:.2f}%;top:{Y:.2f}%">{E(txt)}</span>')
    return (f'<figure class="cmap"><div class="mw"><img loading="lazy" referrerpolicy="no-referrer" src="{mp(url)}" alt="Metro va OTMgacha masofa xaritasi">{"".join(labs)}</div>'
            f'<figcaption><i class="dot r"></i>Obyekt <i class="dot b"></i>{E(l["metro"])} metro bekati <i class="dot g"></i>{E(l["uni"])}</figcaption></figure>')

def smap_ctx(l):
    a = f"{l['lon']:.6f},{l['lat']:.6f}"; m = f"{l['mlon']:.6f},{l['mlat']:.6f}"; u = f"{l['ulon']:.6f},{l['ulat']:.6f}"
    return (f"https://static-maps.yandex.ru/1.x/?lang=uz_UZ&size=650,450&l=map"
            f"&pt={a},pm2rdl~{m},pm2bll~{u},pm2gnl"
            f"&pl=c:1E5EFFDD,w:5,{a},{m}~c:16A34ADD,w:5,{a},{u}")

def yroute(l, tlat, tlon):
    return f"https://yandex.uz/maps/?rtext={l['lat']:.6f},{l['lon']:.6f}~{tlat:.6f},{tlon:.6f}&rtt=pd"

def bar(m, kind):
    mx = 3000 if kind == 'm' else 4000
    pct = min(m / mx, 1) * 100
    return f'<div class="bar"><span style="width:{pct:.1f}%"></span></div><div class="bar-scale"><i>0</i><i>{mx//1000} km+</i></div>'

districts = sorted({l['district'] for l in L})
tot_price = sum(l['price'] for l in L)
tot_ga = sum(l['ga'] for l in L)
tot_sqm = sum(l['sqm'] for l in L)
med_m = sorted(l['md'] for l in L)[len(L)//2]
near_m = sum(1 for l in L if l['md'] <= 1000)

stc = {}
for l in L:
    s = S[l['lot']]; lab, cls = STM.get(s['sid'], ("Boshqa", "no")); stc.setdefault((lab, cls), 0); stc[(lab, cls)] += 1
order = {'open':0,'done':1,'no':2}
def st_items(k):
    rows = []
    for l in sorted(L, key=lambda x: x['ud']):
        lab, cls = STM.get(S[l['lot']]['sid'], ("Boshqa", "no"))
        if lab == k:
            rows.append(f'<a href="#lot-{l["lot"]}" class="si"><b>№{l["n"]}</b><span>{E(l["district"].replace(" tumani",""))}, {E(l["addr"])}</span><em>{fnum(l["price"],1)} mln</em></a>')
    return ''.join(rows)
strows = ''.join(f'<div class="acc" data-st="{c}|{E(k)}"><button class="srow" type="button"><span class="sp {c}">{E(k)}</span><b>{v}</b><i class="chev"></i></button><div class="sl">{st_items(k)}</div></div>' for (k,c),v in sorted(stc.items(), key=lambda kv:(order[kv[0][1]],-kv[1])))
stopts = ''.join(f'<option value="{c}|{E(k)}">{E(k)} ({v})</option>' for (k,c),v in sorted(stc.items(), key=lambda kv:(order[kv[0][1]],-kv[1])))
# district bars
byd = {}
for l in L:
    d = byd.setdefault(l['district'], [0, 0.0]); d[0] += 1; d[1] += l['price']
dmax = max(v[1] for v in byd.values())
drows = ''.join(
    f'<div class="drow"><span class="dn">{E(k.replace(" tumani",""))}</span>'
    f'<span class="db"><span style="width:{v[1]/dmax*100:.1f}%"></span></span>'
    f'<span class="dv">{fnum(v[1]/1000,1)} mlrd</span></div>'
    for k, v in sorted(byd.items(), key=lambda kv: -kv[1][1]))

# overview map on Yandex basemap (EPSG:3395)
OZ = 11; OLAT, OLON = 41.297, 69.300; OW, OH = 650, 450
OC = mpx(OLAT, OLON, OZ)
def oxy(lat, lon):
    x, y = mpx(lat, lon, OZ); return x - OC[0] + OW/2, y - OC[1] + OH/2
pal = ['#1E5EFF','#E4572E','#17A398','#F3A712','#7B2CBF','#2E86AB','#C2185B','#558B2F','#6D4C41','#00897B','#5C6BC0','#EF6C00']
dcol = {d: pal[i % len(pal)] for i, d in enumerate(districts)}
dcnt = {d: sum(1 for l in L if l['district'] == d) for d in districts}
IT = [("TATU", 41.34094, 69.288438), ("Inha universiteti", 41.338204, 69.33528), ("IT Park University", 41.302875, 69.314945),
      ("PDP University", 41.234442, 69.215887), ("Turin politexnika universiteti", 41.351742, 69.222004), ("Central Asian University", 41.328295, 69.427993)]
basemap = f"https://static-maps.yandex.ru/1.x/?lang=uz_UZ&l=map&size={OW},{OH}&z={OZ}&ll={OLON},{OLAT}"
svg = [f'<svg viewBox="0 0 {OW} {OH}" class="ovs" role="img" aria-label="Lotlar, metro va IT OTMlar sxemasi">']
for s in P['metro']:
    x, y = oxy(s[1], s[2]); svg.append(f'<rect class="mt" x="{x-3:.1f}" y="{y-3:.1f}" width="6" height="6" rx="1"><title>Metro: {E(s[0])}</title></rect>')
for l in L:
    x, y = oxy(l['lat'], l['lon'])
    svg.append(f'<a href="#lot-{l["lot"]}" class="lp" data-d="{E(l["district"])}"><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{dcol[l["district"]]}"><title>№{l["n"]} · {E(l["district"])} · {E(l["addr"])}</title></circle></a>')
for nm, la, lo in IT:
    x, y = oxy(la, lo)
    anchor = 'end' if (x > 520 or nm == 'TATU') else 'start'; dx = -10 if anchor == 'end' else 10
    svg.append(f'<g class="it"><path d="M{x:.1f} {y-8:.1f} L{x+8:.1f} {y:.1f} L{x:.1f} {y+8:.1f} L{x-8:.1f} {y:.1f}Z"/><text x="{x+dx:.1f}" y="{y+4:.1f}" text-anchor="{anchor}">{E(nm)}</text><title>IT yo\'nalishidagi OTM: {E(nm)}</title></g>')
svg.append('</svg>')
legend = ''.join(f'<button type="button" class="ld" data-d="{E(d)}"><i style="background:{dcol[d]}"></i>{E(d.replace(" tumani",""))} <b>{dcnt[d]}</b></button>' for d in districts)
legend += '<span class="lx"><i class="sq"></i>Metro bekati</span><span class="lx"><i class="dm"></i>IT yo\'nalishidagi OTM</span>'

cards, passports = [], []
for l in L:
    s = S[l['lot']]; stl, stc_ = STM.get(s['sid'], ('Boshqa','no')); imgs = s['imgs']
    ph = PH.get(l['lot'], {}); loc = [(ph.get('m') if i == 0 else None) or (ph.get('t') or [None]*len(imgs))[i] or imgs[i] for i in range(len(imgs))] if ph else imgs
    thumbs_src = [(ph.get('t') or [None]*len(imgs))[i] or imgs[i] for i in range(len(imgs))] if ph else imgs
    ppsqm = (l['price'] * 1e6 / l['sqm']) if l['sqm'] else None
    px = PX.get(l['lot'])
    pxblock = ''
    if px:
        allp = [PXI[f] for f in px['photos']]
        warn = f'<p class="pxw">⚠ {E(px["warn"])}</p>' if px.get('warn') else ''
        pxblock = f'''<section class="pxb noprint"><div class="pxh"><h3>Obyekt pasporti</h3><span>«ПАСПОРТ_11» taqdimoti ma'lumotlari</span></div>{warn}
<div class="pxg2"><table class="spec"><tr><th>Obyekt turi</th><td>{E(px['type'])}</td></tr>
<tr><th>Balansda saqlovchi</th><td>{E(px['holder'])}</td></tr>
<tr><th>Yuqori turuvchi</th><td>{E(px['superior'])}</td></tr>
<tr><th>Yer / bino maydoni</th><td>{fnum(px['ga'],4)} ga · {fnum(px['sqm'])} m²</td></tr>
<tr><th>Bo'sh turgan yer / bino</th><td>— / —</td></tr>
<tr><th>Kommunikatsiyalar</th><td>{comm(px)}</td></tr>
<tr><th>Xususiylashtirish shakli</th><td>{E(px['privat'])}</td></tr>
<tr><th>Savdoga chiqarish asosi</th><td>{E(px['basis'])}</td></tr></table>
<figure class="pxm"><img loading="lazy" src="{PXI[px['map']]}" alt="Obyektning sun'iy yo'ldosh xaritasi" data-big="1"><figcaption>Taqdimotdagi xarita (Google)</figcaption></figure></div>
<div class="pxs">{''.join(f'<img loading="lazy" src="{u}" alt="Bino surati {i+1}" data-i="{i}">' for i,u in enumerate(allp))}</div></section>'''
    gm, gml = grade(l['md'], 'm'); gu, gul = grade(l['ud'], 'u')
    url = f"https://e-auksion.uz/lot-view?lot_id={l['lot']}"
    ymap = f"https://yandex.uz/maps/?ll={l['lon']:.6f},{l['lat']:.6f}&z=17&pt={l['lon']:.6f},{l['lat']:.6f}"
    cards.append(f'''<a class="card" href="#lot-{l['lot']}" data-d="{E(l['district'])}" data-s="{E((l['addr']+' '+l['name']+' '+l['lot']).lower())}" data-p="{l['price']}" data-m="{l['md']}" data-u="{l['ud']}" data-n="{l['n']}" data-sq="{l['sqm'] or 0}" data-ga="{l['ga'] or 0}" data-st="{stc_}|{E(stl)}" data-pp="{1 if px else 0}">
<div class="cimg"><img class="cimgsrc" data-from="lot-{l['lot']}" alt=""><span class="cno">№{l['n']}</span>{'<span class="cpx">Pasport</span>' if px else ''}<span class="cst {stc_}">{E(stl)}</span><span class="cph">{IC_C} {len(imgs)}</span></div>
<div class="cb"><div class="cd">{E(l['district'])}</div><div class="ca">{E(l['addr'])}</div>
<div class="cp">{fnum(l['price'],1)} <small>mln so'm</small></div>
<div class="ca2"><span class="ar" title="Bino-inshootlar umumiy maydoni">{IC_B} {fnum(l['sqm']) + ' m²' if l['sqm'] else '—'}</span><span class="ar" title="Yer uchastkasi maydoni">{IC_L} {fnum(l['ga'],2) + ' ga'}</span></div>
<div class="ct"><span class="t m {gm}">{IC_M} {dist(l['md'])}</span><span class="t u {gu}">{IC_U} {dist(l['ud'])}</span></div></div></a>''')
    passports.append(f'''<article class="pp" id="lot-{l['lot']}" data-d="{E(l['district'])}">
<div class="pstat {stc_}"><span class="sp {stc_}">{E(stl)}</span><span>Savdo sanasi: <b>{s['start']}</b></span><span>Ariza muddati: <b>{s['end']}</b></span><span>Ko'rishlar: <b>{fnum(s['vc'])}</b></span><span class="upd">Holat {UPD} holatiga</span></div>
<header class="ph"><div><div class="pk">Grafik pasport · Lot № {l['lot']}</div><h2>{E(l['name'])}</h2>
<div class="pa">{E(l['district'])}, {E(l['addr'])}</div></div>
<div class="pn"><span>T/r</span><b>{l['n']}</b></div></header>
<div class="pg">
<div class="pl">
<figure class="ph1 gal" data-imgs="{E(json.dumps(imgs))}"><img class="main" loading="lazy" referrerpolicy="no-referrer" src="{E(loc[0])}" alt="Obyekt surati"><span class="gcnt">1 / {len(imgs)}</span><div class="thumbs">{''.join(f'<img loading="lazy" src="{E(u)}" alt="Surat {i+1}" data-i="{i}"{" class=on" if i==0 else ""}>' for i,u in enumerate(thumbs_src))}</div><figcaption>{len(imgs)} ta surat · e-auksion.uz · kattalashtirish uchun bosing</figcaption></figure>
<div class="kpis">
<div class="kpi hl"><span>Boshlang'ich qiymat</span><b>{fnum(l['price'],1)}</b><em>mln so'm</em></div>
<div class="kpi"><span>Yer maydoni</span><b>{fnum(l['ga'],4)}</b><em>ga · {fnum(l['ga']*10000)} m²</em></div>
<div class="kpi"><span>Bino-inshoot maydoni</span><b>{fnum(l['sqm'],1) if l['sqm'] else '—'}</b><em>m²</em></div>
<div class="kpi"><span>1 m² bino narxi</span><b>{fnum(ppsqm/1e6,2) if ppsqm else '—'}</b><em>{"mln so'm" if ppsqm else "bino maydoni ko'rsatilmagan"}</em></div>
</div>
<table class="spec"><tr><th>Lot raqami</th><td><a href="{url}" target="_blank" rel="noopener">{l['lot']} ↗</a></td></tr>
<tr><th>Koordinatalar</th><td>{l['lat']:.6f}, {l['lon']:.6f}</td></tr>
<tr><th>Xaritada</th><td><a href="{ymap}" target="_blank" rel="noopener">Yandex Xaritalar ↗</a></td></tr></table>
</div>
<div class="pr">
<div class="maps">
<figure><img loading="lazy" referrerpolicy="no-referrer" src="{mp(smap_close(l))}" alt="Joylashuv xaritasi"><figcaption><i class="dot r"></i>Obyekt joylashuvi (yaqin ko'rinish)</figcaption></figure>
{ctx_fig(l)}
</div>
<div class="dists">
<div class="dc m"><div class="dh"><span class="ic">{IC_M}</span><div><small>Eng yaqin metro bekati</small><b>«{E(l['metro'])}»</b></div><span class="g {gm}">{gml}</span></div>
<div class="dv"><b>{dist(l['md'])}</b><span>{walk(l['md'])}</span></div>{bar(l['md'],'m')}
<a href="{yroute(l,l['mlat'],l['mlon'])}" target="_blank" rel="noopener">Piyoda yo'nalish ↗</a></div>
<div class="dc u"><div class="dh"><span class="ic">{IC_U}</span><div><small>Eng yaqin oliy ta'lim muassasasi</small><b>{E(l['uni'])}</b></div><span class="g {gu}">{gul}</span></div>
<div class="dv"><b>{dist(l['ud'])}</b><span>{walk(l['ud'])}</span></div>{bar(l['ud'],'u')}
<a href="{yroute(l,l['ulat'],l['ulon'])}" target="_blank" rel="noopener">Piyoda yo'nalish ↗</a></div>
</div></div></div>
{pxblock}
<footer class="pf"><span>Manba: e-auksion.uz (lot ma'lumotlari, koordinatalar, surat); xarita © Yandex; metro va OTM — OpenStreetMap.</span><a class="noprint" href="#lots">↑ Ro'yxatga</a></footer>
</article>''')

today = "22.12.2026"
LB = {l['lot']: l for l in L}
show = []
for lot, px in PX.items():
    l = LB[lot]; s = S[lot]; stl, stc_ = STM.get(s['sid'], ('Boshqa','no'))
    show.append(f'''<a class="xc" href="#lot-{lot}" data-lot="{lot}"><div class="xi"><img loading="lazy" src="{PXI[px['photos'][0]]}" alt=""><span class="cno">№{l['n']}</span><span class="cst {stc_}">{E(stl)}</span></div>
<div class="xb"><div class="cd">{E(l['district'])} · {E(px['type'])}</div><div class="ca">{E(l['addr'])}</div>
<div class="xk"><span><b>{fnum(px['ga'],2)}</b> ga</span><span><b>{fnum(px['sqm'])}</b> m²</span><span><b>{fnum(l['price'],1)}</b> mln so'm</span></div>
<div class="xm">{comm(px)}</div><div class="xh">{E(px['holder'])}</div></div></a>''')
showcase = f'''<section class="xs" id="pasport11"><div class="xhd"><div><div class="pk">«ПАСПОРТ_11» taqdimoti</div><h2>Pasportlashtirilgan obyektlar <span>{len(PX)} ta</span></h2></div><button type="button" class="btn" id="pxf">Faqat shularni ko'rsatish</button></div><div class="xg">{''.join(show)}</div></section>''' if PX else ''
opts = ''.join(f'<option>{E(d)}</option>' for d in districts)
page = open('template.html').read()
for k, v in {
    '%%TOTAL%%': str(len(L)), '%%PRICE%%': fnum(tot_price/1000, 1), '%%GA%%': fnum(tot_ga, 2), '%%SQM%%': fnum(tot_sqm),
    '%%MEDM%%': dist(med_m), '%%NEARM%%': str(near_m), '%%DROWS%%': drows, '%%SVG%%': ''.join(svg), '%%BASEMAP%%': mp(basemap), '%%LEGEND%%': legend,
    '%%OPTS%%': opts, '%%STROWS%%': strows, '%%STOPTS%%': stopts, '%%UPD%%': UPD, '%%NIMG%%': fnum(sum(len(S[l['lot']]['imgs']) for l in L)), '%%CARDS%%': ''.join(cards), '%%PASSPORTS%%': ''.join(passports), '%%DATE%%': today, '%%SHOWCASE%%': showcase,
}.items():
    page = page.replace(k, v)
import sys; sys.path.insert(0, HERE); import campus, sf, eco
page = page.replace('%%CAMPUSCSS%%', campus.CSS + eco.CSS + sf.CSS).replace('%%CAMPUSJS%%', campus.JS).replace('%%CAMPUS%%', campus.build() + eco.build() + sf.build())
open(os.environ.get('OUT') or os.path.join(HERE, '..', 'index.html'), 'w').write(page)
print(len(page))
