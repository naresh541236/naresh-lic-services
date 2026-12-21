"""Run with python -m streamlit run app.py"""
from pathlib import Path
from base64 import b64encode
from html import escape
from urllib.parse import quote

NAME = "Vempalla Naresh Reddy"
PHONE = "8074759553"
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScsTT5w_R-NJL8BPCKMBYmnj7evhT-gvcxmnCmQyX2sZa7HLw/viewform"
BASE = Path(__file__).resolve().parent

# English title, Telugu title, English description, Telugu description
SERVICES = [
("Term life cover","టర్మ్ ఇన్సూరెన్స్","Discuss how much cover your family may need and how long it should last.","మీ కుటుంబానికి ఎంత బీమా అవసరమో, ఎన్ని సంవత్సరాలు ఉండాలో చర్చిద్దాం."),
("Children’s education","పిల్లల చదువు","Compare payout dates with the years you expect to pay college fees.","కాలేజీ ఫీజులు అవసరమయ్యే సమయానికి ఏ ప్లాన్‌లో ఎప్పుడు డబ్బు వస్తుందో చూద్దాం."),
("Retirement & pension","పెన్షన్ ప్లాన్లు","Explore annuity options, when income starts and what a spouse may receive.","పెన్షన్ ఎప్పటి నుంచి వస్తుంది, జీవిత భాగస్వామికి ఎలాంటి ప్రయోజనాలు ఉంటాయో తెలుసుకోండి."),
("Savings plans","పొదుపు పథకాలు","Compare endowment and money-back plans, including which benefits are guaranteed.","ఎండోమెంట్, మనీ బ్యాక్ ప్లాన్లలో ఏ ప్రయోజనాలకు హామీ ఉందో పోల్చి చూద్దాం."),
("Premium payments","ప్రీమియం చెల్లింపు","Find your due date, official payment options and how to get a receipt.","గడువు తేదీ, అధికారిక చెల్లింపు మార్గాలు, రసీదు పొందే విధానం తెలుసుకోండి."),
("Policy revival","పాలసీ పునరుద్ధరణ","Missed payments? Check your policy status and ask what LIC requires for revival.","ప్రీమియం కట్టడం ఆపేశారా? పాలసీ స్థితి, పునరుద్ధరణకు అవసరమైన వివరాలు తెలుసుకోండి."),
("Maturity assistance","మెచ్యూరిటీ సహాయం","Prepare the paperwork and bank details requested by your servicing branch.","మెచ్యూరిటీ కోసం మీ బ్రాంచ్‌కు సమర్పించాల్సిన పత్రాల జాబితా తెలుసుకోండి."),
("Death claim support","డెత్ క్లెయిమ్ సహాయం","Get help notifying LIC and preparing the documents for a family member’s claim.","కుటుంబ సభ్యుల మరణం గురించి LICకి తెలియజేసి, క్లెయిమ్ పత్రాలు సిద్ధం చేసేందుకు సహాయం పొందండి."),
("Nominee updates","నామినీ మార్పు","Review your nomination after a life change and learn how to request an update.","వివాహం వంటి మార్పుల తర్వాత నామినీ వివరాలను ఎలా మార్చాలో తెలుసుకోండి.")
]

def image(index):
    return "data:image/webp;base64," + b64encode((BASE / "images" / f"{index}.webp").read_bytes()).decode()

def bi(en, te):
    return f'<span lang="en">{escape(en)}</span><span lang="te">{escape(te)}</span>'

