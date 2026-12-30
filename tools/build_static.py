"""產生 SEO 用的靜態頁面：read/<小專題>/、topic/<主題>/、term/<名詞>/、comic/<漫畫>/。
需要 playwright。用法：python3 tools/build_static.py （在 spectrum 資料夾執行）"""
import asyncio, json, os, sys, html, re, datetime
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE='https://gbookchurch.github.io/faith-map/'
B='file://'+ROOT+'/index.html'
TODAY=datetime.date.today().isoformat()
COMICDESC={'tower':'白塔倒了又重新亮起。四個人對那一夜，有四種完全不同版本的說法。用寓言漫畫看懂十字架的不同理解。','mine':'六個被同一個人救出礦坑的老人，吵了一輩子「我是怎麼出來的」。用寓言漫畫看懂恩典與揀選。','snow':'暴風雪夜的山屋廚房，四個人為了「要擺幾個碗」吵了一整晚。用寓言漫畫看懂誰能得救。'}
KIND={'read':'小專題','topic':'主題','term':'神學名詞','comic':'漫畫','person':'思想背後的人'}

# 有自己標題寫法的名詞；其他用「X是什麼？English 白話解說」
TTL={'judgment-card-3':'末後審判會怎樣？「還不確定」也是一種立場','salvation-card-3':'沒聽過福音的人會得救嗎？「還不確定」的想法','doubt-card-2':'不可知論是什麼？跟「保留判斷」有什麼不同',
'church-extra-card-2':'聖餐的意義是什麼？各教會怎麼看聖餐','church-extra-card-3':'洗禮的意義是什麼？各教會怎麼看洗禮','church-extra-card-5':'教會治理是什麼？主教制、長老制、會眾制',
'sexual-ethics-card-0':'基督教的傳統性倫理是什麼？','sexual-ethics-card-2':'基督教的婚姻觀是什麼？聖約、聖事與家庭','gender-ministry-card-2':'女性可以當牧師嗎？女性牧職白話解說',
'grace-card-9':'「新造的人」是什麼意思？哥林多後書 5:17','grace-card-2':'莫林主義是什麼？中間知識（Molinism）白話解說','grace-card-0':'加爾文主義是什麼？Calvinism 揀選與恩典',
'judgment-card-0':'永刑是什麼？基督教怎麼看地獄','scope-extra-card-1':'人死後還能回應福音嗎？','endtimes-card-4':'時代論與災前被提是什麼？','scripture-card-5':'怎麼用人文與歷史的角度讀聖經？',
'scripture-card-4':'文學與神學詮釋是什麼？聖經怎麼讀'}
def zh(x): return re.sub(r'(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])','',x).strip()
def seo_title(kind,id,d):
    t=zh(d['title'])
    if kind=='term':
        if id in TTL: return TTL[id]+'｜教會小本本'
        en=(d.get('en') or '').split(' / ')[0].strip()
        return f"{t}是什麼？{en} 白話解說｜教會小本本" if len(en)<=34 else f"{t}是什麼？白話解說｜教會小本本"
    if kind=='person': return f"{t}是誰？{(d.get('en') or '').strip()} 生平與思想｜教會小本本"
    if kind=='topic': return f"{t}｜神學名詞整理｜教會小本本"
    return t+'｜教會小本本'
def seo_desc(kind,id,d,short):
    out=short.strip()
    if kind not in('term','person','topic'): return out[:150]
    if out and out[-1] not in '。？！': out+='。'
    for x in re.findall(r'[^。？！]+[。？！]+[」』）]*',d.get('core') or ''):
        if len(out)+len(x)>(150 if len(out)<60 else 120): break
        out+=x
    return out

