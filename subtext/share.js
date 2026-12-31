// 焦點外框只給 Tab 鍵操作
for(const [t,k] of [['keydown',1],['pointerdown',0],['mousedown',0]])addEventListener(t,e=>{if(k&&e.key!=='Tab')return;document.documentElement.classList.toggle('kb',!!k)},true);
// 手指或滑鼠一碰到回主站的連結，就先把主站載好
let warmed=false;for(const t of ['pointerover','touchstart'])document.addEventListener(t,e=>{if(!warmed&&e.target.closest?.('a[href^="../#"],a[href="../"]')){warmed=true;fetch('../').catch(()=>{})}},{passive:true});
// Ctrl / ⌘ K 開全站搜尋，跟主站一樣。
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();location.href=document.querySelector('.gb-find').href}});
// 只分享這一頁的固定網址，不帶讀者的選擇。
document.addEventListener('click',async e=>{
 const b=e.target.closest('.shareBtn,[data-top-share]');if(!b)return;
 const url=document.querySelector('link[rel=canonical]').href,title=document.querySelector('meta[property="og:title"]').content,label=b.querySelector('span');
 const tip=b.parentElement.querySelector('.top-msg');
 const say=t=>{if(tip){tip.textContent=t;tip.classList.add('on');setTimeout(()=>tip.classList.remove('on'),2600);return}label.textContent=t;setTimeout(()=>label.textContent=b.dataset.label,2200)};
 if(navigator.share)try{await navigator.share({title,url});return}catch(err){if(err.name==='AbortError')return}
 try{await navigator.clipboard.writeText(url);say('已複製連結')}catch{prompt('複製這個網址',url)}
});
