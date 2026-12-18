#!/usr/bin/env python3
"""ProductPilot static builder v3 (17 Dec 2026 redesign).
Menu: Home, Categories (dropdown, all departments), Hot Products, Top Deals,
Tech News, About. Digital Products menu slot reserved for later (Envato/Impact).
Honesty: no lab-tested claims, no fake affiliate IDs, prices approximate."""
import html, json, os, shutil, urllib.parse
from datetime import datetime
from content import AFFILIATE_TAGS, TRACKED_LINKS, SITE, UPDATED, CATEGORIES as CORE_CATS, GUIDES, NEWS as CORE_NEWS
from extra_content import EXTRA_CATEGORIES, EXTRA_NEWS
from guide_articles import ARTICLES
from news_articles import NEWS_ARTICLES
from faq_content import FAQ_SECTIONS, CATEGORY_FAQS
import daily_20261218 as DAILY

OUT = os.path.expanduser("~/workspace/deploys/productpilot-v2")
e = html.escape

# Unified categories: core 3 keep slugs; extra appended in menu order.
CAT_ORDER = ["electronics","kitchen","camera-drones","gaming","sports-outdoors",
 "baby-products","wedding","kindle-books","health-fitness","home-living",
 "beauty","toys","automotive","pet-supplies"]
_core = {c["slug"]: dict(c) for c in CORE_CATS}
_core["kitchen"]["name"] = "Kitchen & Home Gadgets"
_core["kitchen"].update(
  intro="Small kitchen appliances earn their place by being used weekly, cleaned easily and stored without a fight. Our kitchen guides compare published specs, December 2026 prices and patterns across owner reviews — research-based, with no fake lab claims.",
  look=["Capacity vs footprint: buy for the meals you actually cook, not holiday fantasies.","Cleaning decides long-term use: removable, dishwasher-safe parts win.","Wattage and max temperature tell you more than preset counts.","Replacement parts and warranty separate real brands from disposable no-names."],
  products=[dict(name="Ninja DZ201 Foodi 6-in-1 2-Basket Air Fryer",price="~$129–220",added="2026-12-17",
  detail="Dual independent baskets let you cook two foods two ways at once and finish together with Smart Finish. Six functions including air fry, roast and dehydrate. Note: AliExpress listings for this model showed much higher list prices (~$437 before discount, checked Dec 2026) than US retail (~$129 on Amazon) — compare the live price, seller and shipping before ordering.",
  who="Families who regularly cook a main and a side at different temperatures.")],
  related=["best-budget-air-fryers-small-kitchens","best-electric-kettles-under-50"])
_core["camera-drones"].update(
  intro="Cameras and creator gear reward honest budgeting: body, lens, card, battery and bag together. We explain autofocus, video limits and lens costs in plain language so beginners buy a complete kit, not a paperweight.",
  look=["Budget the whole kit: lens, fast card, spare battery and bag add 30–60%.","Autofocus quality matters more than megapixels for beginners.","Check lens prices in the mount before choosing a body.","4K60 and 10-bit only matter if you will actually edit that footage."],
  products=[], related=["best-budget-mirrorless-cameras-beginners","best-camera-tripods-under-100"])
_core["electronics"].update(
  intro="Everyday electronics — tablets, earbuds and more — where update policy and accessories decide real value. We compare specs and total cost, flag sale-price games, and say plainly which products to skip.",
  look=["Software update years decide how long a device stays safe and useful.","Total cost includes pen, case, charger and storage upgrades.","Sale prices are the real prices in this category — never pay list.","Battery claims: look at total hours with case/charging, not one charge."],
  products=[], related=["best-budget-tablets-for-students","best-wireless-earbuds-under-50"])
for _slug, _items in DAILY.EXTRA_PRODUCTS.items():
    for _c in EXTRA_CATEGORIES:
        if _c["slug"] == _slug: _c["products"].extend(_items)
for _slug, _items in DAILY.CORE_PRODUCTS.items():
    _core[_slug].setdefault("products", []).extend(_items)
_extra = {c["slug"]: c for c in EXTRA_CATEGORIES}
CATEGORIES = [_core[s] if s in _core else _extra[s] for s in CAT_ORDER]
CAT = {c["slug"]: c for c in CATEGORIES}
GUIDE = {g["slug"]: g for g in GUIDES}
NEWS = DAILY.NEWS + EXTRA_NEWS + CORE_NEWS
NEWS_ARTICLES.update(DAILY.NEWS_ARTICLES)

# Direct-brand ("Buy direct from [Brand]") links — Munjurul's instruction,
# 18 Dec 2026. Seeded ONLY for brands we are applying to on Impact.com whose
# products already exist on the site (Ninja + Shark via the SharkNinja
# program, Lenovo). URLs are the brands' official store homepages with no
# affiliate/tracking parameters (tracked=False): no partnership is claimed
# until a brand approves us. When Impact approval arrives, replace ONLY the
# "url" value below with the tracked Impact link and set tracked=True —
# rendering, labels and placement need no other change.
BRAND_DIRECT_LINKS = {
    "Ninja":  {"label": "Buy direct from Ninja",  "url": "https://www.sharkninja.com/",        "tracked": False},
    "Shark":  {"label": "Buy direct from Shark",  "url": "https://www.sharkninja.com/",        "tracked": False},
    "Lenovo": {"label": "Buy direct from Lenovo", "url": "https://www.lenovo.com/us/en/",      "tracked": False},
}

def brand_direct_link(name):
    """Config entry when the product name starts with a seeded brand."""
    for brand, cfg in BRAND_DIRECT_LINKS.items():
        if name == brand or name.startswith(brand + " "):
            return cfg
    return None

def retailer_links(name):
    q = urllib.parse.quote_plus(name)
    links = [("Amazon", f"https://www.amazon.com/s?k={q}" + (f"&tag={AFFILIATE_TAGS['amazon']}" if AFFILIATE_TAGS["amazon"] else "")),
             ("eBay", f"https://www.ebay.com/sch/i.html?_nkw={q}"),
             ("AliExpress", TRACKED_LINKS.get(name,{}).get("aliexpress") or f"https://www.aliexpress.com/wholesale?SearchText={q}")]
    html_links = "".join(
        f'<a class="btn{" primary" if i==0 else ""}" href="{u}" target="_blank" rel="sponsored nofollow noopener">{n}</a>'
        for i,(n,u) in enumerate(links))
    brand = brand_direct_link(name)
    if brand:
        rel = "sponsored nofollow noopener" if brand["tracked"] else "nofollow noopener"
        html_links += (f'<a class="btn brand" href="{brand["url"]}" target="_blank" '
                       f'rel="{rel}">{e(brand["label"])}</a>')
    return '<div class="buyrow"><span class="buy-label">Buy at:</span>' + html_links + "</div>"

def all_products():
    """(name, price, detail/verdict, who, category_slug, guide_slug_or_None, added)
    added = "YYYY-MM-DD" date the product was added, or None for the original
    catalogue. Homepage Hot Products sorts newest-first by added, so the daily
    content run only has to set added=<today> on each new product (P/Q/dict)
    and it surfaces on the homepage automatically."""
    out = []
    for g in GUIDES:
        for p in g["picks"]:
            out.append((p["name"], p["price"], p["verdict"], p["who"], g["cat"], g["slug"], p.get("added")))
    for c in CATEGORIES:
        for p in c.get("products",[]):
            if c["slug"] in _core:
                out.append((p["name"], p["price"], p["detail"], p["who"], c["slug"], p.get("guide","best-budget-air-fryers-small-kitchens"), p.get("added")))
    for c in EXTRA_CATEGORIES:
        for p in c["products"]:
            out.append((p["name"], p["price"], p["detail"], p["who"], c["slug"], None, p.get("added")))
    return out