TRANSFORM=r"""
(kind)=>{
 const root=document.querySelector('#ed-content');if(!root)return null;
 root.querySelectorAll('.v129-reveal,.v60-allreveal,[data-v60-all]').forEach(b=>{try{b.click()}catch(e){}});
 const PS=__PEOPLE__,c=root.cloneNode(true);
 c.querySelectorAll('.v236-topic .v235-flist').forEach(l=>{const t=(location.hash.match(/beyond\/([a-z-]+)$/)||[])[1];if(t&&typeof v236List==='function'){const L=v236List(t).slice(6);l.insertAdjacentHTML('beforeend',L.map(v236Card).join(''))}});
 c.querySelectorAll('.v123-wrap[data-v138]').forEach(e=>e.removeAttribute('data-v138'));
 c.querySelectorAll('.v260-hide').forEach(e=>e.classList.remove('v260-hide'));c.querySelectorAll('.v131-more').forEach(e=>e.classList.add('v254-open'));
 c.querySelectorAll('.v129-reveal,.v60-reveal,.v60-allreveal,.v60-bar,.v138-m,.v138-tabs,.v138-reveal,.lib-back,.v78-controls,.v78-pagepick,.v78-finish,.v78-return').forEach(e=>e.remove());
 c.querySelectorAll('script,style,noscript,.v133-chips,.v131-crumb,dialog,[hidden],.v196-share,.v245-top,.v245-fab,.v249-tabs,.v249-ap,.v254-all,.v260-more,.v256-toc,.v256-tools,.v235-fmore,.ed-mobile-actions').forEach(e=>e.remove());
 const map=(el,href)=>{const a=document.createElement('a');a.href=href;a.className=(el.className+' bt').trim();if(el.getAttribute('style'))a.setAttribute('style',el.getAttribute('style'));a.innerHTML=el.innerHTML;el.replaceWith(a)};
 c.querySelectorAll('button').forEach(b=>{const d=b.dataset,U='../../';
  if('v131Feat' in d)return map(b,d.v131Feat?U+'read/'+d.v131Feat+'/':U+'read/');
  if(d.v235Term)return map(b,U+'term/'+d.v235Term+'/');
  if(d.edTerm)return map(b,U+'term/'+d.edTerm+'/');
  if(d.edTopic)return map(b,U+'topic/'+d.edTopic+'/');
  if(b.closest('.v78-readerhead'))return b.remove();
  if('v72Comic' in d)return map(b,d.v72Comic?U+'comic/'+d.v72Comic+'/':U+'#beyond/comics');
  if(d.v20View==='people')return map(b,PS[d.v20Id]?U+'person/'+PS[d.v20Id]+'/':U+'#beyond/people');
  if(d.v20View==='person'||PS[d.v20Id])return map(b,PS[d.v20Id]?U+'person/'+PS[d.v20Id]+'/':U+'#beyond/people');
  const an=d.edAnchor||d.v53Anchor;if(an&&c.querySelector('#'+CSS.escape(an)))return map(b,'#'+an);
  if(d.edTool)return map(b,U+'#beyond/tools/'+d.edTool);
  if(b.closest('nav,.v78-readerhead'))return b.remove();
  if(d.beyondJump||d.tab||d.v20View||d.v21Era||d.v22View)return map(b,U+location.hash);
  const s=document.createElement('span');s.innerHTML=b.innerHTML;s.className=b.className;b.replaceWith(s)});
 c.querySelectorAll('a[href^="#beyond"],a[href="#method"]').forEach(a=>{const h=a.getAttribute('href');let m;a.setAttribute('href',(m=h.match(/^#beyond\/features\/([\w-]+)$/))?'../../read/'+m[1]+'/':(m=h.match(/^#beyond\/([\w-]+-card-\d+)$/))?'../../term/'+m[1]+'/':(m=h.match(/^#beyond\/people\/(p\d+)$/))&&PS[m[1]]?'../../person/'+PS[m[1]]+'/':'../../'+h)});
 c.querySelectorAll('details').forEach(d=>d.setAttribute('open',''));c.querySelectorAll('.v327-refs').forEach(d=>d.removeAttribute('open'));
 c.querySelectorAll('img').forEach(i=>{const s=i.getAttribute('src')||'';if(s&&!/^(https?:|data:)/.test(s))i.setAttribute('src','../../'+s);i.removeAttribute('onerror');i.setAttribute('loading','lazy')});
 c.querySelectorAll('svg image').forEach(i=>{const s=i.getAttribute('href')||'';if(s&&!/^(https?:|data:|\.\.)/.test(s))i.setAttribute('href','../../'+s)});
 c.querySelectorAll('source[srcset]').forEach(i=>{const s=i.getAttribute('srcset');if(!/^(https?:|data:)/.test(s))i.setAttribute('srcset','../../'+s)});
 c.querySelectorAll('*').forEach(e=>{[...e.attributes].forEach(a=>{if(/^on/.test(a.name))e.removeAttribute(a.name)})});
 const h1=root.querySelector('h1');
 const title=h1?h1.textContent.replace(/\s+/g,' ').trim():document.title;
 const dekEl=(kind==='person'&&root.querySelector('.v94-one'))||root.querySelector('.v131-dek, .ed-topic-head p, .ed-lede, header p, p');
 const desc=dekEl?dekEl.textContent.replace(/\s+/g,' ').trim():'';
 const heroImg=root.querySelector('.v173-hero img, .ed-topic-head img, .v19-art img, img');
 const sh=document.querySelector('.ed-shell'),en=root.querySelector('.v51-en,[lang=en]');
 let core='';if(kind==='term'){const h=[...root.querySelectorAll('h3')].find(x=>x.textContent.trim()==='核心概念');const p=h&&(h.nextElementSibling?.matches('p')?h.nextElementSibling:h.parentElement.querySelector('p'));core=p?p.textContent.replace(/\s+/g,' ').trim():''}
 return {title,desc,core,en:en?en.textContent.trim():'',view:sh.dataset.v54View||'',detail:sh.dataset.v54Detail||'',html:c.innerHTML,img:heroImg?heroImg.getAttribute('src'):''};
}
"""