def page():
    cards = ""
    for i, (en,te,desc,tdesc) in enumerate(SERVICES,1):
        cards += f"""<article data-kind="{1 if i<=4 else 2}">
        <img src="{image(i)}" alt="" loading="lazy">
        <div><h3>{bi(en,te)}</h3><p>{bi(desc,tdesc)}</p>
        <a class="ask" href="https://wa.me/91{PHONE}?text={quote('Hello Naresh, I need help with '+en+'.')}" data-te="{quote('నమస్కారం నరేష్ గారు, '+te+' గురించి వివరాలు కావాలి.')}" target="_blank" rel="noopener noreferrer">{bi('Ask on WhatsApp','WhatsAppలో అడగండి')} ↗</a></div></article>"""
    phone = f'<a class="btn call" href="tel:+91{PHONE}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 3h4l2 5-3 2q2 4 6 6l2-3 5 2v4q0 3-5 2Q5 18 3 7 2 3 5 3Z"/></svg> {PHONE[:5]} {PHONE[5:]}</a>'
    enquiry = f'<a class="btn enquiry" href="{escape(FORM_URL)}" target="_blank" rel="noopener noreferrer">{bi("Enquiry Now","వివరాలు నమోదు చేయండి")} ↗</a>'
    chat = f'<a class="btn chat" target="_blank" rel="noopener noreferrer" data-te="{quote("నమస్కారం నరేష్ గారు, LIC పాలసీ గురించి మాట్లాడాలి.")}" href="https://wa.me/91{PHONE}?text=Hello%20Naresh%2C%20I%20have%20an%20LIC%20enquiry."><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 17a9.8 9.8 0 1 1 3 3l-5 2Z"/><path d="M8 7q0 8 9 9M8 7l2 3m7 6-3-2"/></svg>{bi("Chat on WhatsApp","WhatsApp చేయండి")}</a>'
    return '<style>'+CSS+'</style>'+f"""
<div id="nr" lang="en">
<nav><div class="brand"><b>NR</b><div>{escape(NAME)}<small>{bi('LIC Insurance Agent','LIC బీమా ఏజెంట్')}</small></div></div>
<div class="links"><a href="#services">{bi('Services','సేవలు')}</a><a href="#contact">{bi('Contact','సంప్రదించండి')}</a></div>
<button id="language">{bi('తెలుగు','English')}</button>{phone}</nav>
<div class="hero"><div class="intro">
<div class="loc"><i></i>{bi('Khammam, Telangana','ఖమ్మం, తెలంగాణ')}</div>
<h1>{bi('Life insurance for','మీ కుటుంబానికి')}<br><em>{bi('your family.','జీవిత బీమా.')}</em></h1>
<p>{bi('Planning for your children or checking an existing LIC policy? Talk to Naresh in Telugu or English.','పిల్లల భవిష్యత్తు కోసం కొత్త పాలసీ కావాలా? ఉన్న పాలసీపై సందేహాలున్నాయా? నరేష్‌తో తెలుగులో లేదా ఇంగ్లీష్‌లో మాట్లాడండి.')}</p>
<div class="actions">{enquiry}{chat}{phone}<a class="more" href="#services">{bi('Explore services','సేవలు చూడండి')} ↓</a></div></div>
<img class="family" alt="Family at home" src="{image(0)}"></div>
<section id="services"><div class="row"><h2>{bi('How can I help?','మీకు ఏ సహాయం కావాలి?')}</h2><div class="tabs">
{''.join(f'<button data-tab="{i}" aria-pressed="{str(i==0).lower()}">{bi(*pair)}</button>' for i,pair in enumerate([('All services','అన్నీ'),('New plans','కొత్త ప్లాన్లు'),('Policy support','పాలసీ సేవలు')]))}</div></div>
<div class="cards">{cards}</div></section>
<div id="contact"><div><h2>{bi('Talk to Naresh','నరేష్‌తో మాట్లాడండి')}</h2>{escape(NAME)} · Khammam</div><div class="actions">{enquiry}{phone}{chat}</div></div>
<div class="note">{bi("Personal agent page. Benefits, revival and claims depend on policy terms and LIC’s assessment. Never send OTPs, bank details or identity documents over chat. Pay only through authorised channels.","ఇది ఏజెంట్ వ్యక్తిగత పేజీ. ప్రయోజనాలు, పునరుద్ధరణ, క్లెయిమ్‌లు పాలసీ నిబంధనలు, LIC పరిశీలనకు లోబడి ఉంటాయి. చాట్‌లో OTP, బ్యాంకు వివరాలు లేదా గుర్తింపు పత్రాలు పంపవద్దు. అధికారిక మార్గాల్లోనే చెల్లించండి.")} <a href="https://licindia.in/en/web/guest/policy-guidelines-helpline" target="_blank" rel="noopener">{bi('LIC guidelines','LIC మార్గదర్శకాలు')} ↗</a></div></div>
""" + SCRIPT

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;600;700&display=swap');
[data-testid=stHeader], [data-testid=stToolbar]{display:none}
.stMainBlockContainer{padding:0!important;max-width:none!important}
body{margin:0}
#nr{--ink:#103d38;--mint:#097361;background:white;color:var(--ink);font:16px/1.55 Arial,'Noto Sans Telugu',sans-serif;padding:0 max(5%,(100% - 1200px)/2);padding-bottom:30px}
#nr *{box-sizing:border-box}
#nr[lang=en] span[lang=te],#nr[lang=te] span[lang=en],#nr [hidden]{display:none!important}
#nr a{color:inherit;text-decoration:none}
#nr button{background:none;font:inherit;color:inherit;cursor:pointer;border:0}
#nr nav,#nr .brand,#nr .links,#nr .actions,#nr .row,#nr .tabs,#nr #contact,#nr .btn,#nr .loc{display:flex;align-items:center;gap:22px}
#nr nav{min-height:94px;font-weight:600;font-size:15px}
#nr .brand{margin-right:auto;font-size:19px;line-height:1.3;gap:12px}
#nr .brand b{background:var(--ink);color:#ffe1a1;font:22px Georgia;letter-spacing:-1px;padding:12px 9px;border-radius:50%}
#nr small{display:block;font-size:13px;font-weight:400;color:#526964;margin-top:3px}
#nr .links{gap:32px;margin-right:14px}
#nr #language{border:1px solid #c6d8d3;padding:7px 16px;border-radius:50px}
#nr .btn{background:var(--ink);color:white;border-radius:40px;padding:13px 22px;gap:9px;font-size:15px;font-weight:600;justify-content:center}
#nr .hero{display:grid;grid-template-columns:49% 51%;background:#f7f4eb;border-radius:28px;overflow:hidden}
#nr .intro{padding:clamp(32px,4.2vw,66px) 6% clamp(32px,4.2vw,66px) 10%}
#nr .loc{font-size:12px;font-weight:700;letter-spacing:1.7px;text-transform:uppercase;gap:10px}
#nr i{width:24px;height:3px;background:#d88f24}
#nr h1,#nr h2,#nr h3{padding:0;margin:0;color:inherit;font:normal clamp(40px,4.7vw,70px)/1.04 Georgia,'Noto Sans Telugu',serif;letter-spacing:-.045em}
#nr h1{margin:21px 0}
#nr em{color:var(--mint)}
#nr p{color:#4a605d;font:inherit;margin:0 0 24px;max-width:420px}
#nr .intro p{font-size:18px;margin-bottom:30px}
#nr .chat{background:var(--mint)}
#nr .more,#nr .ask{font-size:15px;font-weight:bold;color:var(--mint)}
#nr .family{width:100%;height:100%;min-height:100%;object-fit:cover;min-width:0}
#nr .row,#nr #contact{justify-content:space-between;flex-wrap:wrap}
#nr .row{margin:52px 0 26px}
#nr h2{font-size:clamp(34px,3.3vw,48px)}
#nr .tabs{gap:5px;background:#f0f5f3;padding:5px;border-radius:50px}
#nr .tabs button{padding:9px 18px;font-size:14px;border-radius:30px;font-weight:600}
#nr button[aria-pressed=true]{color:white;background:var(--ink)}
#nr .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
#nr article{border-radius:19px;border:1px solid #dae3df;overflow:hidden;display:flex;flex-direction:column}
#nr article img{width:100%;aspect-ratio:1.85;object-fit:cover;object-position:50% 30%}
#nr article>div{padding:22px;display:flex;flex:1;flex-direction:column}
#nr h3{font:bold 21px/1.4 Arial,'Noto Sans Telugu',sans-serif;letter-spacing:-.02em;margin-bottom:7px}
#nr .ask{margin-top:auto}
#nr #contact{margin:48px 0 22px;background:#edf6f1;padding:38px;border-radius:24px}
#nr #contact h2{margin-bottom:10px}
#nr .note{font-size:13px;color:#536460}
#nr .note a,#nr a:hover{text-decoration:underline}
#nr .btn:hover,#nr button:hover{filter:brightness(1.15)}
#nr[lang=te] :is(h1,h2,h3,em,.loc){letter-spacing:0;line-height:1.4;font-weight:600;font-style:normal}
#nr[lang=te] h1{font-size:clamp(32px,3.6vw,56px)}
#nr[lang=te] h2{font-size:30px}
#nr .actions{flex-wrap:wrap;gap:12px}
#nr .enquiry{background:#f5c564;color:#103d38}
#nr .intro .more{flex-basis:100%;margin-top:6px}
#nr .btn:focus-visible{outline:3px solid #2164a7;outline-offset:3px}
@media(max-width:980px){
#nr .links{display:none}
#nr .cards{grid-template-columns:repeat(2,1fr)}
#nr .intro{padding:30px}
#nr .family{object-position:48% center}
}
@media(max-width:760px){
#nr nav{min-height:78px;gap:6px}
#nr .brand{font-size:15px;gap:7px}
#nr .brand b{font-size:17px;padding:10px 7px}
#nr nav .call{display:none}
#nr #language{padding:6px 10px;font-size:13px}
#nr .hero,#nr .cards{grid-template-columns:1fr}
#nr .hero{border-radius:20px}
#nr .intro{padding:26px 20px}
#nr .intro p{font-size:16px;margin-bottom:18px}
#nr .family{aspect-ratio:1.65;height:auto}
#nr .row{margin:32px 0 18px;gap:16px}
#nr .tabs button{font-size:12px;padding:9px 10px}
#nr .tabs{gap:0}
#nr .actions{gap:10px;width:100%}
#nr .actions .enquiry{flex-basis:100%}
#nr .actions .btn{flex-grow:1;padding:12px 10px}
#nr #contact .btn{flex-basis:100%}
#nr .btn{font-size:14px;padding:12px 14px}
#nr .more{font-size:13px}
#nr #contact{padding:24px}
#nr .intro .more{display:none}
#nr .intro .call{display:flex}
#nr h1{margin:14px 0}
}
@media(min-width:761px){#nr .intro .call{display:none}}
"""

SCRIPT = """
<script>
(()=>{
const root=document.getElementById('nr');
const all=s=>root.querySelectorAll(s);
all('[data-te]').forEach(a=>a.dataset.en=a.href);
root.querySelector('#language').onclick=()=>{
root.lang=root.lang==='en'?'te':'en';
all('[data-te]').forEach(a=>a.href=root.lang==='te'?a.dataset.en.split('?')[0]+'?text='+a.dataset.te:a.dataset.en);
};
all('[data-tab]').forEach(b=>b.onclick=()=>{
all('[data-tab]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
all('article').forEach(x=>x.hidden=b.dataset.tab!=='0'&&x.dataset.kind!==b.dataset.tab);
});
all('a[href^="#"]').forEach(a=>a.onclick=e=>{e.preventDefault();root.querySelector(a.hash).scrollIntoView({behavior:'smooth'})});
})();
</script>
"""

if __name__ == "__main__":
    import streamlit as st
    st.set_page_config(page_title=NAME+" | LIC Agent, Khammam", layout="wide")
    # Only render this trusted, local template. No user HTML or remote scripts.
    st.html(page(), unsafe_allow_javascript=True)