CSS = """
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:Inter,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#17202a;background:#fbfcfe;line-height:1.65;overflow-x:hidden}
img,svg{max-width:100%}
a{color:#0369a1;text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1140px;margin:0 auto;padding:0 20px;width:100%}
.utility{background:#0b1c2c;color:#cbd5e1;font-size:.8rem}
.utility .wrap{display:flex;gap:16px;flex-wrap:wrap;padding-top:6px;padding-bottom:6px}
.utility a{color:#e2e8f0}.utility .spacer{flex:1}
.disclosure-strip{background:#0f2a43;color:#dbeafe;font-size:.85rem;padding:8px 0;text-align:center}
.disclosure-strip a{color:#fff;text-decoration:underline}
header{position:sticky;top:0;background:rgba(255,255,255,.97);border-bottom:1px solid #e5eaf0;z-index:50}
.nav{display:flex;align-items:center;gap:18px;padding-top:12px;padding-bottom:12px}
.logo{font-weight:900;font-size:1.4rem;color:#0f2a43;white-space:nowrap;flex-shrink:0}
.logo span{color:#f97316}.logo:hover{text-decoration:none}
.menu{display:flex;align-items:center;gap:4px;margin-left:auto;list-style:none;padding:0;margin-top:0;margin-bottom:0}
.menu>li{position:relative}
.menu>li>a{display:block;padding:9px 12px;color:#1e293b;font-weight:650;border-radius:9px;white-space:nowrap}
.menu>li>a:hover{background:#eff6ff;text-decoration:none}
.dropdown{position:absolute;top:calc(100% + 6px);left:0;background:#fff;border:1px solid #e5eaf0;border-radius:14px;box-shadow:0 18px 44px rgba(15,42,67,.16);padding:12px;min-width:520px;display:none;grid-template-columns:1fr 1fr;gap:2px;z-index:60}
.has-drop:hover .dropdown,.has-drop:focus-within .dropdown{display:grid}
.dropdown a{display:flex;gap:10px;align-items:center;padding:9px 11px;border-radius:9px;color:#1e293b;font-weight:600}
.dropdown a:hover{background:#f1f5f9;text-decoration:none}
.hamburger{display:none;margin-left:auto;background:#0f2a43;color:#fff;border:0;border-radius:10px;padding:10px 14px;font-size:1rem;font-weight:700;cursor:pointer;flex-shrink:0}
.mobile-menu{display:none;border-top:1px solid #e5eaf0;background:#fff;padding:8px 0 16px}
.mobile-menu.open{display:block}
.mobile-menu a{display:block;padding:11px 4px;color:#1e293b;font-weight:650;border-bottom:1px solid #f1f5f9}
.mobile-menu .sub a{padding-left:20px;font-weight:550;color:#475569}
.mobile-menu details summary{padding:11px 4px;font-weight:650;cursor:pointer;border-bottom:1px solid #f1f5f9;color:#1e293b}
@media(max-width:920px){.menu{display:none}.hamburger{display:block}}
.hero{background:linear-gradient(135deg,#0f2a43,#075985 55%,#0ea5e9);color:#fff;padding:56px 0 48px}
.hero h1{font-size:clamp(1.9rem,5vw,3.3rem);line-height:1.1;margin:.25em 0}
.hero p{max-width:720px;color:#e0f2fe;font-size:1.1rem}
.pill{display:inline-block;background:rgba(255,255,255,.16);padding:5px 12px;border-radius:999px;font-size:.84rem;font-weight:700}
section{padding:40px 0}
.section-alt{background:#fff;border-top:1px solid #eef2f7;border-bottom:1px solid #eef2f7}
h2{font-size:clamp(1.45rem,3.4vw,1.85rem);color:#0f2a43;margin:0 0 6px;line-height:1.25}
section h1{font-size:clamp(1.6rem,3.8vw,2.15rem);color:#0f2a43;margin:0 0 6px;line-height:1.22}
.sub{color:#64748b;margin:0 0 20px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:18px}
.card{background:#fff;border:1px solid #e5eaf0;border-radius:16px;padding:20px;box-shadow:0 4px 18px rgba(15,42,67,.05);display:flex;flex-direction:column}
.card h3{margin:.35em 0;color:#0f2a43;line-height:1.35}
.card h3 a{color:inherit;text-decoration:none}
.card h3 a:hover{color:#0369a1;text-decoration:underline}
.card .thumb-link{display:block}
.see-details{font-weight:700;white-space:nowrap}
.card p{flex:1}
.icon{font-size:1.9rem;line-height:1}
.meta{color:#64748b;font-size:.88rem}
.btn{display:inline-block;border:1.5px solid #0369a1;color:#0369a1;font-weight:700;padding:8px 13px;border-radius:10px;margin:3px 5px 3px 0;background:#fff;font-size:.94rem}
.btn.primary{background:#f97316;border-color:#f97316;color:#fff}
.btn.brand{background:#0f2a43;border-color:#0f2a43;color:#fff}
.btn:hover{text-decoration:none;filter:brightness(.96)}
.buyrow{margin-top:10px}.buy-label{font-weight:700;color:#475569;margin-right:4px;font-size:.92rem}
.price{font-weight:900;color:#ea580c;font-size:1.12rem}
article{max-width:840px;margin:0 auto;padding:36px 20px;width:100%}
article h1{font-size:clamp(1.8rem,4.6vw,2.7rem);line-height:1.16;color:#0f2a43}
.notice{background:#fff7ed;border:1px solid #fed7aa;border-radius:12px;padding:14px 16px;font-size:.95rem}
.quick{background:#eff6ff;border:1px solid #bfdbfe;border-radius:16px;padding:18px 20px;margin:20px 0}
.quick li{margin:8px 0}
.pick{background:#fff;border:1px solid #e5eaf0;border-radius:16px;padding:22px;margin:20px 0}
.pick h3{margin-top:0;color:#0f2a43}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:18px}
@media(max-width:640px){.cols{grid-template-columns:1fr}.wrap{padding:0 22px}section{padding:30px 0}.hero{padding:40px 0 34px}article{padding:28px 16px}.card{padding:17px}.pick{padding:18px}}
table{width:100%;border-collapse:collapse;background:#fff;font-size:.93rem}
th,td{border:1px solid #e5eaf0;padding:10px;text-align:left;vertical-align:top}
th{background:#0f2a43;color:#fff}
.tablewrap{overflow-x:auto;border-radius:12px;-webkit-overflow-scrolling:touch}
.newsletter{background:#0f2a43;color:#fff;border-radius:20px;padding:30px 26px}
.newsletter p{color:#cbd5e1}
input[type=email]{padding:12px;border-radius:10px;border:0;width:min(320px,100%);font-size:1rem}
footer{background:#0b1c2c;color:#cbd5e1;padding:44px 0 26px;margin-top:16px}
footer a{color:#e2e8f0}
.fgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr));gap:24px}
footer h4{color:#fff;margin:0 0 10px}
footer p{margin:0;line-height:2}
.copy{border-top:1px solid #1e3a52;margin-top:26px;padding-top:16px;font-size:.92rem;text-align:center}
.breadcrumb{font-size:.9rem;color:#64748b;margin-bottom:8px}
.popup-backdrop{position:fixed;inset:0;background:rgba(11,28,44,.55);display:none;align-items:center;justify-content:center;z-index:100;padding:18px}
.popup-backdrop.show{display:flex}
.popup{background:#fff;border-radius:20px;max-width:420px;width:100%;padding:28px 24px;position:relative;box-shadow:0 24px 60px rgba(0,0,0,.3)}
.popup h3{margin:0 0 8px;color:#0f2a43;font-size:1.35rem}
.popup .close{position:absolute;top:10px;right:12px;background:#f1f5f9;border:0;border-radius:999px;width:34px;height:34px;font-size:1.05rem;cursor:pointer}
.popup form{display:flex;flex-direction:column;gap:10px;margin-top:14px}
.popup input[type=email]{border:1.5px solid #cbd5e1;width:100%}
.popup .small{font-size:.85rem;color:#64748b}
figure{margin:22px 0}
figure img{width:100%;height:auto;max-height:460px;object-fit:cover;border-radius:16px;display:block}
figcaption{color:#64748b;font-size:.86rem;margin-top:8px;text-align:center}
article p{font-size:1.06rem}
article h2{margin-top:36px}
.guide-thumb{width:100%;height:170px;object-fit:cover;border-radius:12px;margin-bottom:12px;display:block}
.hero-stats{display:flex;gap:26px;flex-wrap:wrap;margin-top:26px}
.hero-stats div b{display:block;font-size:1.5rem;line-height:1.1}
.hero-stats div span{color:#bae6fd;font-size:.88rem}
.ai-chat-btn{position:fixed;right:calc(18px + env(safe-area-inset-right));bottom:calc(18px + env(safe-area-inset-bottom));z-index:130;background:linear-gradient(135deg,#f97316,#ea580c);color:#fff;border:0;border-radius:999px;padding:14px 20px;font-size:1rem;font-weight:800;cursor:pointer;white-space:nowrap;box-shadow:0 12px 32px rgba(234,88,12,.45);display:flex;align-items:center;gap:8px}
.ai-chat-btn:hover{filter:brightness(1.06);transform:translateY(-1px)}
.ai-chat-btn .ai-dot{width:9px;height:9px;border-radius:50%;background:#4ade80;box-shadow:0 0 0 3px rgba(74,222,128,.35);flex-shrink:0}
.ai-chat-panel{position:fixed;right:calc(18px + env(safe-area-inset-right));bottom:calc(86px + env(safe-area-inset-bottom));width:min(380px,calc(100vw - 24px));max-height:min(560px,calc(100dvh - 120px));background:#fff;border:1px solid #e5eaf0;border-radius:18px;box-shadow:0 24px 60px rgba(15,42,67,.28);z-index:129;display:none;flex-direction:column;overflow:hidden}
.ai-chat-panel.open{display:flex}
.ai-chat-head{background:#0f2a43;color:#fff;padding:14px 16px;display:flex;align-items:center;gap:10px}
.ai-chat-head b{font-size:1rem}
.ai-chat-head span{display:block;font-size:.8rem;color:#bae6fd;font-weight:500}
.ai-chat-close{margin-left:auto;background:rgba(255,255,255,.14);color:#fff;border:0;border-radius:999px;width:32px;height:32px;font-size:1rem;cursor:pointer;flex-shrink:0}
.ai-chat-msgs{padding:14px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;background:#f8fafc;flex:1;min-height:220px}
.ai-msg{max-width:86%;padding:10px 13px;border-radius:14px;font-size:.94rem;line-height:1.55;white-space:pre-wrap;word-break:break-word}
.ai-msg.bot{background:#fff;border:1px solid #e5eaf0;color:#1e293b;align-self:flex-start;border-bottom-left-radius:4px}
.ai-msg.user{background:#0369a1;color:#fff;align-self:flex-end;border-bottom-right-radius:4px}
.ai-msg.typing{color:#64748b;font-style:italic}
.ai-chat-form{display:flex;gap:8px;padding:12px;border-top:1px solid #e5eaf0;background:#fff}
.ai-chat-form input{flex:1;border:1.5px solid #cbd5e1;border-radius:999px;padding:11px 15px;font-size:.95rem;min-width:0}
.ai-chat-form button{background:#f97316;color:#fff;border:0;border-radius:999px;padding:11px 18px;font-weight:800;cursor:pointer;flex-shrink:0}
.ai-chat-form button:disabled{opacity:.55;cursor:default}
.ai-chat-note{font-size:.74rem;color:#94a3b8;text-align:center;padding:0 12px 10px;background:#fff}
.site-search{position:relative;margin-left:6px;flex:0 1 240px;min-width:150px}
.site-search input{width:100%;border:1.5px solid #cbd5e1;border-radius:999px;padding:10px 16px 10px 38px;font-size:.95rem;background:#f8fafc url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%2364748b' stroke-width='2.4'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='m20 20-3.8-3.8'/%3E%3C/svg%3E") no-repeat 14px center}
.site-search input:focus{outline:2px solid #f97316;outline-offset:1px;background-color:#fff}
.search-results{position:absolute;top:calc(100% + 8px);right:0;width:min(360px,calc(100vw - 24px));background:#fff;border:1px solid #e5eaf0;border-radius:14px;box-shadow:0 20px 50px rgba(15,42,67,.25);z-index:140;display:none;overflow:hidden;max-height:min(420px,70dvh);overflow-y:auto}
.search-results.open{display:block}
.search-results a{display:block;padding:10px 14px;color:#1e293b;border-bottom:1px solid #f1f5f9}
.search-results a:last-child{border-bottom:0}
.search-results a:hover,.search-results a.active{background:#fff7ed;text-decoration:none}
.search-results a b{display:block;font-size:.93rem;line-height:1.35}
.search-results a span{font-size:.78rem;color:#64748b}
.search-none{padding:14px;font-size:.9rem;color:#64748b}
@media(max-width:920px){.site-search{flex:1 1 130px;min-width:0;margin-left:8px}.hamburger{margin-left:8px}.ai-chat-btn{right:calc(14px + env(safe-area-inset-right));bottom:calc(14px + env(safe-area-inset-bottom));padding:13px 17px}.ai-chat-panel{right:12px;left:12px;width:auto;bottom:calc(80px + env(safe-area-inset-bottom));max-height:calc(100dvh - 110px)}}
"""