# 分享按鈕的連結會加 ?go，直接進互動版；FB 會自己加 fbclid，也一樣。搜尋引擎和一般網址看到的都是這一頁，不分真人或機器人。
def go(hash): return f"""<script>if(/[?&](go|fbclid)\\b/.test(location.search))location.replace("../../{hash}")</script>"""
ICONS='<link rel="icon" href="{r}favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{r}favicon-32-v2.png"><link rel="apple-touch-icon" sizes="180x180" href="{r}apple-touch-icon-180-v2.png"><link rel="manifest" href="{r}manifest.json?v=2"><link rel="stylesheet" href="{r}site.css?v=297">'
# 上方選單跟主站、潛台詞同一份（tools/subtext_menu.py 的 TOP／BOT）
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from subtext_menu import TOP,BOT,CHROME
LOCAL={'read':'beyond/features','comic':'beyond/features','person':'beyond/people'}
def head(r,hash,kind=''):
    t=TOP.replace(' class="on" aria-current="true">互動圖鑑','>互動圖鑑')
    if hash=='#beyond/scope': t=t.replace('#beyond/scope">','#beyond/scope" class="on" aria-current="true">')
    if kind in LOCAL: t=re.sub(r'(<nav class="gb gb-local".*?#'+LOCAL[kind]+'")',r'\1 class="on" aria-current="true"',t,flags=re.S)
    t=t.replace('find=1#beyond/tools/tree','find=1#beyond').replace('</header>',f'</header><script defer src="../nav.js?v=297"></script>',1)
    return t.replace('../',r)
def foot(r): return BOT.replace('../',r)+f"""<footer class="sf"><p><a href="{r}">網站首頁</a><a href="{r}term/">神學名詞總表</a><a href="{r}read/">小專題總表</a><a href="https://portaly.cc/gbookchurch">收聽 Podcast</a></p><p>© 2026 教會小本本｜基督徒光譜觀測站</p></footer>"""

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
    ti=seo_title(kind,id,d) if kind!='page' else t+'｜教會小本本';md=seo_desc(kind,id,d,desc)
    ld={"@context":"https://schema.org","@type":"Article" if kind in('read','comic') else "WebPage","headline":t,"description":md,"image":img,"inLanguage":"zh-Hant-TW","url":url,"dateModified":TODAY,
        "publisher":{"@type":"Organization","name":"教會小本本","url":"https://portaly.cc/gbookchurch"},"isPartOf":{"@type":"WebSite","name":"基督徒光譜觀測站","url":SITE}}
    if kind=='term': ld["about"]={"@type":"DefinedTerm","name":t,"alternateName":d.get('en') or t,"description":desc,"inDefinedTermSet":SITE+'term/'}
    li=[("基督徒光譜觀測站",SITE)]+({'term':[('神學名詞',SITE+'term/')],'read':[('小專題',SITE+'read/')]}.get(kind,[]))+[(zh(t),url)]
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(li)]}
    E=html.escape
    crumb=f'<a href="../../">首頁</a> › '+({'term':'<a href="../../term/">神學名詞</a>','read':'<a href="../../read/">小專題</a>'}.get(kind) or E(KIND[kind]))
    return f"""<!doctype html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{go(hash)}
<title>{E(ti)}</title>
<meta name="description" content="{E(md)}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#DC684C">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:locale" content="zh_TW"><meta property="og:site_name" content="基督徒光譜觀測站｜教會小本本">
<meta property="og:title" content="{E(t)}｜基督徒光譜觀測站"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:image:secure_url" content="{img}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(t)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(t)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{img}">
{ICONS.format(r='../../')}
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc,ensure_ascii=False)}</script>
</head><body class="st st-{kind}" data-view="beyond">
{head('../../',hash,kind)}
<main class="wrap"><p class="st-crumb"><span>{crumb}</span><a class="st-live" href="../../{hash}">看互動版 →</a></p><div id="root"><section class="section"><div class="ed-shell" data-v54-view="{d.get('view','')}" data-v54-detail="{d.get('detail','')}"><div id="ed-content">{d['html']}</div></div></section></div>
<p class="cta"><a href="../../{hash}">到互動版看這一頁，還有圖鑑和測驗 →</a></p></main>
{foot('../../')}
</body></html>"""

