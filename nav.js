// 名詞頁、小專題頁共用。以後要改上方選單的文字、順序或連結，改下面兩行，只要上傳這個檔案，三百多頁會一起更新。
const MAIN=[["overview", "首頁"], ["axes", "整體結果"], ["groups", "教會之間"], ["beyond", "光譜之外"], ["share", "做張圖卡"]];
const LOCAL=[["beyond", "知識首頁"], ["beyond/tools", "互動圖鑑"], ["beyond/people", "思想背後的人"], ["beyond/features", "深入閱讀"], ["beyond/scope", "關於圖鑑"]];
(()=>{
 const root=document.querySelector('.gb-brand').getAttribute('href');
 const sync=(box,list)=>{
  const links=[...box.querySelectorAll('a:not(.gb-search)')],key=a=>a.getAttribute('href').split('#')[1];
  if(JSON.stringify(links.map(a=>[key(a),a.textContent.trim()]))===JSON.stringify(list))return;
  const on=links.find(a=>a.matches('.on')),old=on&&key(on),icon=Object.fromEntries(links.map(a=>[key(a),a.querySelector('svg')]));
  if(box.matches('.gb-bot')&&!icon.share){const t=document.createElement('template');t.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v14H4zM4 16l5-5 4 4 2-2 5 4"/><circle cx="15.5" cy="9" r="1.5"/></svg>';icon.share=t.content.firstChild}
  const end=box.querySelector('.gb-search');links.forEach(a=>a.remove());
  list.forEach(([h,t])=>{const a=document.createElement('a'),s=document.createElement('span');a.href=root+'#'+h;s.textContent=t;if(icon[h])a.append(icon[h]);a.append(s);if(h===old){a.className='on';a.setAttribute('aria-current','true')}box.insertBefore(a,end)});
 };
 sync(document.querySelector('.gb-nav .gb-w'),MAIN);sync(document.querySelector('.gb-local .gb-w'),LOCAL);sync(document.querySelector('.gb-bot'),MAIN);
 // 手機上第二排要左右滑，讓目前這一項一進來就看得到
 const row=document.querySelector('.gb-local .gb-w'),on=row.querySelector('.on');
 if(on&&row.scrollWidth>row.clientWidth)row.scrollLeft=on.offsetLeft-row.offsetLeft-(row.clientWidth-on.offsetWidth)/2;
 // 右下角分享鈕，跟主站一樣；文章頁的連結帶 ?go，朋友點開會直接進互動版
 const share=document.createElement('div');share.className='v245-fab';
 share.innerHTML='<span class="v245-fmsg" aria-live="polite"></span><button type="button" aria-label="分享這頁"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg><b>分享</b></button>';
 document.body.append(share);const msg=share.firstChild;
 const say=t=>{msg.textContent=t;msg.classList.add('on');clearTimeout(msg.t);msg.t=setTimeout(()=>msg.classList.remove('on'),3600)};
 share.lastChild.onclick=async()=>{
  const url=document.querySelector('link[rel=canonical]').href+(document.body.matches('.st-index')?'':'?go'),title=(document.querySelector('h1')||document).textContent?.trim()||document.title;
  if(navigator.share&&matchMedia('(pointer:coarse)').matches)try{await navigator.share({title,url});return}catch(e){if(e.name==='AbortError')return}
  try{await navigator.clipboard.writeText(url);say('已複製連結，貼到 LINE 或 FB 會出現這頁的封面')}catch{prompt('複製這個網址',url)}
 };
 document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();location.href=document.querySelector('.gb-search').href}});
})();
// 焦點外框只給 Tab 鍵操作
for(const [t,k] of [['keydown',1],['pointerdown',0],['mousedown',0]])addEventListener(t,e=>{if(k&&e.key!=='Tab')return;document.documentElement.classList.toggle('kb',!!k)},true);
// 參考文獻收進抽屜，預設關閉
document.querySelectorAll('section.v187-sources').forEach(s=>{const h=s.querySelector('h2');if(!h||s.closest('#faith-compare,#faith-tree'))return;const d=document.createElement('details'),m=document.createElement('summary');d.className='v187-sources v327-refs';d.id=s.id;m.innerHTML='本頁參考文獻<small>'+s.querySelectorAll('li').length+' 筆</small>';h.remove();d.append(m,...s.childNodes);s.replaceWith(d)});
document.querySelectorAll('details.v187-sources[open]:not([id])').forEach(d=>{d.open=false;d.classList.add('v327-refs')});
