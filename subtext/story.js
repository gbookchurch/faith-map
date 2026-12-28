'use strict';
const story=document.getElementById('story'),about=document.querySelector('dialog');
document.getElementById('about').onclick=()=>about.showModal();
const asked=document.documentElement.dataset.ep||new URLSearchParams(location.search).get('id');
const id=Object.hasOwn(stories,asked)?asked:'01',S=stories[id];
document.getElementById('aboutIntro').textContent=S.intro;
if(id!=='01')story.classList.add('illustrated','ep'+id);
// 選擇只留在這一頁的記憶體裡，不儲存也不送出。
const picks=[];let step=0,busy=false;
const calm=matchMedia('(prefers-reduced-motion:reduce)');
document.addEventListener('touchstart',()=>{},{passive:true}); // iPhone 要有這行，按下去才會有反應
const P=(L,c='')=>L.map(t=>'<p class="narrative'+c+'">'+t+'</p>').join('');
const headRow=(n,t)=>'<div class="topline"><p class="eyebrow">'+t+'</p><div class="progress" aria-label="第 '+(n+1)+' 段，共 3 段">'+[0,1,2].map(i=>'<i class="'+(i<n?'done':i===n?'now':'')+'"></i>').join('')+'<span>'+(n+1)+' / 3</span></div></div>';
const back='<button class="back" data-action="back">回到上一幕</button>';
function scene(n){
 const s=S.scenes[n];
 return '<div class="art'+(n?' second':'')+'" role="img" aria-label="'+s.alt+'"></div><section class="content">'+headRow(n,s.time)+(n?P([S.scenes[0].after[picks[0]]],' after'):'')+P(s.p)+
 '<h1 class="quote" id="heading">'+s.q+'</h1><h2 class="question" id="question">'+s.ask+'</h2><div class="choices" role="group" aria-labelledby="question">'+
 s.c.map((t,i)=>'<button class="choice" data-choice="'+i+'" aria-pressed="'+(picks[n]===i)+'"><span>'+t+'</span></button>').join('')+'</div>'+(n?'<div class="actions">'+back+'</div>':'')+'</section>';
}
function ending(){
 return '<article class="content ending">'+headRow(2,'後來')+P([S.scenes[1].after[picks[1]],...S.later])+
 '<section class="obs"><p class="eyebrow">反思與觀察</p><h1 id="heading">'+S.oh+'</h1>'+P(S.obs)+'<p class="think">'+S.think+'</p></section>'+
 theology[id]+'<div class="actions">'+back+'<button class="back" data-action="restart">從頭再讀</button><a class="primary homeLink" href="index.html#contents">回故事目錄</a></div><div class="shareRow"><button type="button" class="shareBtn" data-label="分享這篇故事"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V4m-4 3.5L12 3.5l4 4M6 11H5v9h14v-9h-1"/></svg><span>分享這篇故事</span></button></div></article>';
}
function render(n,first){
 step=n;if(n===2)reading.mark(Number(id)-1,true);
 story.classList.toggle('done',n===2);
 story.innerHTML=n===2?ending():scene(n);
 document.title=(n===2?S.o:S.scenes[n].time)+'｜'+S.title+'｜教會裡的潛台詞';
 if(!first){story.focus({preventScroll:true});window.scrollTo(0,Math.max(0,document.querySelector('.gb-bar').offsetTop-(innerWidth>760?121:0)))}
}
story.addEventListener('click',e=>{
 const el=e.target.closest('button');if(!el||e.detail>1||busy)return;
 if(el.dataset.action==='restart'){picks.length=0;render(0)}
 else if(el.dataset.action==='back')render(Math.max(0,step-1));
 else if(step<2&&el.dataset.choice!==undefined){const v=Number(el.dataset.choice);if(picks[step]!==v)picks.length=step;picks[step]=v;
  // 選了以後先凹進去停一下，再進到下一幕
  busy=true;el.classList.add('picked');el.parentNode.classList.add('chosen');
  story.querySelectorAll('[data-choice]').forEach(b=>b.setAttribute('aria-pressed',String(b===el)));
  setTimeout(()=>{busy=false;render(step+1)},calm.matches?120:480)}
});
render(0,true);
