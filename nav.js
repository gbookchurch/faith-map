// 名詞頁、小專題頁共用。以後要改上方選單的文字、順序或連結，改下面兩行，只要上傳這個檔案，三百多頁會一起更新。
const MAIN=[["overview", "首頁"], ["axes", "整體結果"], ["groups", "教會之間"], ["beyond", "光譜之外"]];
const LOCAL=[["beyond", "知識首頁"], ["beyond/tools", "互動圖鑑"], ["beyond/people", "思想背後的人"], ["beyond/features", "深入閱讀"], ["beyond/scope", "關於圖鑑"]];
(()=>{
 const root=document.querySelector('.gb-brand').getAttribute('href');
 const sync=(box,list)=>{
  const links=[...box.querySelectorAll('a')],key=a=>a.getAttribute('href').split('#')[1];
  if(JSON.stringify(links.map(a=>[key(a),a.textContent.trim()]))===JSON.stringify(list))return;
  const on=links.find(a=>a.matches('.on')),old=on&&key(on),icon=Object.fromEntries(links.map(a=>[key(a),a.querySelector('svg')]));
  if(box.matches('.gb-bot')&&!icon.share){const t=document.createElement('template');t.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v14H4zM4 16l5-5 4 4 2-2 5 4"/><circle cx="15.5" cy="9" r="1.5"/></svg>';icon.share=t.content.firstChild}
  links.forEach(a=>a.remove());
  list.forEach(([h,t])=>{const a=document.createElement('a'),s=document.createElement('span');a.href=root+'#'+h;s.textContent=t;if(icon[h])a.append(icon[h]);a.append(s);if(h===old){a.className='on';a.setAttribute('aria-current','true')}box.append(a)});
 };
 sync(document.querySelector('.gb-nav .gb-w'),MAIN);sync(document.querySelector('.gb-local .gb-w'),LOCAL);sync(document.querySelector('.gb-bot'),MAIN);
 // 手機上第二排要左右滑，讓目前這一項一進來就看得到
 const row=document.querySelector('.gb-local .gb-w'),on=row.querySelector('.on');
 if(on&&row.scrollWidth>row.clientWidth)row.scrollLeft=on.offsetLeft-row.offsetLeft-(row.clientWidth-on.offsetWidth)/2;
 // 分享鈕在頁首，跟主站一樣；文章頁的連結帶 ?go，朋友點開會直接進互動版
 const share=document.querySelector('[data-top-share]'),msg=document.querySelector('.top-msg');
 const say=t=>{msg.textContent=t;msg.classList.add('on');clearTimeout(msg.t);msg.t=setTimeout(()=>msg.classList.remove('on'),3600)};
 share.onclick=async()=>{
  const url=document.querySelector('link[rel=canonical]').href+(document.body.matches('.st-index')?'':'?go'),title=(document.querySelector('h1')||document).textContent?.trim()||document.title;
  if(navigator.share&&matchMedia('(pointer:coarse)').matches)try{await navigator.share({title,url});return}catch(e){if(e.name==='AbortError')return}
  try{await navigator.clipboard.writeText(url);say('已複製連結，貼到 LINE 或 FB 會出現這頁的封面')}catch{prompt('複製這個網址',url)}
 };
 document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();location.href=document.querySelector('.gb-find').href}});
})();
// 焦點外框只給 Tab 鍵操作
for(const [t,k] of [['keydown',1],['pointerdown',0],['mousedown',0]])addEventListener(t,e=>{if(k&&e.key!=='Tab')return;document.documentElement.classList.toggle('kb',!!k)},true);
// 參考文獻收進抽屜，預設關閉
document.querySelectorAll('section.v187-sources').forEach(s=>{const h=s.querySelector('h2');if(!h||s.closest('#faith-compare,#faith-tree'))return;const d=document.createElement('details'),m=document.createElement('summary');d.className='v187-sources v327-refs';d.id=s.id;m.innerHTML='本頁參考文獻<small>'+s.querySelectorAll('li').length+' 筆</small>';h.remove();d.append(m,...s.childNodes);s.replaceWith(d)});
document.querySelectorAll('details.v187-sources[open]:not([id])').forEach(d=>{d.open=false;d.classList.add('v327-refs')});
// 小專題的分類標籤（V3.41 重新整理過的）
(()=>{
 const T={"影視娛樂": "spi-three-evils ce-cult ce-celebrity ce-wave spi-art se-pray-away ce-midnight-mass ce-tammy-faye sci-chi-earth suf-silence soc-paris-olympics pf-the-family", "教會醜聞": "ce-chc ce-pastor-wife pf-falwell ce-hillsong ce-god-told ce-harassment ce-gateway ce-ihop ce-scandal", "人物故事": "se-drag spi-edward soc-teahouse se-huanhuan se-triple se-hiv se-bridge ce-yale", "迷思破解": "spi-exorcism spi-worship spi-old-self ce-covering", "生活應用": "suf-forgive", "聖經與社會": "pf-war pf-common-sense"},C={"教會醜聞":"#DC684C","迷思破解":"#DC684C","影視娛樂":"#E9A04F"},M={};
 for(const c in T)T[c].split(' ').forEach(k=>M[k]=c);
 const set=(l,c)=>{if(!l||!c)return;if(l.matches('.v235-ftype')){l.textContent=c+(l.textContent.includes(' · ')?' · '+l.textContent.split(' · ').slice(1).join(' · '):'');return}
  l.textContent=c;if(l.style.background){l.style.background=C[c]||'#7C9A7D';l.style.color='#fff'}};
 document.querySelectorAll('a[href*="read/"]').forEach(a=>{const m=a.getAttribute('href').match(/read\/([\w-]+)\/$/);if(m)set(a.querySelector('.v131-type,.v235-ftype'),M[m[1]])});
 const m=location.pathname.match(/\/read\/([\w-]+)\//);if(m)set([...document.querySelectorAll('.v131-type')].find(e=>!e.closest('a')),M[m[1]]);
})();
// 小專題節目區：YouTube／Apple Podcasts 切換
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-v249-tab]');if(!b)return;const box=b.closest('.v169-pod');if(!box)return;const t=b.dataset.v249Tab;
 box.querySelectorAll('[data-v249-tab]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});
 const yt=box.querySelector('.v249-yt'),ap=box.querySelector('.v249-ap');if(!yt||!ap)return;
 if(t==='ap'){yt.hidden=true;const f=yt.querySelector('iframe');if(f){f.dataset.src=f.dataset.src||f.src;f.src='about:blank'}ap.hidden=false;if(!ap.querySelector('iframe')){ap.innerHTML=`<iframe title="Apple Podcasts 播放器" allow="autoplay *; encrypted-media *; fullscreen *; clipboard-write" height="175" sandbox="allow-forms allow-popups allow-same-origin allow-scripts allow-storage-access-by-user-activation allow-top-navigation-by-user-activation" src="${ap.dataset.src}"></iframe>`}}
 else{ap.hidden=true;const g=ap.querySelector('iframe');if(g)g.remove();yt.hidden=false;const f=yt.querySelector('iframe');if(f&&f.dataset.src&&f.src==='about:blank')f.src=f.dataset.src}});