JS = """
(function(){
 var btn=document.getElementById('hamburger'),mm=document.getElementById('mobile-menu');
 if(btn&&mm){btn.addEventListener('click',function(){var open=mm.classList.toggle('open');btn.setAttribute('aria-expanded',open);btn.textContent=open?'\\u2715 Close':'\\u2630 Menu';});}
 // Subscribe popup: once, dismissible, remembered. No backend: mailto route.
 try{
  if(!localStorage.getItem('pp-subscribe-dismissed')){
   setTimeout(function(){
    var p=document.getElementById('subscribe-popup');
    if(p){p.classList.add('show');}
   },9000);
  }
 }catch(e){}
 var close=document.getElementById('popup-close'),pop=document.getElementById('subscribe-popup');
 function dismiss(){if(pop)pop.classList.remove('show');try{localStorage.setItem('pp-subscribe-dismissed','1');}catch(e){}}
 if(close)close.addEventListener('click',dismiss);
 if(pop)pop.addEventListener('click',function(ev){if(ev.target===pop)dismiss();});
 var form=document.getElementById('popup-form');
 if(form)form.addEventListener('submit',function(){try{localStorage.setItem('pp-subscribe-dismissed','1');}catch(e){}});

 // Site search: client-side over /search-index.json (real pages only).
 var sForm=document.getElementById('site-search'),sInput=document.getElementById('site-search-input'),
     sBox=document.getElementById('search-results'),sIndex=null,sLoading=false,sHits=[];
 function loadIndex(){if(sIndex||sLoading)return;sLoading=true;
  fetch('/search-index.json').then(function(r){return r.json();}).then(function(d){sIndex=d;renderSearch();}).catch(function(){sIndex=[];renderSearch();});}
 function escHtml(t){return t.replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
 function renderSearch(){
  if(!sBox)return;
  var q=sInput.value.trim().toLowerCase();
  if(q.length<2){sBox.classList.remove('open');sInput.setAttribute('aria-expanded','false');sHits=[];return;}
  if(!sIndex){sBox.innerHTML='<div class="search-none">Searching\u2026</div>';sBox.classList.add('open');return;}
  var words=q.split(/\\s+/);
  sHits=sIndex.filter(function(it){var hay=(it.t+' '+it.c+' '+it.k).toLowerCase();
   return words.every(function(w){return hay.indexOf(w)>-1;});})
   .sort(function(a,b){return (b.t.toLowerCase().indexOf(q)>-1)-(a.t.toLowerCase().indexOf(q)>-1);}).slice(0,8);
  if(!sHits.length){sBox.innerHTML='<div class="search-none">No matches for \u201c'+escHtml(sInput.value.trim())+'\u201d. Try \u201cair fryer\u201d, \u201ckindle\u201d or \u201cearbuds\u201d.</div>';}
  else{sBox.innerHTML=sHits.map(function(it){return '<a href="'+it.u+'" role="option"><b>'+escHtml(it.t)+'</b><span>'+escHtml(it.c)+'</span></a>';}).join('');}
  sBox.classList.add('open');sInput.setAttribute('aria-expanded','true');
 }
 if(sForm&&sInput){
  sInput.addEventListener('focus',loadIndex);
  sInput.addEventListener('input',function(){loadIndex();renderSearch();});
  sForm.addEventListener('submit',function(ev){ev.preventDefault();
   if(sHits.length){window.location.href=sHits[0].u;}else{renderSearch();}});
  document.addEventListener('click',function(ev){if(!sForm.contains(ev.target)){sBox.classList.remove('open');sInput.setAttribute('aria-expanded','false');}});
  sInput.addEventListener('keydown',function(ev){if(ev.key==='Escape'){sBox.classList.remove('open');sInput.blur();}});
 }
 // AI chat widget (floating, bottom-right). Talks to /api/chat; no key in client code.
 var chatBtn=document.getElementById('ai-chat-btn'),panel=document.getElementById('ai-chat-panel'),
     chatClose=document.getElementById('ai-chat-close'),chatForm=document.getElementById('ai-chat-form'),
     chatInput=document.getElementById('ai-chat-input'),chatMsgs=document.getElementById('ai-chat-msgs'),
     chatSend=document.getElementById('ai-chat-send'),history=[],greeted=false;
 function addMsg(text,who){var d=document.createElement('div');d.className='ai-msg '+who;d.textContent=text;chatMsgs.appendChild(d);chatMsgs.scrollTop=chatMsgs.scrollHeight;return d;}
 function toggleChat(open){
  panel.classList.toggle('open',open);
  chatBtn.setAttribute('aria-expanded',open);
  if(open){if(!greeted){greeted=true;addMsg("Hi! I'm the ProductPilot AI assistant. Tell me what you're shopping for and your budget, and I'll help you compare options and find the right guide.",'bot');}setTimeout(function(){chatInput.focus();},60);}
 }
 if(chatBtn&&panel){
  chatBtn.addEventListener('click',function(){toggleChat(!panel.classList.contains('open'));});
  chatClose.addEventListener('click',function(){toggleChat(false);});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&panel.classList.contains('open'))toggleChat(false);});
  chatForm.addEventListener('submit',function(ev){
   ev.preventDefault();
   var text=chatInput.value.trim();
   if(!text)return;
   chatInput.value='';
   addMsg(text,'user');
   history.push({role:'user',content:text});
   var typing=addMsg('Thinking\\u2026','bot typing');
   chatSend.disabled=true;
   fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({messages:history.slice(-10)})})
    .then(function(r){return r.json().catch(function(){return{};});})
    .then(function(data){
     typing.remove();
     var reply=(data&&data.reply)||"Sorry, I couldn't reply just now. Please try again, or email hello@getproductpilot.site.";
     addMsg(reply,'bot');
     history.push({role:'assistant',content:reply});
    })
    .catch(function(){
     typing.remove();
     addMsg("Sorry, the chat couldn't connect. Please check your connection and try again, or email hello@getproductpilot.site.",'bot');
    })
    .finally(function(){chatSend.disabled=false;chatInput.focus();});
  });
 }
})();
"""

def header_html():
    drop = "".join(f'<a href="/{c["slug"]}/"><span>{c["icon"]}</span>{e(c["name"])}</a>' for c in CATEGORIES)
    mobile_cats = "".join(f'<a href="/{c["slug"]}/">{c["icon"]} {e(c["name"])}</a>' for c in CATEGORIES)
    return f"""<div class="utility"><div class="wrap">
<a href="/about/">About</a><a href="/faq/">FAQ</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms &amp; Conditions</a><span class="spacer"></span><span>Research-based · No fake lab claims</span>
</div></div>
<div class="disclosure-strip">Reader-supported buying guides. Some links (including AliExpress) may earn us a commission — at no extra cost to you. <a href="/affiliate-disclosure/">How we make money</a></div>
<header><div class="wrap nav">
<a class="logo" href="/">Product<span>Pilot</span></a>
<ul class="menu">
<li><a href="/">Home</a></li>
<li class="has-drop"><a href="/categories/" aria-haspopup="true">Categories ▾</a><div class="dropdown">{drop}</div></li>
<li><a href="/hot-products/">🔥 Hot Products</a></li>
<li><a href="/top-deals/">Top Deals</a></li>
<li><a href="/news/">Tech News</a></li>
<li><a href="/about/">About</a></li>
</ul>
<form class="site-search" id="site-search" role="search" autocomplete="off">
<input id="site-search-input" type="search" placeholder="Search products, guides…" aria-label="Search ProductPilot" aria-expanded="false" aria-controls="search-results">
<div class="search-results" id="search-results" role="listbox" aria-label="Search results"></div>
</form>
<button class="hamburger" id="hamburger" aria-expanded="false" aria-controls="mobile-menu">☰ Menu</button>
</div>
<div class="wrap"><nav class="mobile-menu" id="mobile-menu" aria-label="Mobile">
<a href="/">Home</a>
<details><summary>Categories</summary><div class="sub"><a href="/categories/">All Categories</a>{mobile_cats}</div></details>
<a href="/hot-products/">🔥 Hot Products</a>
<a href="/top-deals/">Top Deals</a>
<a href="/news/">Tech News</a>
<a href="/about/">About</a>
<a href="/contact/">Contact</a>
</nav></div>
</header>"""

def footer_html():
    cats = "<br>".join(f'<a href="/{c["slug"]}/">{e(c["name"])}</a>' for c in CATEGORIES[:7])
    cats2 = "<br>".join(f'<a href="/{c["slug"]}/">{e(c["name"])}</a>' for c in CATEGORIES[7:])
    return f"""<footer><div class="wrap"><div class="fgrid">
<div><h4>ProductPilot</h4><p style="line-height:1.6">Honest, research-based buying guides across every product category — plus short tech news that respects your time.</p></div>
<div><h4>Categories</h4><p>{cats}</p></div>
<div><h4>More Categories</h4><p>{cats2}<br><a href="/categories/">All Categories</a></p></div>
<div><h4>Explore</h4><p><a href="/hot-products/">Hot Products</a><br><a href="/top-deals/">Top Deals</a><br><a href="/news/">Tech News</a><br><a href="/about/">About Us</a><br><a href="/faq/">FAQ</a><br><a href="/contact/">Contact</a></p></div>
<div><h4>Legal</h4><p><a href="/privacy-policy/">Privacy Policy</a><br><a href="/terms/">Terms &amp; Conditions</a><br><a href="/disclaimer/">Disclaimer</a><br><a href="/affiliate-disclosure/">Affiliate Disclosure</a></p></div>
</div><div class="copy">© 2026 <a href="https://munjurulislam.com">MD Munjurul Islam</a> · Prices may change.</div>
</div></footer>
<div class="popup-backdrop" id="subscribe-popup" role="dialog" aria-modal="true" aria-labelledby="popup-title">
<div class="popup"><button class="close" id="popup-close" aria-label="Close">✕</button>
<h3 id="popup-title">Get deal &amp; guide alerts</h3>
<p>One short email when we publish a new buying guide or spot a genuinely good deal. No spam, ever.</p>
<form id="popup-form" action="mailto:hello@getproductpilot.site" method="get">
<input type="hidden" name="subject" value="Subscribe me to ProductPilot alerts">
<input type="email" name="body" required placeholder="you@example.com" aria-label="Your email address">
<button class="btn primary" type="submit" style="text-align:center">Subscribe</button>
</form>
<p class="small">Honest note: we don't run a mailing-list server yet, so Subscribe opens your email app with a pre-filled message to us — just press send there and you're on the list. We will never claim a signup worked before it really did.</p>
</div></div>
<button class="ai-chat-btn" id="ai-chat-btn" aria-expanded="false" aria-controls="ai-chat-panel" aria-label="Chat with the ProductPilot AI assistant"><span class="ai-dot" aria-hidden="true"></span>💬 Ask AI</button>
<div class="ai-chat-panel" id="ai-chat-panel" role="dialog" aria-label="ProductPilot AI assistant">
<div class="ai-chat-head"><div><b>ProductPilot AI Assistant</b><span>Shopping help · powered by AI, not a human</span></div>
<button class="ai-chat-close" id="ai-chat-close" aria-label="Close chat">✕</button></div>
<div class="ai-chat-msgs" id="ai-chat-msgs" aria-live="polite"></div>
<form class="ai-chat-form" id="ai-chat-form">
<input id="ai-chat-input" type="text" maxlength="1000" placeholder="Ask about a product or budget…" aria-label="Your message" autocomplete="off">
<button type="submit" id="ai-chat-send">Send</button>
</form>
<div class="ai-chat-note">AI answers can be wrong — always check the retailer page for current price and specs.</div>
</div>
<script>{JS}</script>"""