def listing(kind,ti,h1,lead,groups,md):
    """term/ 與 read/ 的總表頁"""
    E=html.escape;url=f'{SITE}{kind}/';hash={'term':'#beyond','read':'#beyond/features'}[kind]
    ld={"@context":"https://schema.org","@type":"CollectionPage","headline":h1,"description":md,"inLanguage":"zh-Hant-TW","url":url,"isPartOf":{"@type":"WebSite","name":"基督徒光譜觀測站","url":SITE}}
    toc=''.join(f'<a href="#{g}">{E(n)}</a>' for g,n,_,_ in groups)
    body=''.join(f'<section id="{g}"><h2>{E(n)}</h2><ul>'+''.join(f'<li><a href="{h}">{E(a)}{f"<small>{E(en)}</small>" if en else ""}</a><p>{E(x)}</p></li>' for h,a,en,x in L)+'</ul>'+(f'<p class="ix-more"><a href="../topic/{tp}/">看這個主題的整理 →</a></p>' if tp else '')+'</section>' for g,n,tp,L in groups)
    return f"""<!doctype html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(ti)}</title>
<meta name="description" content="{E(md)}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#DC684C">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="zh_TW"><meta property="og:site_name" content="基督徒光譜觀測站｜教會小本本"><meta property="og:title" content="{E(h1)}"><meta property="og:description" content="{E(md)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}og-image.jpg"><meta name="twitter:card" content="summary_large_image">
{ICONS.format(r='../')}
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head><body class="st st-index" data-view="beyond">
{head('../',hash,kind)}
<main class="wrap ix"><p class="st-crumb"><span><a href="../">首頁</a> › {KIND[kind]}</span><a class="st-live" href="../{hash}">看互動版 →</a></p><h1>{E(h1)}</h1><p class="ix-lead">{E(lead)}</p><nav class="ix-toc" aria-label="分類">{toc}</nav>{body}</main>
{foot('../')}
</body></html>"""

EXTRA=r"""
/* 靜態文章頁專用 */
:where(a.bt){display:inline-block;text-decoration:none;color:inherit;font:inherit;text-align:inherit;cursor:pointer}
body.st{padding:0;margin:0}
.st .sh{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px max(20px,calc((100vw - 1176px)/2));background:rgba(255,255,255,.82);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-bottom:1px solid #ecdcc4;position:sticky;top:0;z-index:30}
.st .sh a{text-decoration:none;color:#2b2a28}.st .brand{display:flex;align-items:center;gap:5px;white-space:nowrap;font-size:17px;font-weight:800}
.st .brand i{width:9px;height:9px;border-radius:50%;background:#DC684C;flex:none}.st .brand i:nth-child(2){background:#E9A04F}.st .brand i:nth-child(3){background:#EDC96E}.st .brand i:nth-child(4){background:#7C9A7D;margin-right:5px}.st .brand span{font-weight:500;font-size:13px;color:#6d6353;margin-left:8px}
.st .sh nav{display:flex;align-items:center;gap:18px;font-size:15px;font-weight:700;white-space:nowrap}.st .sh nav a{display:inline-flex;align-items:center;min-height:40px}.st .sh nav .go{padding:0 16px;border-radius:999px;background:#A33F2C;color:#fff}
.st .st-crumb{margin:18px 0 6px;font-size:14px;color:#6d6353}.st .st-crumb a{color:#6d6353}
.st .cta{margin:40px 0 20px;text-align:center}.st .cta a{display:inline-flex;align-items:center;min-height:48px;padding:0 24px;border-radius:999px;background:#A33F2C;color:#fff;text-decoration:none;font-weight:700}
.st .sf{margin-top:48px;padding:26px 20px 30px;background:#25382f;color:#c2cec2;text-align:center;font-size:14px}.st .sf p{margin:0 0 8px}.st .sf a{color:#e3ecdf;display:inline-flex;align-items:center;min-height:36px;margin:0 10px;text-underline-offset:3px}
.st .v123-wrap{display:block!important;overflow-x:auto!important;-webkit-overflow-scrolling:touch}
.st [id]{scroll-margin-top:84px}
.ix{max-width:1176px}.ix h1{font-size:clamp(28px,4vw,42px);margin:10px 0}.ix-lead{max-width:40em;font-size:17px}
.ix-toc{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 8px}.ix-toc a{display:inline-flex;align-items:center;min-height:38px;padding:0 14px;border:1px solid #e2d3bb;border-radius:999px;background:#fff;color:#5a4030;text-decoration:none;font-size:15px}
.ix section{margin:38px 0 0}.ix h2{font-size:24px;margin:0 0 12px;padding-left:12px;border-left:4px solid #DC684C}
.ix ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}.ix li{background:#fffdf8;border:1px solid #eadfca;border-radius:14px;padding:14px 16px}
.ix li a{font-weight:700;font-size:17px;color:#8f3524;text-decoration:none}.ix li a:hover{text-decoration:underline;text-underline-offset:4px}.ix li small{display:block;font-weight:500;font-size:13px;color:#6d6353}.ix li p{margin:4px 0 0;font-size:15px;line-height:1.65;color:#4d463c}.ix-more a{color:#48664A;font-weight:700}
@media(max-width:760px){.st .brand span{display:none}.st .sh{padding:8px 14px;gap:8px}.st .brand{font-size:15px;gap:3px}.st .brand i{width:7px;height:7px}.st .sh nav{gap:12px;font-size:14px}.st .sh nav .go{padding:0 12px}.ix ul{grid-template-columns:1fr}}
"""
def chrome():
    c=CHROME;a=c.index('.gb,.gb *');z=c.index('/* 故事頁：');return '\n/* 上方選單 */\n:root{--gbbar:0px}\n'+c[a:z]+EXTRA2
