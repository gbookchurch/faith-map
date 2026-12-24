"""產生 SEO 用的靜態頁面：read/<小專題>/、topic/<主題>/、term/<名詞>/、comic/<漫畫>/。
需要 playwright。用法：python3 tools/build_static.py （在 spectrum 資料夾執行）"""
import asyncio, json, os, html, re, datetime
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE='https://gbookchurch.github.io/faith-map/'
B='file://'+ROOT+'/index.html'
TODAY=datetime.date.today().isoformat()
COMICDESC={'tower':'白塔倒了又重新亮起。四個人對那一夜，說出四種完全不同的版本。用寓言漫畫看懂十字架的不同理解。','mine':'六個被同一個人救出礦坑的老人，吵了一輩子「我是怎麼出來的」。用寓言漫畫看懂恩典與揀選。','snow':'暴風雪夜的山屋廚房，四個人為了「要擺幾個碗」吵了一整晚。用寓言漫畫看懂誰能得救。'}
KIND={'read':'小專題','topic':'主題','term':'神學名詞','comic':'漫畫'}

TRANSFORM=r"""
(kind)=>{
 const root=document.querySelector('#ed-content');if(!root)return null;
 const c=root.cloneNode(true);
 c.querySelectorAll('.v236-topic .v235-flist').forEach(l=>{const t=(location.hash.match(/beyond\/([a-z-]+)$/)||[])[1];if(t&&typeof v236List==='function'){const L=v236List(t).slice(6);l.insertAdjacentHTML('beforeend',L.map(v236Card).join(''))}});
 c.querySelectorAll('script,style,noscript,.v133-chips,.v131-crumb,nav,dialog,[hidden],.sr-only,.v196-share,.v245-top,.v245-fab,.v249-tabs,.v249-ap,.v254-all,.v260-more,.v256-toc,.v256-tools,.v256-railh,.v256 .ed-rail,.ed-mobile-actions').forEach(e=>e.remove());
 const map=(el,href)=>{const a=document.createElement('a');a.href=href;a.className='sl';a.innerHTML=el.innerHTML;el.replaceWith(a)};
 c.querySelectorAll('[data-v131-feat]').forEach(e=>{const v=e.dataset.v131Feat;map(e,v?'../../read/'+v+'/':'../../read/')});
 c.querySelectorAll('[data-v235-term]').forEach(e=>{const a=document.createElement('a');a.href='../../term/'+e.dataset.v235Term+'/';a.className='tl';a.textContent=e.textContent;e.replaceWith(a)});
 c.querySelectorAll('.v235-fmore').forEach(e=>e.remove());
 c.querySelectorAll('[data-ed-term]').forEach(e=>map(e,'../../term/'+e.dataset.edTerm+'/'));
 c.querySelectorAll('[data-ed-topic]').forEach(e=>map(e,'../../topic/'+e.dataset.edTopic+'/'));
 c.querySelectorAll('[data-v72-comic]').forEach(e=>map(e,'../../comic/'+e.dataset.v72Comic+'/'));
 c.querySelectorAll('button').forEach(b=>{const s=document.createElement('span');s.innerHTML=b.innerHTML;b.replaceWith(s)});
 c.querySelectorAll('details').forEach(d=>d.setAttribute('open',''));
 c.querySelectorAll('img').forEach(i=>{const s=i.getAttribute('src')||'';if(s&&!/^(https?:|data:)/.test(s))i.setAttribute('src','../../'+s);i.removeAttribute('onerror');i.setAttribute('loading','lazy')});
 c.querySelectorAll('*').forEach(e=>{[...e.attributes].forEach(a=>{if(/^on/.test(a.name)||/^data-/.test(a.name)||a.name==='style'&&!/--c|background/.test(a.value))e.removeAttribute(a.name)})});
 const h1=root.querySelector('h1');
 const title=h1?h1.textContent.replace(/\s+/g,' ').trim():document.title;
 const dekEl=root.querySelector('.v131-dek, .ed-topic-head p, .ed-lede, header p, p');
 const desc=dekEl?dekEl.textContent.replace(/\s+/g,' ').trim():'';
 const heroImg=root.querySelector('.v173-hero img, .ed-topic-head img, .v19-art img, img');
 return {title,desc,html:c.innerHTML,img:heroImg?heroImg.getAttribute('src'):''};
}
"""