# --- SEO helpers (17 Dec 2026 technical pass) ---
CAT_META = {
 "electronics":"Best budget electronics: student tablets, wireless earbuds and everyday tech compared on specs, updates and total cost \u2014 honest picks, no fake lab claims.",
 "kitchen":"Best kitchen gadgets for small homes: budget air fryers, electric kettles and compact appliances compared on size, cleaning and owner reviews. Honest picks.",
 "camera-drones":"Best beginner camera gear: budget mirrorless cameras, tripods and creator kit explained simply, with total kit costs, lens advice and honest pros and cons.",
 "gaming":"Best budget gaming accessories: controllers, headsets and handheld gear for PC, PlayStation, Xbox and Switch, compared on comfort, latency and reliability.",
 "sports-outdoors":"Best budget camping and hiking gear for beginners: tents, headlamps, bottles and shoes chosen for real weather, durability and honest value for money.",
 "baby-products":"Best baby products for new parents: safe, practical essentials like carriers, bottles and playards \u2014 what you truly need, what to skip, and why it matters.",
 "wedding":"Wedding registry must-haves couples actually use: stand mixers, luggage and first-home essentials chosen for weekly use, durability and honest long-term value.",
 "kindle-books":"Kindle vs Kobo and the best e-readers and reading lights compared: warm light, waterproofing, library support and battery life explained for daily readers.",
 "health-fitness":"Best home health and fitness gear: smart scales, fitness trackers and blood pressure monitors compared honestly \u2014 helpful trends, without medical hype.",
 "home-living":"Best home gadgets under $50 and beyond: vacuums, air purifiers and lamps that make everyday life easier, chosen for repairability and running costs.",
 "beauty":"Best budget beauty tools: hair dryers, grooming trimmers and skincare essentials with honest expectations \u2014 what each device can and cannot really do.",
 "toys":"Best educational toys by age: durable, open-ended building sets and art kits kids actually play with, with age-safety notes for parents buying with confidence.",
 "automotive":"Best car accessories under $50 and emergency essentials: jump starters, tyre inflators and phone mounts that work on the bad day, not just in the glovebox.",
 "pet-supplies":"Best pet supplies for new cat and dog owners: automatic feeders, water fountains and everyday care chosen to be practical, washable and safe for pets.",
}
STATIC_META = {
 "about":"About ProductPilot: research-based buying guides across 14 categories, edited by MD Munjurul Islam. How we compare specs, prices and owner reviews \u2014 honestly.",
 "contact":"Contact ProductPilot at hello@getproductpilot.site for questions, corrections, product requests or partnerships. We read every message and reply by email.",
 "privacy-policy":"ProductPilot privacy policy: what data we collect, how affiliate links and cookies work, and how to ask us to delete your email correspondence with us.",
 "affiliate-disclosure":"ProductPilot affiliate disclosure: how commissions work, why they never buy positive coverage, and why prices shown are approximate and may change.",
 "terms":"ProductPilot terms and conditions: using getproductpilot.site, accuracy of prices and specifications, affiliate links, intellectual property and liability.",
 "disclaimer":"ProductPilot disclaimer: research-based guides for general information, approximate prices that may change, external links, and health content limits.",
}

def item_list(name, items):
    """ItemList schema without offers/prices (no fake Product schema)."""
    els = []
    for i, (n, u) in enumerate(items, 1):
        el = {"@type":"ListItem","position":i,"name":n}
        if u: el["url"] = SITE + u
        els.append(el)
    return {"@context":"https://schema.org","@type":"ItemList","name":name,
            "numberOfItems":len(els),"itemListElement":els}

def meta_truncate(text, limit=155):
    text = " ".join(text.split())
    if len(text) <= limit: return text
    return text[:limit-1].rsplit(" ",1)[0].rstrip(",;:") + "\u2026"

_IMG_DIMS = {}
def dims_attr(fn):
    """width/height attributes from the actual JPEG, to prevent layout shift."""
    if fn not in _IMG_DIMS:
        dims = None
        try:
            data = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets",fn),"rb").read()
            i = 2
            while i < len(data)-9:
                if data[i] != 0xFF: i += 1; continue
                marker = data[i+1]
                if marker in (0xC0,0xC1,0xC2):
                    h = int.from_bytes(data[i+5:i+7],"big"); w = int.from_bytes(data[i+7:i+9],"big")
                    dims = (w,h); break
                seg = int.from_bytes(data[i+2:i+4],"big"); i += 2 + seg
        except Exception:
            dims = None
        _IMG_DIMS[fn] = dims
    d = _IMG_DIMS[fn]
    return f' width="{d[0]}" height="{d[1]}"' if d else ""

# Impact.com verification/tracking script (added 18 Dec 2026)
IMPACT_SCRIPT = """<script type="text/javascript">(function(i,m,p,a,c,t){c.ire_o=p;c[p]=c[p]||function(){(c[p].a=c[p].a||[]).push(arguments)};t=a.createElement(m);var z=a.getElementsByTagName(m)[0];t.async=1;t.src=i;z.parentNode.insertBefore(t,z)})('https://utt.impactcdn.com/P-A2515153-8a0c-4d62-997a-3b1948763ca91.js','script','impactStat',document,window);impactStat('transformLinks');impactStat('trackImpression');</script>"""