EXTRA2=r"""
body.st{background:#fffdf9}
@media(max-width:760px){body.st{padding-bottom:calc(69px + env(safe-area-inset-bottom))}.st>.wrap{padding-bottom:20px}}
html:has(body.st){scroll-padding-top:0}
.st #root [id][id],.st.st-index [id][id]{scroll-margin-top:calc(var(--gbbar) + 20px)!important}
.ix h2{display:flex;align-items:center;gap:34px;padding-left:0;border-left:0}.ix h2:before{content:"";flex:none;width:6px;height:6px;border-radius:50%;background:#dc684c;box-shadow:9px 0 #e9a04f,18px 0 #edc96e,27px 0 #7c9a7d}
.st .st-crumb{display:flex;align-items:center;justify-content:space-between;gap:16px}.st .st-crumb a.st-live{flex:none;font-weight:700;color:#A33F2C;text-decoration:none}
"""
def build_css():
    """從 index.html 抽出樣式；文章頁的按鈕都改成連結，所以 button 選擇器也要套用到 a.bt（權重不變）"""
    s=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
    css='\n'.join(re.findall(r'(?s)<style[^>]*>(.*?)</style>',s));css=re.sub(r'(?s)/\*.*?\*/','',css)
    css=re.sub(r'([^{}]+)\{',lambda m:re.sub(r'(?<![\w.#\-\[="])button(?![\w\-])',':is(button,a:where(.bt))',m[1])+'{',css)
    css=re.sub(r'\s*\n\s*','\n',css)
    open(os.path.join(ROOT,'site.css'),'w',encoding='utf-8').write(css+EXTRA+chrome())

