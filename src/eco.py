"""Barqarorlik: key eco solutions for the Aviasozlar campus."""
from html import escape as E

def _i(p):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

IC = {
 'pv': _i('<path d="M4 4h12l2 8H2z"/><path d="M9 4l-1 8M13 4l1 8M3 8h14"/><path d="M10 12v4"/><rect x="15" y="14" width="7" height="6" rx="1"/><path d="M17.5 14v-1h2v1"/><path d="M18.5 16l-1 1.5h2l-1 1.5"/>'),
 'kin': _i('<path d="M7 21c-1.7 0-3-1.3-3-3.2 0-2.3 1.2-4.3 3-4.3s2.5 1.6 2.5 3.3C9.5 19 8.7 21 7 21z"/><path d="M14 15c-1.6 0-2.8-1.3-2.8-3.1 0-2.2 1.1-4.1 2.8-4.1s2.4 1.5 2.4 3.2c0 2.2-.8 4-2.4 4z"/><path d="M20 2l-2 4h3l-2 4"/>'),
 'water': _i('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9 15a3 3 0 0 0 3 3"/>'),
 'pir': _i('<circle cx="8" cy="4.5" r="2"/><path d="M8 7.5v6l-2 7.5M8 13.5l2 7.5M5 10.5l3-2 3 2"/><path d="M15 8a5 5 0 0 1 0 8M18 5a9 9 0 0 1 0 14"/>'),
 'bms': _i('<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
}

# (icon, title, key figure, short note, fit level, source label, url)
F = [
 ('pv', "Quyosh + akkumulyator", "$70/kWh", "statsionar batareya paketi narxi (2025). Toshkent quyosh resursi Ispaniyaga yaqin; tom va avtoturargoh soyabonlariga", 'v', "BNEF", "https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices/"),
 ('kin', "Kinetik plitkalar", "~3 J/qadam", "ishlab chiqaruvchi ma'lumoti. Energiyasi kichik — asosan kirish va atriumda tashrif oqimi datchigi va «wow-effekt»", 'm', "Pavegen", "https://www.pavegen.com/faq"),
 ('water', "Yomg'ir suvi tizimi", "95% gacha", "suv talabini texnik suv qoplashi mumkin. Qish-bahor yomg'iri hojatxonalarga, kulrang suv yozgi tomchilab sug'orishga", 'h', "AIA", "https://www.aia.org/sites/default/files/2025-03/Climate%20Corner%20-%20Water_MAR%202025.pdf"),
 ('pir', "Harakat datchiklari", "−24%", "yoritish energiyasi (88 manba meta-tahlili); kunduzgi yorug'lik datchigi bilan birga −38% gacha", 'v', "LBNL", "https://eta-publications.lbl.gov/publications/meta-analysis-energy-savings-lighting-controls-commercial-buildings"),
 ('bms', "Smart IoT · AI-BMS", "−22%", "binoning umumiy energiyasi (ishlab chiqaruvchi modeli). Startaplar uchun «tirik laboratoriya» — ochiq ma'lumotlar API", 'v', "Schneider Electric", "https://www.facilitiesdive.com/news/adding-ai-to-building-management-systems-can-cut-energy-use-by-22-schneid/831621/"),
]
FIT = {'v': ("Juda mos", "fv"), 'h': ("Mos", "fh"), 'm': ("Qisman", "fm")}

def build():
    cards = []
    for ic, t, k, note, fit, sl, url in F:
        fl, fc = FIT[fit]
        cards.append(f'''<a class="ec" href="{E(url)}" target="_blank" rel="noopener" title="{E(note)} · Manba: {E(sl)}"><span class="eci {fc}">{IC[ic]}</span><span class="ect"><b>{E(k)}</b><span>{E(t)}</span></span></a>''')
    return f'''<section class="eco" id="eco"><div class="wrap"><div class="ebar"><div class="ehd"><span class="eyebrow">Barqarorlik</span><b>Eko-yechimlar</b></div><div class="egrid">{''.join(cards)}</div></div></div></section>'''

CSS = r'''
.eco{padding:16px 0 0}
.ebar{display:flex;align-items:center;gap:14px;background:var(--card);border-radius:var(--r-md);box-shadow:var(--sh1);padding:10px 12px}
.ehd{flex:none;display:flex;flex-direction:column;padding:0 6px 0 4px;border-right:.5px solid var(--line);padding-right:14px}
.ehd .eyebrow{font-size:11px}.ehd b{font-size:15px;letter-spacing:-.01em;white-space:nowrap}
.egrid{flex:1;display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.ec{display:flex;align-items:center;gap:9px;padding:6px 8px;border-radius:12px;color:var(--ink);text-decoration:none;min-width:0;transition:background .2s}
@media (hover:hover) and (pointer:fine){.ec:hover{background:var(--fill,rgba(0,0,0,.04))}}
.eci{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;flex:none;background:#E8F5EC;color:#1E7A3E}
.eci.fm{background:#FFF1DE;color:#9A5B00}.eci.fh{background:#E6F0FB;color:#1D5FA8}
.eci svg{width:19px;height:19px}
.ect{display:flex;flex-direction:column;min-width:0;line-height:1.2}
.ect b{font-size:15px;font-weight:700;letter-spacing:-.015em;font-variant-numeric:tabular-nums;white-space:nowrap}
.ect span{font-size:11.5px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media (max-width:1100px){.ebar{flex-direction:column;align-items:stretch;gap:6px}.ehd{flex-direction:row;gap:8px;align-items:baseline;border:0;padding:2px 4px}
.egrid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.egrid::-webkit-scrollbar{display:none}.ec{flex:0 0 auto;scroll-snap-align:start;padding-right:14px}}
@media print{.eco{display:none!important}}
'''