def page(path,title,desc,body,extra="",og_image=None,og_type="website",published=None,
         modified=None,breadcrumbs=None,ld_blocks=None,homepage=False,
         robots="index, follow, max-image-preview:large"):
    url = SITE + path
    img = (SITE + "/images/" + og_image) if og_image else SITE + "/og.png"
    blocks = []
    if homepage:
        blocks.append({"@context":"https://schema.org","@graph":[
            {"@type":"Organization","@id":SITE+"/#organization","name":"ProductPilot",
             "url":SITE+"/","logo":SITE+"/og.png","email":"hello@getproductpilot.site"},
            {"@type":"WebSite","@id":SITE+"/#website","name":"ProductPilot","url":SITE+"/",
             "publisher":{"@id":SITE+"/#organization"}}]})
    if breadcrumbs is None:
        breadcrumbs = [("Home","/")] if path == "/" else [("Home","/"),(title,path)]
    blocks.append({"@context":"https://schema.org","@type":"BreadcrumbList",
        "itemListElement":[{"@type":"ListItem","position":i,"name":n,"item":SITE+u}
                           for i,(n,u) in enumerate(breadcrumbs,1)]})
    if ld_blocks: blocks.extend(ld_blocks)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(b)}</script>' for b in blocks)
    article_meta = ""
    if og_type == "article":
        if published: article_meta += f'<meta property="article:published_time" content="{published}">'
        if modified: article_meta += f'<meta property="article:modified_time" content="{modified}">'
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="ejet2rwLZztA24msG7R-iOYwE1kbkjh5hFVrh95DbwQ" />
{IMPACT_SCRIPT}
<title>{e(title)} | ProductPilot</title><meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}"><meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="ProductPilot"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">{article_meta}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">
<link rel="icon" href="/favicon.svg">
<link rel="stylesheet" href="/styles.css">{ld_html}{extra}</head>
<body>{header_html()}{body}{footer_html()}</body></html>"""

def write(path, content):
    full = os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f: f.write(content)

def guide_card(g):
    c = CAT[g["cat"]]
    art = ARTICLES.get(g["slug"], {})
    thumb = f'<a class="thumb-link" href="/guides/{g["slug"]}/" aria-label="Read the guide: {e(g["title"])}"><img class="guide-thumb" src="/images/{art["hero"][0]}" alt="{e(art["hero"][1])}"{dims_attr(art["hero"][0])} loading="lazy"></a>' if art.get("hero") else f'<div class="icon">{c["icon"]}</div>'
    return f'<div class="card">{thumb}<div class="meta">{e(c["name"])} · Updated {UPDATED}</div><h3><a href="/guides/{g["slug"]}/">{e(g["title"])}</a></h3><p>{e(g["desc"])}</p><div><a class="btn primary" href="/guides/{g["slug"]}/">Read the guide</a></div></div>'

def news_card(n):
    art = NEWS_ARTICLES.get(n["slug"])
    thumb = f'<a class="thumb-link" href="/news/{n["slug"]}/" aria-label="Read update: {e(n["title"])}"><img class="guide-thumb" src="/images/{art[0]}" alt="{e(art[1])}"{dims_attr(art[0])} loading="lazy"></a>' if art else ""
    return f'<div class="card">{thumb}<div class="meta">Tech News · {n["date"]}</div><h3><a href="/news/{n["slug"]}/">{e(n["title"])}</a></h3><p>{e(n["body"][0][:150])}…</p><div><a class="btn" href="/news/{n["slug"]}/">Read update</a></div></div>'


# Product-type stock photos (Pexels free licence) — category illustration, not brand shots.
# Pools: each product type has several variants; product_image() picks by name hash so
# cards on one page differ, and guide hero/news images are never reused on product cards.
PRODUCT_IMAGES = [
 (("air fryer","af101","turbofry","tasti-crisp","turboblaze","pro le"),[("prod-airfryer-a.jpg","An air fryer on a kitchen counter beside a tray of cookies"),("prod-airfryer-b.jpg","Crispy chicken pieces in a modern air fryer"),("air-fryer-food.jpg","A colourful home-cooked meal bowl with vegetables"),("prod-airfryer-c.jpg","Freshly fried french fries"),("prod-airfryer-d.jpg","Crispy french fries with herbs on a plate")]),
 (("kettle","chefman lightning"),[("prod-kettle-a.jpg","A glass electric kettle in close-up"),("prod-kettle-b.jpg","An electric kettle with mugs waiting on a kitchen counter"),("prod-kettle-c.jpg","A white electric kettle on a kitchen counter"),("prod-kettle-d.jpg","A retro white electric kettle on a kitchen counter"),("prod-kettle-e.jpg","A black kettle on a wooden counter in a minimalist kitchen")]),
 (("tripod","gorillapod","manfrotto","smallrig","neewer"),[("prod-tripod-a.jpg","A video camera with microphone mounted on a tripod"),("prod-tripod-b.jpg","A classic camera sitting on a tripod"),("tripod-indoor.jpg","Two tripods standing on a wooden floor indoors"),("prod-tripod-c.jpg","A camera with zoom lens mounted on a tripod"),("prod-tripod-d.jpg","A camera on a tripod by the waterfront")]),
 (("camera","eos","zv-e10","nikon z"),[("prod-camera-a.jpg","A modern mirrorless camera on a table"),("prod-camera-b.jpg","A mirrorless camera beside a detachable lens"),("camera-video.jpg","A camera recording video on a rig with an external monitor"),("prod-camera-c.jpg","A mirrorless camera and lens against a yellow backdrop"),("prod-camera-d.jpg","Two mirrorless cameras with lenses on wood")]),
 (("ipad","galaxy tab","lenovo tab","fire hd"),[("prod-tablet-a.jpg","A tablet with stylus on a white desk"),("prod-tablet-b.jpg","A tablet beside a cup of coffee on a desk"),("tablet-study.jpg","A student working at a desk with laptop and headphones by a window"),("prod-tablet-c.jpg","A tablet with portable keyboard and headphones on a desk"),("prod-tablet-d.jpg","A tablet and smartphone on an office desk")]),
 (("earbuds","buds","soundcore","earfun","jlab"),[("prod-earbuds-a.jpg","Wireless earbuds and case on a white table"),("prod-earbuds-b.jpg","Wireless earbuds and charging case on a wooden surface"),("prod-earbuds-c.jpg","Black wireless earbuds on a pastel green desk"),("prod-earbuds-d.jpg","White wireless earbuds and case on a reflective surface"),("prod-earbuds-e.jpg","Black wireless earbuds with charging case on a dark background")]),
 (("controller",),[("prod-controller-a.jpg","A white wireless game controller"),("prod-controller-b.jpg","A black game controller on a blue background"),("prod-controller-c.jpg","A black wireless game controller on a colourful mat")]),
 (("headset",),[("prod-headset.jpg","A gaming headset being worn")]),
 (("headlamp",),[("prod-headlamp.jpg","A hiker using a headlamp at night")]),
 (("baby bottle",),[("prod-baby-bottle.jpg","Feeding a baby with a bottle")]),
 (("bottle",),[("prod-bottle.jpg","A water bottle on a hiking trail")]),
 (("tent",),[("prod-tent.jpg","A camping tent in the forest")]),
 (("hiking shoes",),[("prod-shoes.jpg","Hiking boots on rocky ground")]),
 (("baby carrier","playard","sound machine"),[("prod-baby.jpg","A parent carrying a baby in a carrier"),("prod-baby-a.jpg","A sleeping baby wrapped in a blanket"),("prod-baby-b.jpg","A mother carrying her sleeping baby")]),
 (("stand mixer",),[("prod-mixer.jpg","A stand mixer on a kitchen counter")]),
 (("luggage",),[("prod-luggage.jpg","Suitcases ready for travel")]),
 (("indoor grill",),[("prod-grill.jpg","Food cooking on an indoor grill")]),
 (("instant pot",),[("kettle-kitchen.jpg","A warm home kitchen counter")]),
 (("kindle","kobo"),[("prod-ereader.jpg","Reading on an e-reader"),("prod-ereader-a.jpg","Reading an e-book reader with a cup of coffee"),("prod-ereader-b.jpg","An e-reader with coffee and berries on a bed")]),
 (("book light",),[("prod-book.jpg","Reading a book at home")]),
 (("scale",),[("prod-scale.jpg","Standing on a bathroom scale"),("prod-scale-a.jpg","Feet in socks standing on a bathroom scale")]),
 (("fitbit",),[("prod-fitness.jpg","A fitness tracker on a wrist")]),
 (("blood pressure",),[("prod-pressure.jpg","An upper-arm blood pressure monitor")]),
 (("vacuum","dustbuster"),[("prod-vacuum.jpg","A vacuum cleaner at home"),("prod-vacuum-a.jpg","A vacuum cleaner on a patterned carpet")]),
 (("air purifier",),[("prod-airpurifier.jpg","An air purifier beside a houseplant")]),
 (("floor lamp",),[("prod-lamp.jpg","A floor lamp in a living room")]),
 (("hair",),[("prod-hair.jpg","Hair styling at a salon"),("prod-hair-a.jpg","A red hair dryer in close-up")]),
 (("multigroom",),[("prod-grooming.jpg","Trimming a beard with an electric trimmer")]),
 (("cerave","cream"),[("prod-skincare.jpg","Applying skincare cream")]),
 (("lego","magna-tiles","building blocks"),[("prod-lego.jpg","Colourful building bricks"),("prod-lego-a.jpg","Colourful toy building blocks scattered on a carpet"),("prod-lego-b.jpg","Pink and white toy building blocks in close-up")]),
 (("crayola","art case"),[("prod-crayon.jpg","Colourful art pencils")]),
 (("jump starter",),[("prod-car-battery.jpg","Jump-starting a car battery")]),
 (("air compressor",),[("prod-tire.jpg","Inflating a car tyre")]),
 (("car mount",),[("news-smartphone.jpg","A person using a smartphone")]),
 (("car wash",),[("prod-carwash.jpg","Washing a car")]),
 (("cat feeder","pet water fountain"),[("prod-cat.jpg","A cat drinking water"),("prod-cat-a.jpg","A cat drinking water from a sink")]),
 (("dog toy","deshedding"),[("prod-dog.jpg","A puppy playing with a toy"),("prod-dog-a.jpg","A small dog playing with a plush toy on a sofa")]),
]
# DZ201 override must stay visually distinct from AF101's prod-airfryer-a.jpg
# (kitchen-counter scene). prod-ninja-dz201.jpg is the actual dual-basket
# appliance photo from the tracked AliExpress listing (item 3256808969913198,
# fetched 18 Dec 2026 at Munjurul's request; food-only Pexels shot rejected).
IMAGE_OVERRIDES = dict(DAILY.IMAGE_OVERRIDES)
IMAGE_OVERRIDES.update({"Ninja DZ201 Foodi 6-in-1 2-Basket Air Fryer": ("prod-ninja-dz201.jpg","Ninja DZ201 Foodi dual-basket air fryer with both baskets open — fries in one, breaded food in the other")})
_IMG_ASSIGN = None
def product_image(name):
    # Assign variants by cycling through each type pool in catalogue order, so
    # same-type cards on one page get different images (pool >= type count).
    global _IMG_ASSIGN
    if _IMG_ASSIGN is None:
        _IMG_ASSIGN = {}; counters = {}
        for p in all_products():
            low = p[0].lower()
            for keys, pool in PRODUCT_IMAGES:
                if any(k in low for k in keys):
                    i = counters.get(keys[0], 0); counters[keys[0]] = i + 1
                    _IMG_ASSIGN[p[0]] = pool[i % len(pool)]
                    break
    if name in IMAGE_OVERRIDES: return IMAGE_OVERRIDES[name]
    return _IMG_ASSIGN.get(name)

def product_card(p):
    name,price,detail,who,cat,guide = p[:6]
    c = CAT[cat]
    dest = f"/guides/{guide}/" if guide else f"/{cat}/"
    img = product_image(name)
    thumb = f'<a class="thumb-link" href="{dest}" aria-label="See details: {e(name)}"><img class="guide-thumb" src="/images/{img[0]}" alt="{e(img[1])}"{dims_attr(img[0])} loading="lazy"></a>' if img else ""
    return f"""<div class="card">{thumb}<div class="meta">{c["icon"]} {e(c["name"])}</div>