def page(kind,id,hash,d):
    url=f'{SITE}{kind}/{id}/'
    t=d['title'];desc=(COMICDESC.get(id) if kind=='comic' else d['desc']) or t;desc=desc[:150]
    img=d['img'] or 'og-image.jpg'
    _og=f'og/{kind}-{id}.jpg'
    if os.path.exists(os.path.join(ROOT,_og)): img=_og
    img=img if img.startswith('http') else SITE+img.lstrip('./')
    if img.endswith('.webp'):
        base=img[len(SITE):-5]
        for ext in ('.jpg','.png'):
            if os.path.exists(os.path.join(ROOT,base+ext)): img=SITE+base+ext;break
    ld={"@context":"https://schema.org","@type":"Article" if kind in('read','comic') else "WebPage","headline":t,"description":desc,"image":img,"inLanguage":"zh-Hant-TW","url":url,"dateModified":TODAY,
        "publisher":{"@type":"Organization","name":"教會小本本","url":"https://portaly.cc/gbookchurch"},"isPartOf":{"@type":"WebSite","name":"基督徒光譜觀測站","url":SITE}}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"基督徒光譜觀測站","item":SITE},{"@type":"ListItem","position":2,"name":KIND[kind]},{"@type":"ListItem","position":3,"name":t,"item":url}]}
    E=html.escape
    return f"""<!doctype html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script>(function(){{if(/bot|crawl|spider|slurp|facebookexternalhit|facebot|line-poker|linespider|twitterbot|discordbot|telegrambot|whatsapp|preview|lighthouse/i.test(navigator.userAgent))return;location.replace("../../{hash}")}})()</script>
<title>{E(t)}｜基督徒光譜觀測站｜教會小本本</title>
<meta name="description" content="{E(desc)}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#DC684C">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:locale" content="zh_TW"><meta property="og:site_name" content="教會小本本">
<meta property="og:title" content="{E(t)}｜基督徒光譜觀測站"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:image:secure_url" content="{img}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(t)}"><meta property="og:site_name" content="基督徒光譜觀測站｜教會小本本"><meta property="og:locale" content="zh_TW">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(t)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{img}">
<link rel="icon" href="../../favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="../../favicon-32-v2.png"><link rel="apple-touch-icon" sizes="180x180" href="../../apple-touch-icon-180-v2.png"><link rel="manifest" href="../../manifest.json?v=2"><link rel="stylesheet" href="../../static.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc,ensure_ascii=False)}</script>
</head><body>
<header class="sh"><a class="brand" href="../../"><i></i><i></i><i></i><i></i>教會小本本<span>基督徒光譜觀測站</span></a><a class="go" href="../../{hash}">開啟互動版 →</a></header>
<nav class="crumb"><a href="../../">首頁</a> › <a href="../../#beyond">光譜之外</a> › {E(KIND[kind])}</nav>
<main class="sm">{d['html']}</main>
<div class="cta"><a href="../../{hash}">在互動版閱讀這一頁，還有圖鑑、測驗和更多小專題 →</a></div>
<footer class="sf">© 2026 教會小本本｜基督徒光譜觀測站　<a href="https://portaly.cc/gbookchurch">收聽 Podcast</a></footer>
</body></html>"""

async def main():
    R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'routes.json')))
    jobs=[('read',f,'#beyond/features/'+f) for f in R['feats']]+[('topic',t,'#beyond/'+t) for t in R['topics']]+[('term',t,'#beyond/'+t) for t in R['terms']]+[('comic',c,'#beyond/comics/'+c) for c in R.get('comics',[])]
    urls=[SITE];done=[]
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1100,'height':900})
        await pg.route(re.compile(r'.*youtube.*'),lambda r:r.abort())
        for kind,id,h in jobs:
            await pg.goto(B+h);await pg.wait_for_timeout(450)
            d=await pg.evaluate(TRANSFORM,kind)
            if not d or not d['title'] or len(d['html'])<300: print('skip',kind,id);continue
            os.makedirs(os.path.join(ROOT,kind,id),exist_ok=True)
            open(os.path.join(ROOT,kind,id,'index.html'),'w',encoding='utf-8').write(page(kind,id,h,d))
            urls.append(f'{SITE}{kind}/{id}/');done.append((kind,id,d['title']))
        await b.close()
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if u==SITE else "0.7"}</priority></url>\n' for u in urls)+'</urlset>\n'
    open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf-8').write(sm)
    json.dump(done,open(os.path.join(ROOT,'tools','static_pages.json'),'w',encoding='utf-8'),ensure_ascii=False)
    print('pages',len(done))
asyncio.run(main())
