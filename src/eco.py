"""Barqarorlik: 13 eco features for the Aviasozlar campus (from 'Sustainable construction features 2035' report)."""
from html import escape as E

def _i(p):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

IC = {
 'reuse': _i('<path d="M3 21h18"/><path d="M5 21V8l7-4 7 4v13"/><path d="M9 21v-6h6v6"/><path d="M15.5 9.5a3.5 3.5 0 0 0-6-1.5"/><path d="M9.5 6.5V8h1.5"/>'),
 'env': _i('<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M4 9h16M4 15h16M10 3v18"/>'),
 'hp': _i('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="10" cy="12" r="3.5"/><path d="M10 8.5v7M6.5 12h7"/><path d="M17 9v6"/>'),
 'shade': _i('<circle cx="7" cy="7" r="2.5"/><path d="M7 2v1.5M2 7h1.5M3.5 3.5l1 1"/><path d="M12 6h9M12 10h9M12 14h9M12 18h9"/><path d="M12 4v16"/>'),
 'pv': _i('<path d="M4 4h12l2 8H2z"/><path d="M9 4l-1 8M13 4l1 8M3 8h14"/><path d="M10 12v4"/><rect x="15" y="14" width="7" height="6" rx="1"/><path d="M17.5 14v-1h2v1"/><path d="M18.5 16l-1 1.5h2l-1 1.5"/>'),
 'bms': _i('<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
 'roof': _i('<path d="M3 11l9-6 9 6"/><path d="M5 10v10h14V10"/><path d="M12 1v1.5M17.5 2.5l-1 1M6.5 2.5l1 1"/><path d="M9 20v-5h6v5"/>'),
 'mat': _i('<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 12l9-5M12 12v10M12 12L3 7"/>'),
 'tree': _i('<path d="M12 22v-7"/><path d="M8 15h8a4 4 0 0 0 1-7.9A5 5 0 0 0 7.2 6 4 4 0 0 0 8 15z"/><path d="M12 15l-2.5-2.5M12 13l2.5-2.5"/>'),
 'water': _i('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9 15a3 3 0 0 0 3 3"/>'),
 'circ': _i('<rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="13" width="8" height="8" rx="1.5"/><path d="M13 7h4a2 2 0 0 1 2 2v2M11 17H7a2 2 0 0 1-2-2v-2"/><path d="M17 9l2 2 2-2M7 15l-2-2-2 2"/>'),
 'air': _i('<path d="M3 8h11a3 3 0 1 0-3-3"/><path d="M3 12h16a3 3 0 1 1-3 3"/><path d="M3 16h7"/>'),
 'cert': _i('<circle cx="12" cy="9" r="6"/><path d="M9.5 9l1.8 1.8L15 7.2"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>'),
}

# (icon, title, key figure, short note, fit level, source label, url)
F = [
 ('reuse', "Binoni buzmasdan qayta foydalanish", "53–75%", "yangi qurilish ta'sirining oldi olinadi; yangi bino 13 baravargacha ko'p uglerod chiqaradi. Sovet davri beton karkasi binoning asosiy «yashirin uglerodi» — uni saqlash eng katta yagona tejash", 'v', "Historic England", "https://historicengland.org.uk/research/heritage-counts/heritage-and-environment/avoiding-embodied-carbon-production"),
 ('env', "Qobiqni chuqur modernizatsiya", "−38…60%", "energiya iste'moli; prefabrik panellar bilan −70–80%. Isitish va sovutish uchun birdek kerak", 'v', "GSA · Energiesprong", "https://www.gsa.gov/node/156538"),
 ('hp', "Elektr issiqlik nasoslari", "Gaz o'rniga", "O'zbekistonda issiqlik deyarli butunlay gazdan; bitta tizim isitadi ham, sovutadi ham", 'v', "IEA", "https://www.iea.org/reports/solar-energy-policy-in-uzbekistan-a-roadmap/context-of-renewable-energy-in-uzbekistan"),
 ('shade', "Tashqi quyoshdan himoya", "−30%", "umumiy energiya (issiq-quruq iqlim simulyatsiyasi); janubda jalyuzi, sharq/g'arbda qanotlar", 'h', "Leeds Beckett", "https://eprints.leedsbeckett.ac.uk/id/eprint/10168/1/StudyOfEnergySavingPotentialOfSolarShadingDevicesInVariousClimatesAM-YANG.pdf"),
 ('pv', "Quyosh panellari + akkumulyator", "$70/kWh", "statsionar batareya paketi narxi; Toshkent quyosh resursi Ispaniyaga yaqin. Avtoturargoh soyabonlariga ham", 'h', "BNEF · IRENA", "https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices/"),
 ('bms', "Aqlli BMS va AI boshqaruv", "−22%", "binoning umumiy energiyasi (ishlab chiqaruvchi modeli); kampus «tirik laboratoriya» bo'ladi", 'h', "Schneider Electric", "https://www.facilitiesdive.com/news/adding-ai-to-building-management-systems-can-cut-energy-use-by-22-schneid/831621/"),
 ('roof', "Sovuq (oq) tom", "−11…27%", "eng yuqori sovutish yuklamasi; arzon, yengil, suv talab qilmaydi", 'h', "US EPA", "https://www.epa.gov/heatislands/using-cool-roofs-reduce-heat-islands"),
 ('mat', "Kam uglerodli beton va po'lat", "−30…40%", "CO₂ (LC3 sement); qayta ishlangan EAF po'lati ~87% kam chiqindi. Faqat yangi qismlar uchun", 'm', "RMI · EC JRC", "https://rmi.org/wp-content/uploads/dlm_uploads/2024/12/the_business_case_for_LC3_report.pdf"),
 ('tree', "Zich daraxt soyasi, kserik landshaft", "−9,3°C", "qurg'oqchil shaharlarda kunduzgi maksimal harorat; Toshkentda >75% soya qoplami kerak", 'h', "Li et al. · IRSPSD", "https://www.jstage.jst.go.jp/article/irspsd/12/2/12_9/_html/-char/en"),
 ('water', "Suvni tejash va qayta ishlatish", "95% gacha", "talabni texnik suv qoplashi mumkin: kulrang suv sug'orishga, yomg'ir suvi hojatxonalarga", 'h', "AIA", "https://www.aia.org/sites/default/files/2025-03/Climate%20Corner%20-%20Water_MAR%202025.pdf"),
 ('circ', "Demontaj qilinadigan ichki jihoz", "−10…50%", "issiqxona gazlari; startap rezidentlari almashinuvi uchun qulay, raqamli material pasporti bilan", 'h', "GlobalABC", "https://globalabc.org/buildingmaterialsandclimate/chapter-3-avoid/3-5-design-for-disassembly-and-modular-construction.html"),
 ('air', "Toza havo va ventilyatsiya", "×2", "kognitiv ko'rsatkichlar kuchaytirilgan ventilyatsiyada; issiqlik rekuperatsiyasi bilan", 'h', "Harvard COGfx", "https://healthybuildings.hsph.harvard.edu/research/indoor-air-quality/cogfx/"),
 ('cert', "EDGE sertifikati (+ LEED v5)", "−23% / −24%", "elektr / suv — Toshkentdagi SQB binosi (EDGE); yashil moliyaga yo'l ochadi", 'h', "SQB", "https://sqb.uz/en/press-center/news-en/for-environmental-protection-uzpromstroybank-awarded-edge-certificate/"),
]
FIT = {'v': ("Juda mos", "fv"), 'h': ("Mos", "fh"), 'm': ("Qisman", "fm")}

def build():
    cards = []
    for i, (ic, t, k, note, fit, sl, url) in enumerate(F, 1):
        fl, fc = FIT[fit]
        cards.append(f'''<article class="ec"><div class="ech"><span class="eci">{IC[ic]}</span><span class="ecn">{i:02d}</span><span class="ecf {fc}">{fl}</span></div>
<h4>{E(t)}</h4><div class="eck">{E(k)}</div><p>{E(note)}</p><a class="ecs" href="{E(url)}" target="_blank" rel="noopener">{E(sl)} ↗</a></article>''')
    return f'''<section class="eco" id="eco"><div class="wrap">
<div class="ehd"><div><span class="eyebrow">Barqarorlik · 2026–2035</span><h2>Kampus uchun 13 ta eko-yechim</h2>
<p>Ta'sir kuchi bo'yicha tartiblangan; har bir ko'rsatkich manbaga bog'langan.</p></div>
<div class="elg"><span class="ecf fv">Juda mos</span><span class="ecf fh">Mos</span><span class="ecf fm">Qisman</span></div></div>
<div class="egrid">{''.join(cards)}</div>
<p class="esrc">Manba: «Sustainable construction features 2035» tadqiqoti (22.12.2026). Mos kelish darajasi — tahliliy baho; bino bo'yicha o'lchovlar (tom maydoni, konstruksiya holati, energiya bazasi) hali yo'q.</p>
</div></section>'''

CSS = r'''
.eco{padding:28px 0 0}
.ehd{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin:0 0 14px}
.ehd h2{font-size:clamp(22px,2.4vw,28px);letter-spacing:-.02em;margin:4px 0 4px}
.ehd p{margin:0;font-size:14px;color:var(--mute)}
.elg{display:flex;gap:6px;flex:none}
.egrid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.ec:first-child{grid-column:span 2;grid-row:span 2;padding:24px;background:linear-gradient(160deg,#F1FAF3,#fff 60%)}
.ec:first-child .eci{width:56px;height:56px;border-radius:16px}.ec:first-child .eci svg{width:30px;height:30px}
.ec:first-child h4{font-size:22px;margin-bottom:10px}.ec:first-child .eck{font-size:48px;margin-bottom:8px}.ec:first-child p{font-size:15px;max-width:36ch}
@media (max-width:1000px){.egrid{grid-template-columns:repeat(3,1fr)}.ec:first-child{grid-row:span 1;grid-column:span 3}}
.ec{background:var(--card);border-radius:var(--r-md);box-shadow:var(--sh1);padding:16px 16px 14px;display:flex;flex-direction:column;transition:transform .2s cubic-bezier(.23,1,.32,1),box-shadow .2s}
@media (hover:hover) and (pointer:fine){.ec:hover{transform:translateY(-2px);box-shadow:var(--sh2,0 8px 24px rgba(0,0,0,.1))}}
.ech{display:flex;align-items:center;gap:8px;margin-bottom:10px}
.eci{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:#E8F5EC;color:#1E7A3E;flex:none}
.eci svg{width:22px;height:22px}
.ecn{font-size:12px;font-weight:600;color:var(--mute2);font-variant-numeric:tabular-nums}
.ecf{margin-left:auto;font-size:11px;font-weight:600;padding:3px 8px;border-radius:999px;white-space:nowrap}
.elg .ecf{margin-left:0}
.fv{background:#DDF3E4;color:#17663A}.fh{background:#E6F0FB;color:#1D5FA8}.fm{background:#FFF1DE;color:#9A5B00}
.ec h4{font-size:15px;line-height:1.25;margin:0 0 6px;letter-spacing:-.01em}
.eck{font-size:22px;font-weight:700;letter-spacing:-.02em;color:#1E7A3E;font-variant-numeric:tabular-nums;margin-bottom:4px}
.ec p{font-size:12.5px;line-height:1.4;color:var(--mute);margin:0 0 10px;flex:1}
.ecs{font-size:11.5px;color:var(--blue);text-decoration:none}
.ecs:hover{text-decoration:underline}
.esrc{font-size:11.5px;color:var(--mute2);margin:12px 0 0;text-align:center}
@media (max-width:700px){.ehd{flex-direction:column;align-items:flex-start}.egrid{grid-template-columns:1fr 1fr;gap:10px}.ec:first-child{grid-column:span 2;padding:16px}.ec:first-child .eck{font-size:32px}.ec:first-child h4{font-size:18px}.ec{padding:12px}.eck{font-size:19px}}
@media (max-width:420px){.egrid{grid-template-columns:1fr}.ec:first-child{grid-column:span 1}}
@media print{.eco{display:none!important}}
'''