<h3><a href="{dest}">{e(name)}</a></h3><p class="price">{e(price)} <span class="meta">(approx., Dec 2026 — may change)</span></p>
<p>{e(detail)}</p><p><strong>Who it's for:</strong> {e(who)}... <a class="see-details" href="{dest}">See details</a></p>
{retailer_links(name)}</div>"""

def cat_card(c):
    n_guides = len([g for g in GUIDES if g["cat"]==c["slug"]])
    n_prod = len(c.get("products",[])) + sum(len(g["picks"]) for g in GUIDES if g["cat"]==c["slug"])
    return f'<div class="card"><div class="icon">{c["icon"]}</div><h3><a href="/{c["slug"]}/">{e(c["name"])}</a></h3><p>{e(c["tagline"])}</p><div class="meta">{n_prod} product picks{(" · "+str(n_guides)+" guides") if n_guides else ""}</div><div style="margin-top:10px"><a class="btn" href="/{c["slug"]}/">Browse {e(c["name"])}</a></div></div>'

HOT_NAMES = ["Ninja AF101 4-Quart","Apple iPad (A16) 128GB","Canon EOS R50 (18-45mm kit)",
 "Soundcore P31i by Anker","Amazon Kindle Paperwhite (2024)","8BitDo Ultimate 2C Wireless Controller",
 "KitchenAid Artisan Series 5 Stand Mixer","NOCO Boost Plus GB40 Jump Starter",
 "Ergobaby Omni 360 Baby Carrier","Fitbit Charge 6","COSORI TurboBlaze 6-Quart","Sony ZV-E10 (16-50mm kit)"]
DEAL_NAMES = ["Chefman TurboFry 3.6-Quart","Mueller Ultra 1.8L Glass Kettle","JLab Go Pop ANC",
 "K&F Concept 64-inch Aluminum Tripod","Samsung Galaxy Tab A9+","Glocusent LED Book Light",
 "RENPHO Smart Scale","AstroAI Portable Air Compressor","KONG Classic Dog Toy",
 "Revlon One-Step Volumizer Hair Dryer Brush","CeraVe Moisturizing Cream","Veken 2.8L Pet Water Fountain"]

def search_index():
    """Client-side search index: only real pages (products, guides, news,
    categories). Products link to their guide/category page, same as cards."""
    items, seen = [], set()
    for name, price, detail, who, cat, guide, added in all_products():
        url = f"/guides/{guide}/" if guide else f"/{cat}/"
        if (name, url) in seen: continue
        seen.add((name, url))
        items.append({"t": name, "u": url, "c": f"Product · {CAT[cat]['name']}",
                      "k": f"{detail} {who} {price}"[:220]})
    for g in GUIDES:
        items.append({"t": g["title"], "u": f"/guides/{g['slug']}/",
                      "c": f"Buying guide · {CAT[g['cat']]['name']}", "k": g["desc"][:220]})
    for n in NEWS:
        items.append({"t": n["title"], "u": f"/news/{n['slug']}/",
                      "c": "Tech News", "k": (n["body"][0] if n.get("body") else "")[:220]})
    for c in CATEGORIES:
        items.append({"t": c["name"], "u": f"/{c['slug']}/",
                      "c": "Category", "k": c.get("tagline", "")[:220]})
    return items


def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    write("/styles.css", CSS)
    write("/search-index.json", json.dumps(search_index(), ensure_ascii=False))
    assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
    if os.path.isdir(assets):
        shutil.copytree(assets, os.path.join(OUT, "images"))
    write("/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="#0f2a43"/><text x="50" y="68" font-size="56" text-anchor="middle" fill="#f97316" font-family="Arial" font-weight="bold">P</text></svg>')
    write("/vercel.json", json.dumps({"framework":None,"buildCommand":None,"installCommand":None,"outputDirectory":"."}))
    api_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api")
    if os.path.isdir(api_src):
        shutil.copytree(api_src, os.path.join(OUT, "api"))
    try:
        from PIL import Image, ImageDraw
        img = Image.new("RGB",(1200,630),(15,42,67)); d=ImageDraw.Draw(img)
        d.rectangle([0,500,1200,630],fill=(249,115,22)); d.text((70,220),"ProductPilot",fill=(255,255,255))
        d.text((70,300),"Honest buying guides for every category",fill=(191,219,254))
        img.save(os.path.join(OUT,"og.png"))
    except Exception as ex:
        print("og skip",ex)
    prods = all_products()
    by_name = {p[0]:p for p in prods}
    def _guide_freshness(g):
        dates = [g.get("updated") or g.get("added") or ""]
        dates += [p[6] or "" for p in prods if p[5] == g["slug"]]
        return max(dates)
    # Latest buying guides: freshest guide first. A guide is bumped by setting
    # updated="YYYY-MM-DD" on its dict, or automatically when a product with
    # added=<today> is added to it / its category (daily content run).
    latest_guides = sorted(GUIDES, key=_guide_freshness, reverse=True)
    _focus = {"kitchen", "electronics", "camera-drones"}
    _recent = [p for _i, p in sorted(enumerate(prods),
                key=lambda x: (x[1][6] or "", 1 if x[1][4] in _focus else 0, x[0]),
                reverse=True) if p[6]]
    hot, _seen = [], set()
    for _p in _recent + [by_name[n] for n in HOT_NAMES if n in by_name]:
        if _p[0] not in _seen:
            hot.append(_p); _seen.add(_p[0])
    hot = hot[:12]
    deals = [by_name[n] for n in DEAL_NAMES if n in by_name]
    urls = ["/","/categories/","/hot-products/","/top-deals/","/news/"]

    # ---------- Homepage (article-style) ----------
    body = f"""<div class="hero"><div class="wrap"><span class="pill">Research-based · No fake lab claims · {len(prods)} product picks</span>
<h1>Buy the right product, the first time.</h1>
<p>ProductPilot compares specs, prices and real owner feedback across {len(CATEGORIES)} categories — electronics to baby products, wedding to automotive — then tells you plainly who each pick is for, and who should skip it. Buy from Amazon, eBay or AliExpress: your choice, same honest guide.</p>
<a class="btn primary" href="/hot-products/">🔥 See hot products</a> <a class="btn" href="/categories/">Browse all categories</a>
</div></div></div>

<section><div class="wrap"><h2>📰 Tech News</h2><p class="sub">Short, original updates on launches that affect what you should buy — updated as news breaks, never copied.</p>
<div class="grid">{''.join(news_card(n) for n in NEWS[:6])}</div>
<p style="margin-top:16px"><a class="btn primary" href="/news/">All tech news</a></p></div></section>

<section class="section-alt"><div class="wrap"><h2>🔥 Hot Products</h2><p class="sub">Our newest picks first, plus the reader favourites people ask about most — across every category.</p>
<div class="grid">{''.join(product_card(p) for p in hot[:6])}</div>
<p style="margin-top:16px"><a class="btn primary" href="/hot-products/">All hot products</a></p></div></section>

<section><div class="wrap"><h2>Shop by category</h2><p class="sub">Every department in one place — pick yours. Each category has curated picks, buying advice and multi-marketplace links.</p>
<div class="grid">{''.join(cat_card(c) for c in CATEGORIES)}</div></div></section>

<section class="section-alt"><div class="wrap"><h2>Latest buying guides</h2><p class="sub">Article-style guides: quick picks first, honest pros and cons, who it's for — and who should skip it.</p>
<div class="grid">{''.join(guide_card(g) for g in latest_guides)}</div></div></section>

<section><div class="wrap"><h2>💰 Top Deals</h2><p class="sub">Genuinely good value picks — mostly under $50. Prices approximate, checked December 2026, and may change.</p>
<div class="grid">{''.join(product_card(p) for p in deals[:6])}</div>
<p style="margin-top:16px"><a class="btn primary" href="/top-deals/">All top deals</a></p></div></section>

<section><div class="wrap"><div class="newsletter"><h2 style="color:#fff">Deal &amp; guide alerts</h2>
<p>New guides and real deals, by email. Honest note: we don't run a mailing-list server yet, so subscribing opens your email app with a pre-filled message to us — press send there and you're on the list. No fake success messages, no spam.</p>
<form action="mailto:hello@getproductpilot.site" method="get">
<input type="hidden" name="subject" value="Subscribe me to ProductPilot alerts">
<input type="email" name="body" required placeholder="you@example.com" aria-label="Email">
<button class="btn primary" type="submit">Subscribe</button></form></div></div></section>"""
    write("/index.html", page("/", "Honest Buying Guides for Every Category",
        f"Honest buying guides and {len(prods)} product picks across 14 categories \u2014 electronics, kitchen, camera, gaming, baby, home and more \u2014 plus original tech news updates.", body,
        breadcrumbs=[("Home","/")], homepage=True))

    # ---------- Categories index ----------
    b = f"""<section><div class="wrap"><div class="breadcrumb"><a href="/">Home</a> › Categories</div>
<h1>All Categories</h1><p class="sub">Every ProductPilot department. New categories are added properly — with real picks and buying advice, never empty pages. A Digital Products section is planned for later.</p>
<div class="grid">{''.join(cat_card(c) for c in CATEGORIES)}</div></div></section>"""
    write("/categories/index.html", page("/categories/", "All Product Categories",
        "Browse all 14 ProductPilot categories: electronics, kitchen, camera, gaming, sports, baby, wedding, Kindle, health, home, beauty, toys, automotive and pets.", b,
        breadcrumbs=[("Home","/"),("Categories","/categories/")],
        ld_blocks=[item_list("ProductPilot categories", [(c["name"], f'/{c["slug"]}/') for c in CATEGORIES])]))

    # ---------- Hot / Deals ----------
    for slug,title,items,intro in [
      ("hot-products","🔥 Hot Products",hot,"Our newest picks first, plus the most-asked-about reader favourites across ProductPilot. Each card explains who it is for; buy from whichever marketplace suits you — Amazon, eBay or AliExpress."),
      ("top-deals","💰 Top Deals",deals,"Value picks where the price-to-quality ratio is genuinely hard to beat, mostly under $50. Prices are approximate, checked December 2026, and may change — always confirm the live price before buying.")]:
        b = f"""<section><div class="wrap"><div class="breadcrumb"><a href="/">Home</a> › {e(title)}</div>
<h1>{e(title)}</h1><p class="sub">{e(intro)}</p>
<div class="notice" style="margin-bottom:20px"><strong>Affiliate disclosure:</strong> some links (including AliExpress) may earn us a commission, at no extra cost to you.</div>
<div class="grid">{''.join(product_card(p) for p in items)}</div></div></section>"""
        _meta = {"hot-products":"Hot products readers ask about most: our most popular picks across every category, with honest who-it-is-for advice and Amazon, eBay and AliExpress links.",
                 "top-deals":"Top deals with genuinely good value, mostly under $50: budget picks compared on quality and owner reviews. Prices approximate, checked December 2026."}[slug]
        _og = product_image(items[0][0])[0] if items and product_image(items[0][0]) else None
        write(f"/{slug}/index.html", page(f"/{slug}/", title.replace("🔥 ","").replace("💰 ",""), _meta, b,
            og_image=_og, breadcrumbs=[("Home","/"),(title.replace("🔥 ","").replace("💰 ",""), f"/{slug}/")],
            ld_blocks=[item_list(title.replace("🔥 ","").replace("💰 ",""),
                [(p[0], f"/guides/{p[5]}/" if p[5] else f"/{p[4]}/") for p in items])]))

    # ---------- Category pages ----------
    for c in CATEGORIES:
        urls.append(f'/{c["slug"]}/')
        gs = [g for g in GUIDES if g["cat"]==c["slug"]]
        cat_prods = [p for p in prods if p[4]==c["slug"]]
        look = "".join(f"<li>{e(x)}</li>" for x in c.get("look",[]))
        guides_html = (f'<h2 style="margin-top:36px">Buying guides in {e(c["name"])}</h2><div class="grid">{"".join(guide_card(g) for g in gs)}</div>' if gs else "")
        rel = [GUIDE[s] for s in c.get("related",[]) if s in GUIDE and GUIDE[s] not in gs]
        rel_html = (f'<h2 style="margin-top:36px">Related guides</h2><div class="grid">{"".join(guide_card(g) for g in rel)}</div>' if rel else "")
        editorial_html = ""
        if c["slug"] in DAILY.CATEGORY_EDITORIAL:
            editorial_html = '<div style="max-width:820px;margin-top:36px">' + "".join(
                f"<h2>{e(h)}</h2>" + "".join(f"<p>{e(p)}</p>" for p in ps)
                for h, ps in DAILY.CATEGORY_EDITORIAL[c["slug"]]) + "</div>"
        cat_faq = CATEGORY_FAQS.get(c["slug"], [])
        faq_html = ""
        if cat_faq:
            items = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q,a in cat_faq)
            faq_html = f'<div style="max-width:820px;margin-top:36px"><h2>{e(c["name"])} — frequently asked questions</h2>{items}<p>More general questions are answered on our <a href="/faq/">FAQ page</a>.</p></div>'
        cat_news = [n for n in NEWS if n.get("cat")==c["slug"]][:3]
        news_html = (f'<h2 style="margin-top:36px">Latest {e(c["name"])} news</h2><div class="grid">{"".join(news_card(n) for n in cat_news)}</div>' if cat_news else "")
        b = f"""<section><div class="wrap"><div class="breadcrumb"><a href="/">Home</a> › <a href="/categories/">Categories</a> › {e(c["name"])}</div>