def build_lists(R,D,F):
    ALIAS={'scope-extra':'salvation'};ORD=['traditions','scripture','canon-history','grace','cross','salvation','judgment','endtimes','church-extra','gender-ministry','spirituality','suffering','doubt','science','modern-theology','society','sexual-ethics','public-faith']
    N={t:zh(D[('topic',t)]['title']) for t in R['topics'] if ('topic',t) in D};G={}
    for i in R['terms']:
        k=re.sub(r'-card-\d+$','',i);k=ALIAS.get(k,k);d=D[('term',i)];G.setdefault(k,[]).append((i+'/',d['title'],d['en'],d['desc']))
    assert set(G)<=set(ORD),set(G)-set(ORD)
    gr=[(k,N[k],k,G[k]) for k in ORD if k in G]
    gr.append(('people','思想背後的人','',[('../person/'+s+'/',D[('person',s)]['title'],D[('person',s)]['en'],D[('person',s)]['desc']) for s,_ in R['people']]))
    n=len(R['terms'])
    md=f'{n} 個常見的神學名詞，每個都附英文原文、白話解說、不同傳統的看法和參考資料。從預定、揀選、千禧年到成功神學，用聽得懂的話說清楚。'
    os.makedirs(os.path.join(ROOT,'term'),exist_ok=True);open(os.path.join(ROOT,'term','index.html'),'w',encoding='utf-8').write(listing('term',f'神學名詞總表：{n} 個基督教名詞白話解說｜教會小本本','神學名詞總表',f'教會裡常聽到、卻不一定講得清楚的 {n} 個名詞，都整理在這裡。點進去可以看白話解說、各傳統的看法和參考資料。',gr,md))
    G={}
    for i in R['feats']: G.setdefault(F.get(i) or 'other',[]).append((i+'/',D[('read',i)]['title'],'',D[('read',i)]['desc']))
    ks=[k for k in ORD+[x for x in R['topics'] if x not in ORD] if k in G];rest=[k for k in G if k not in ks];assert not rest,rest
    n=len(R['feats'])
    open(os.path.join(ROOT,'read','index.html'),'w',encoding='utf-8').write(listing('read',f'小專題總表：{n} 篇信仰與教會文章｜教會小本本','小專題總表',f'從 Podcast《教會小本本》延伸出來的 {n} 篇文章，談經文、歷史、台灣教會現場，也談那些教會比較少聊的事。',[(k,N[k],k,G[k]) for k in ks],f'{n} 篇從 Podcast《教會小本本》延伸的小專題：經文解讀、教會歷史、台灣教會現場、信仰與生活，按主題分類。'))

async def main():
    R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'routes.json')))
    jobs=[('read',f,'#beyond/features/'+f) for f in R['feats']]+[('topic',t,'#beyond/'+t) for t in R['topics']]+[('term',t,'#beyond/'+t) for t in R['terms']]+[('comic',c,'#beyond/comics/'+c) for c in R.get('comics',[])]
    PP={k:s for s,k in R.get('people',[])};T=TRANSFORM.replace('__PEOPLE__',json.dumps(PP));build_css();only=set(sys.argv[1:]);PS=1;jobs+=[('person',s,'#beyond/people/'+k) for s,k in R.get('people',[])]
    for pid,ph,pt,pdsc,part in R.get('pages',[]):
        KIND['page']='分頁'
        E=html.escape;h='#'+ph;o=page('page',pid,h,{'title':pt,'desc':pdsc,'img':'','view':'','detail':'','html':f'<h1>{E(pt)}</h1><p>{E(pdsc)}</p>'}).replace('index,follow,max-image-preview:large','noindex,follow').replace(go(h),f'<script>location.replace("../../{h}")</script>')
        os.makedirs(os.path.join(ROOT,'page',pid),exist_ok=True);open(os.path.join(ROOT,'page',pid,'index.html'),'w',encoding='utf-8').write(o)
    if only: jobs=[j for j in jobs if j[1] in only]
    urls=[SITE,SITE+'term/',SITE+'read/']+[SITE+'subtext/']+[SITE+f'subtext/{x}.html' for x in ['episode']+['%02d'%k for k in range(2,13)]];done=[]
    D={}
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1100,'height':900})
        await pg.route(re.compile(r'.*youtube.*'),lambda r:r.abort())
        for kind,id,h in jobs:
            await pg.goto(B+h);await pg.wait_for_timeout(450)
            d=await pg.evaluate(T,kind)
            if not d or not d['title'] or len(d['html'])<300: print('skip',kind,id);continue
            os.makedirs(os.path.join(ROOT,kind,id),exist_ok=True)
            open(os.path.join(ROOT,kind,id,'index.html'),'w',encoding='utf-8').write(page(kind,id,h,d))
            urls.append(f'{SITE}{kind}/{id}/');done.append((kind,id,d['title']));D[(kind,id)]=d
        F=await pg.evaluate("Object.fromEntries(Object.values(V131F).map(f=>[f.id,f.series]))")
        await b.close()
    if only: print('partial',len(done));return
    build_lists(R,D,F)
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if u==SITE else "0.7"}</priority></url>\n' for u in urls)+'</urlset>\n'
    open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf-8').write(sm)
    json.dump(done,open(os.path.join(ROOT,'tools','static_pages.json'),'w',encoding='utf-8'),ensure_ascii=False)
    print('pages',len(done))
asyncio.run(main());__import__('subprocess').run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_og_home.py')])