<div class="icon">{c["icon"]}</div><h1>{e(c["name"])}</h1><p class="sub">{e(c["tagline"])}</p>
<p style="max-width:820px">{e(c.get("intro",""))}</p>
<p style="max-width:820px">Every pick below was chosen the same way: compare manufacturer specifications, check current prices, and look for the praise and complaints that repeat across real owner reviews. We do not claim laboratory testing we have not done, and we name who each product is for — and who should skip it — so you can decide in minutes instead of researching for hours. Prices are approximate, checked in December 2026, and may change; you choose where to buy, from Amazon, eBay or AliExpress.</p>
<div class="quick" style="max-width:820px"><h3 style="margin-top:0">What to look for</h3><ul>{look}</ul></div>
<h2 style="margin-top:30px">Our {e(c["name"])} picks</h2>
<p class="sub">Curated, research-based picks with approximate December 2026 prices (may change). Buy from Amazon, eBay or AliExpress — your choice.</p>
<div class="notice" style="margin-bottom:20px"><strong>Affiliate disclosure:</strong> some links (including AliExpress) may earn us a commission, at no extra cost to you.</div>
<div class="grid">{''.join(product_card(p) for p in cat_prods)}</div>
{editorial_html}{faq_html}{guides_html}{news_html}{rel_html}
</div></section>"""
        _og = (ARTICLES[gs[0]["slug"]]["hero"][0] if gs and ARTICLES.get(gs[0]["slug"],{}).get("hero")
               else (product_image(cat_prods[0][0])[0] if cat_prods and product_image(cat_prods[0][0]) else None))
        write(f'/{c["slug"]}/index.html', page(f'/{c["slug"]}/', f'{c["name"]} \u2014 Picks & Buying Advice',
            CAT_META.get(c["slug"], c["tagline"]), b, og_image=_og,
            breadcrumbs=[("Home","/"),("Categories","/categories/"),(c["name"], f'/{c["slug"]}/')],
            ld_blocks=[item_list(f'{c["name"]} picks',
                [(p[0], f"/guides/{p[5]}/" if p[5] else f"/{p[4]}/") for p in cat_prods])]))

    # ---------- Guides ----------
    for g in GUIDES:
        c = CAT[g["cat"]]; urls.append(f'/guides/{g["slug"]}/')
        quick = "".join(f'<li><strong>{e(p["name"])}</strong> — {e(p["who"])} <span class="price">{e(p["price"])}</span></li>' for p in g["picks"][:3])
        rows = "".join(f'<tr><td><strong>{e(p["name"])}</strong></td><td>{e(p["price"])}</td><td>{e(p["specs"])}</td><td>{e(p["who"])}</td></tr>' for p in g["picks"])
        art = ARTICLES.get(g["slug"], {})
        def fig(key):
            if not art.get(key): return ""
            fn, alt, cap = art[key]
            return f'<figure><img src="/images/{fn}" alt="{e(alt)}"{dims_attr(fn)} loading="lazy"><figcaption>{e(cap)} Photo: Pexels.</figcaption></figure>'
        picks_html = ""
        for i,p in enumerate(g["picks"],1):
            detail = art.get("details",{}).get(p["name"],"")
            picks_html += f"""<div class="pick"><div class="meta">Pick #{i} · {e(c["name"])}</div><h3>{e(p["name"])}</h3>
<p class="price">{e(p["price"])} <span class="meta">(approx. price checked Dec 2026, may change)</span></p><p class="meta">{e(p["specs"])}</p>
<p>{e(detail or p["verdict"])}</p><div class="cols"><div><h4>Pros</h4><ul>{''.join(f'<li>{e(x)}</li>' for x in p["pros"])}</ul></div>
<div><h4>Cons</h4><ul>{''.join(f'<li>{e(x)}</li>' for x in p["cons"])}</ul></div></div>
<p><strong>Who it's for:</strong> {e(p["who"])}<br><strong>Who it's not for:</strong> {e(p["notwho"])}</p>{retailer_links(p["name"])}</div>"""
        faq = "".join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in g["faq"])
        _hero = art.get("hero",[None])[0]
        ld = {"@context":"https://schema.org","@type":"Article","headline":g["title"],
              "description":g["desc"],"datePublished":"2026-12-17","dateModified":"2026-12-17",
              "author":{"@type":"Person","name":"MD Munjurul Islam","url":"https://munjurulislam.com"},
              "publisher":{"@type":"Organization","name":"ProductPilot","url":SITE+"/"},
              "mainEntityOfPage":SITE+f'/guides/{g["slug"]}/'}
        if _hero: ld["image"] = SITE + "/images/" + _hero
        others = [x for x in GUIDES if x["slug"]!=g["slug"]][:3]
        intro_html = "".join(f"<p>{e(p)}</p>" for p in art.get("intro",[g["intro"]]))
        who_html = f'<h2>Who this guide is for</h2><p>{e(art["who"])}</p>' if art.get("who") else ""
        choose_html = ""
        if art.get("choose"):
            choose_html = "<h2>How to choose: the factors that actually matter</h2>" + "".join(f"<h3>{e(h)}</h3><p>{e(p)}</p>" for h,p in art["choose"])
        tips_html = ""
        if art.get("tips"):
            tips_html = "<h2>Buying tips before you order</h2><ul>" + "".join(f"<li>{e(t)}</li>" for t in art["tips"]) + "</ul>"
        verdict_html = f'<h2>Our verdict</h2><p>{e(art["verdict"])}</p>' if art.get("verdict") else ""
        b = f"""<article><div class="breadcrumb"><a href="/">Home</a> › <a href="/{c["slug"]}/">{e(c["name"])}</a> › Guide</div>
<div class="meta">Updated {UPDATED} · Research-based guide · By MD Munjurul Islam</div>
<h1>{e(g["title"])}</h1>{fig("hero")}<div class="notice"><strong>Affiliate disclosure:</strong> ProductPilot is reader-supported. Some links on this page (including AliExpress) may earn us a commission, at no extra cost to you. Prices are approximate, checked in December 2026, and may change.</div>
{intro_html}{who_html}<div class="quick"><h2>Quick picks</h2><ol>{quick}</ol></div>
<h2 style="margin-top:34px">Compare all picks</h2><div class="tablewrap"><table><tr><th>Product</th><th>Approx. price</th><th>Key specs</th><th>Best for</th></tr>{rows}</table></div>
{choose_html}{fig("mid")}
<h2 style="margin-top:34px">Our picks in detail</h2>{picks_html}
<h2>What we don't recommend</h2><p>{e(g["avoid"])}</p>
{tips_html}
<h2>How we chose</h2><p>We compared manufacturer specifications, December 2026 prices, and recurring praise and complaints across owner reviews. We do not claim hands-on lab testing; where evidence is thin, we say so. Picks are editorial judgments meant to save you research time, not guarantees.</p>
<h2>Frequently asked questions</h2>{faq}
{verdict_html}
<h2>Keep reading</h2><div class="grid">{''.join(guide_card(x) for x in others)}</div>
<p style="margin-top:18px"><a class="btn" href="/{c["slug"]}/">More {e(c["name"])}</a> <a class="btn" href="/hot-products/">Hot Products</a> <a class="btn" href="/news/">Tech News</a></p></article>"""
        write(f'/guides/{g["slug"]}/index.html', page(f'/guides/{g["slug"]}/', g["title"], g["desc"], b,
            og_image=_hero, og_type="article", published="2026-12-17", modified="2026-12-17",
            breadcrumbs=[("Home","/"),(c["name"], f'/{c["slug"]}/'),(g["title"], f'/guides/{g["slug"]}/')],
            ld_blocks=[ld, item_list(g["title"], [(p["name"], None) for p in g["picks"]])]))

    # ---------- News ----------
    b = f'<section><div class="wrap"><div class="breadcrumb"><a href="/">Home</a> › Tech News</div><h1>📰 Tech News</h1><p class="sub">Short, original updates — never copied — each linked to a guide or category that helps you decide. New posts added as launches happen.</p><div class="grid">{"".join(news_card(n) for n in NEWS)}</div></div></section>'
    write("/news/index.html", page("/news/", "Tech News & Product Updates",
        "Original tech news and product updates on cameras, tablets, earbuds, gaming and kitchen tech \u2014 short, honest summaries linked to guides that help you buy.", b,
        og_image=(NEWS_ARTICLES[NEWS[0]["slug"]][0] if NEWS and NEWS[0]["slug"] in NEWS_ARTICLES else None),
        breadcrumbs=[("Home","/"),("Tech News","/news/")],
        ld_blocks=[item_list("Tech News", [(n["title"], f'/news/{n["slug"]}/') for n in NEWS])]))
    for n in NEWS:
        urls.append(f'/news/{n["slug"]}/')
        g = GUIDE[n["guide"]]
        art = NEWS_ARTICLES.get(n["slug"])
        if art:
            hero = f'<figure><img src="/images/{art[0]}" alt="{e(art[1])}"{dims_attr(art[0])} loading="lazy"><figcaption>{e(art[2])} Photo: Pexels.</figcaption></figure>'
            paras = hero + f"<p>{e(n['body'][0])}</p>" + "".join(
                f"<h2>{e(h)}</h2>" + "".join(f"<p>{e(p)}</p>" for p in ps) for h, ps in art[3])
        else:
            paras = "".join(f"<p>{e(p)}</p>" for p in n["body"])
        cat = CAT.get(n.get("cat","electronics"))
        b = f"""<article><div class="breadcrumb"><a href="/">Home</a> › <a href="/news/">Tech News</a></div>
<div class="meta">Tech News · {n["date"]}</div><h1>{e(n["title"])}</h1>{paras}
<p class="meta">Source: <a href="{n["source"][1]}" rel="noopener" target="_blank">{e(n["source"][0])}</a>. Summary written in our own words.</p>
<div class="quick"><h3>Buying soon?</h3><p>Read our related guide: <a href="/guides/{g["slug"]}/"><strong>{e(g["title"])}</strong></a>{f' · or browse <a href="/{cat["slug"]}/"><strong>{e(cat["name"])}</strong></a>' if cat else ''}</p></div>
<p><a class="btn" href="/news/">More tech news</a> <a class="btn" href="/hot-products/">Hot Products</a></p></article>"""
        _iso = datetime.strptime(n["date"], "%B %d, %Y").date().isoformat()
        _desc = meta_truncate(n["body"][0])
        _nld = {"@context":"https://schema.org","@type":"NewsArticle","headline":n["title"],
                "description":_desc,"datePublished":_iso,"dateModified":_iso,
                "author":{"@type":"Person","name":"MD Munjurul Islam","url":"https://munjurulislam.com"},
                "publisher":{"@type":"Organization","name":"ProductPilot","url":SITE+"/"},
                "mainEntityOfPage":SITE+f'/news/{n["slug"]}/'}
        if art: _nld["image"] = SITE + "/images/" + art[0]
        write(f'/news/{n["slug"]}/index.html', page(f'/news/{n["slug"]}/', n["title"], _desc, b,
            og_image=(art[0] if art else None), og_type="article", published=_iso, modified=_iso,
            breadcrumbs=[("Home","/"),("Tech News","/news/"),(n["title"], f'/news/{n["slug"]}/')],
            ld_blocks=[_nld]))

    # ---------- FAQ page ----------
    urls.append("/faq/")
    faq_sections = "".join(
        f"<h2>{e(h)}</h2>" + "".join(f"<h3>{e(q)}</h3><p>{a}</p>" for q, a in qs)
        for h, qs in FAQ_SECTIONS)
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":__import__("re").sub(r"<[^>]+>","",a)}}
        for _, qs in FAQ_SECTIONS for q, a in qs]}
    b = f"""<article><div class="breadcrumb"><a href="/">Home</a> \u203a FAQ</div>
<h1>Frequently Asked Questions</h1>
<p>Everything readers most often ask about ProductPilot: how we choose products, why prices may change, how affiliate links work, who handles shipping and returns, and how to reach us. If your question is not answered here, email <a href="mailto:hello@getproductpilot.site">hello@getproductpilot.site</a> and we will reply.</p>
{faq_sections}
<p style="margin-top:22px"><a class="btn" href="/categories/">Browse categories</a> <a class="btn" href="/hot-products/">Hot Products</a> <a class="btn" href="/contact/">Contact us</a></p></article>"""
    write("/faq/index.html", page("/faq/", "Frequently Asked Questions",
        "How ProductPilot chooses products, why prices may change, how affiliate links work, who handles shipping and returns, and how to contact us for help.", b,
        breadcrumbs=[("Home","/"),("FAQ","/faq/")], ld_blocks=[faq_ld]))

    # ---------- Static / legal pages ----------
    pages = {
     "about": ("About ProductPilot", f"""<article><h1>About ProductPilot</h1>
<p>ProductPilot helps everyday buyers choose products across {len(CATEGORIES)} categories — electronics, kitchen, camera &amp; drones, gaming, sports, baby products, wedding, Kindle &amp; books, health, home, beauty, toys, automotive and pets — without drowning in spec sheets. Every guide starts with quick picks, then explains pros, cons, and exactly who each product is — and is not — for.</p>
<p>We are research-based: we compare manufacturer specifications, current prices and patterns in owner reviews. We do not claim laboratory testing we have not done, and we say plainly when a product is not worth buying. You choose where to buy — Amazon, eBay or AliExpress.</p>
<p>ProductPilot is built and edited by <a href="https://munjurulislam.com">MD Munjurul Islam</a>, a software engineering graduate and developer from Bangladesh with a long-standing interest in cameras and consumer tech.</p>
<p>A Digital Products section is planned for later. Until then, every category here carries real picks and buying advice — no empty pages.</p></article>"""),
     "contact": ("Contact Us", """<article><h1>Contact Us</h1>
<p>Questions, corrections, or a product you want us to cover? Email us at <a href="mailto:hello@getproductpilot.site">hello@getproductpilot.site</a>.</p>
<p>We read every message. For price or stock questions, please check the retailer link in the guide first — prices change faster than we can update pages.</p>
<p>Business and partnership enquiries are welcome at the same address. We do not accept payment for positive coverage.</p></article>"""),
     "privacy-policy": ("Privacy Policy", """<article><h1>Privacy Policy</h1><p class="meta">Last updated: December 17, 2026</p>
<h2>What we collect</h2><p>ProductPilot is a static website. We do not run user accounts. Our subscribe popup and newsletter box do not send data to a server: they open your own email app with a pre-filled message to us, and we only receive your address if you press send. A dismissal preference for the popup is stored locally in your browser (localStorage) and never leaves your device. If you email us, we receive your email address and message so we can reply.</p>
<h2>Cookies and analytics</h2><p>We may add privacy-respecting analytics and, in future, advertising (such as Google AdSense) to understand traffic and fund the site. If that happens, this policy will be updated and, where required, consent tools will be shown. Retailer sites you visit through our links have their own cookies and policies.</p>
<h2>Affiliate links</h2><p>Links to retailers may contain affiliate tracking once our affiliate accounts are active, so a retailer can tell that a purchase came from ProductPilot. This does not change your price.</p>
<h2>Your rights</h2><p>You may ask us to delete any email correspondence you have sent us by contacting <a href="mailto:hello@getproductpilot.site">hello@getproductpilot.site</a>.</p>
<h2>Changes</h2><p>We will update this page when our practices change and revise the date above.</p></article>"""),
     "affiliate-disclosure": ("Affiliate Disclosure", """<article><h1>Affiliate Disclosure</h1><p class="meta">Last updated: December 18, 2026</p>
<p>ProductPilot is reader-supported. When you buy through links on our site, we may earn an affiliate commission. Our AliExpress affiliate account is active; other retailer programs are still being set up. This comes at no extra cost to you — the price you pay is the same.</p>
<p>Some product cards also carry a "Buy direct from [Brand]" button linking to the brand's own official store, so you can compare buying direct with buying from a marketplace. We are applying for direct-brand affiliate partnerships (through Impact.com); until a brand approves us, those buttons are plain links to the brand's store and earn us nothing. Once a partnership is approved, that brand's direct link may earn us a commission at no extra cost to you, and this page will say so.</p>
<p>Commissions help pay for hosting, research time and keeping guides updated. They do not buy positive coverage: we include cons, name who should skip a product, and list things we do not recommend.</p>
<p>Prices shown are approximate, were checked in December 2026, and may change. Always confirm the live price, seller and delivery terms on the retailer's site before buying.</p>
<p>As an Amazon Associate (once approved), ProductPilot will earn from qualifying purchases. Retailer names and trademarks belong to their respective owners.</p></article>"""),
     "terms": ("Terms & Conditions", """<article><h1>Terms &amp; Conditions</h1><p class="meta">Last updated: December 17, 2026</p>
<h2>Use of this site</h2><p>By using getproductpilot.site you agree to these terms. Content is provided for general information to help you research purchases. It is not professional, financial, medical or safety advice.</p>
<h2>Accuracy</h2><p>We work to keep specifications and prices accurate, but manufacturers and retailers change them without notice. Always verify details on the retailer's product page before buying. We are not responsible for retailer pricing, stock, shipping or warranty decisions.</p>
<h2>Affiliate links</h2><p>Some links (including AliExpress) may earn us a commission, at no extra cost to you. See our <a href="/affiliate-disclosure/">Affiliate Disclosure</a>.</p>
<h2>Intellectual property</h2><p>Original text and design on ProductPilot belong to MD Munjurul Islam unless otherwise stated. Product names and trademarks belong to their owners; their use here is for identification and review.</p>
<h2>Liability</h2><p>To the fullest extent permitted by law, ProductPilot is not liable for losses arising from reliance on site content or from purchases made with third-party retailers.</p>
<h2>Changes</h2><p>We may update these terms; continued use of the site means you accept the updated version.</p></article>"""),
     "disclaimer": ("Disclaimer", """<article><h1>Disclaimer</h1><p class="meta">Last updated: December 17, 2026</p>
<p>ProductPilot publishes research-based buying guides for general information. We compare manufacturer specifications, prices and owner-review patterns; we do not claim hands-on laboratory testing unless a guide says so. Prices are approximate and may change — always confirm price, stock and terms on the retailer's site before buying. External links lead to sites we do not control. Health content is general information, not medical advice.</p></article>"""),
    }
    for slug,(title,body_) in pages.items():
        urls.append(f"/{slug}/")
        write(f"/{slug}/index.html", page(f"/{slug}/", title, STATIC_META.get(slug, title+" \u2014 ProductPilot"), body_,
            breadcrumbs=[("Home","/"),(title, f"/{slug}/")]))
    write("/404.html", page("/404.html","Page Not Found","This page does not exist on ProductPilot. Try the homepage, all categories or our tech news to find the buying guide you were looking for today.",'<article><h1>Page not found</h1><p>Try the <a href="/">homepage</a>, <a href="/categories/">all categories</a> or our <a href="/news/">tech news</a>.</p></article>', robots="noindex, follow, max-image-preview:large",
        breadcrumbs=[("Home","/"),("Page Not Found","/404.html")]))
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    sm = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>2026-12-18</lastmod></url>" for u in urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    print(f"built {len(urls)} urls, {len(CATEGORIES)} categories, {len(prods)} products, {len(GUIDES)} guides, {len(NEWS)} news -> {OUT}")

if __name__ == "__main__":
    build()
