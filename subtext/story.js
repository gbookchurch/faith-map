'use strict';
const story = document.getElementById('story');
const about = document.querySelector('dialog');
document.getElementById('about').onclick = () => about.showModal();
const requestedID=document.documentElement.dataset.ep||new URLSearchParams(location.search).get('id');
const episode=Object.hasOwn(episodes,requestedID)?episodes[requestedID]:null;
const episodeIndex=episode?Number(episode.id)-1:0;
if(episode){
 document.getElementById('aboutIntro').textContent=episode.intro;
 story.classList.add('illustrated','ep'+episode.id);
}
// Both matched and unused branches can be reviewed from the same data file.
const escapeText = value=>typeof value==='string'?value.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;'):value;
const content=episode?JSON.parse(JSON.stringify(episode),(_,v)=>escapeText(v)):null;
const scenes = content?content.scenes:[
 {time:'主日禮拜後', alt:'教會外的長椅上，你低頭看著手機，朋友坐在身旁。', copy:'為了這份工作，你準備了三個月。禮拜結束，你打開手機，看到一封落選通知。你把手機遞給身旁的朋友，她看完，輕聲說：', quote:'上帝有祂最好的安排。', ask:'聽到這句話，你會怎麼理解「安排」？',
 choices:['這次沒錄取，是上帝早就決定好的。','上帝早就知道結果，錄取誰由公司決定。','上帝容許我落選，也能從中帶出好事。','我還不確定這跟上帝有什麼關係。']},
 {time:'三天後的早上',alt:'早晨的光照進窗邊，你接起電話，露出驚喜的笑容。',copy:'手機響了，是那家公司的電話。人資說，原本錄取的人決定去別家公司，接著問你：',quote:'下個月能來上班嗎？',ask:'現在回頭看，哪一段最像上帝的安排？',
 choices:['是落選。那三天的等待有它的用意。','是這通電話。我等的機會終於來了。','從落選到錄取，都是祂的安排。','我很開心，但光看結果還說不準。']}
];
const reflections=content?content.ending.reflections:[
 ['你把目光留在那三天。既然落選有它的用意，你覺得上帝希望你在等待中經歷什麼？那時候的你，有辦法看見嗎？','禮拜天你覺得，落選是上帝決定的。今天你更想把錄取稱作祂的安排。兩次你都用了「安排」，這個詞的意思一樣嗎？','你把兩個看似相反的結果，放進同一個計畫裡。那位決定去別家公司的人，在這個計畫裡有多少選擇的空間？','禮拜天的你很確定，落選是上帝決定的。現在你對事情的解釋多了一點保留。那通電話讓你重新想了哪一部分？'],
 ['你先想到公司能自己決定錄取誰，後來又在等待中看見意義。這段等待對你有意義，跟上帝刻意讓你等三天，兩者有多接近？','你相信公司能做決定，也把這通電話看作上帝給的機會。當那位求職者改變心意時，你怎麼理解上帝在其中的角色？','公司的決定、另一個人的選擇，現在都成了你口中「整個過程」的一部分。你能想像上帝怎樣透過人的自由選擇來成就祂的心意嗎？','你相信上帝知道事情會怎麼發展，也對自己能從中讀出多少保持謹慎。「上帝知道」跟「我知道上帝的意思」，中間隔了多遠？'],
 ['你原本相信，落選之後仍有好事可能發生。回頭看，你把意義放在等待本身。那三天裡，有什麼值得你帶進下一份工作？','你盼望失望中能有好事發生，後來真的接到了電話。假如朋友問你「所以落選是為了讓你更珍惜這份工作嗎」，你會怎麼回答？','從「上帝能帶出好事」到「整個過程都有安排」，你怎麼理解這兩句話的關係？上帝能善用一次挫折，也就表示祂事先決定了那次挫折嗎？','你仍然可以盼望上帝從挫折中帶出好事，同時對這通電話的來由保留判斷。這樣的盼望，會讓你在落選那天怎麼禱告？'],
 ['落選那天你還看不出上帝的意思。現在回頭看，你在那三天找到了意義。是等待的經驗，還是後來的好消息，讓你有了這個想法？','一封落選通知讓你摸不著頭緒，一通錄取電話卻讓你想到上帝。喜歡的結果，會不會讓我們更容易認出祂的安排？','現在你能把兩件事串成一個故事了。假如在接到電話之前，朋友就說她知道整個計畫，你會想問她什麼？','消息從落選變成錄取，你兩次都替未知留了位置。就算還不知道上帝的用意，你會想為哪件事向祂說聲謝謝？']
];
const answers=[];
const progress=(n,title)=>'<div class="topline"><p class="eyebrow">'+title+'</p><div class="progress" aria-label="第 '+(n+1)+' 步，共 3 步">'+[0,1,2].map(i=>'<i class="'+(i<n?'done':i===n?'now':'')+'"></i>').join('')+'<span>'+(n+1)+' / 3</span></div></div>';
const art=n=>'<div class="art '+(n?'second':'')+'" role="img" aria-label="'+scenes[n].alt+'"></div>';
const back='<button class="back" data-action="back">回到上一幕</button>';
let step=0;
function scene(n){
 const s=scenes[n];
 return art(n)+'<section class="content">'+progress(n,s.time)+'<p class="narrative">'+s.copy+'</p><h1 class="quote" id="heading"><span>「</span>'+s.quote+'<span>」</span></h1>'+
 (n?'<p class="previous">'+(episode?'上一幕你選了':'三天前，你的想法是')+'「'+scenes[0].choices[answers[0]]+'」'+'</p>':'')+
 '<h2 class="question" id="question">'+s.ask+'</h2><div class="choices" role="group" aria-labelledby="question">'+s.choices.map((label,i)=>'<button class="choice" data-choice="'+i+'" aria-pressed="'+(answers[n]===i)+'"><span class="letter">'+ 'ABCD'[i]+'</span><span>'+label+'</span></button>').join('')+'</div>'+(n?'<div class="actions">'+back+'</div>':'')+'</section>';
}
const notes=[
 ['上帝的主權與人的決定','公司選了另一個人，那個人又選了別家公司。當你說上帝掌管一切，你認為祂怎麼參與這兩個決定？如果對方願意報到，你還會用同樣的方式理解上帝的主權嗎？'],
 ['預知與自由意志','「上帝事先知道他會婉拒」談的是上帝知道什麼。「他能不能選擇接受」問的是人有多少自由。試著分開回答這兩個問題，再想想它們怎麼連在一起。'],
 ['容許與護理','「容許」留下了一個可能，發生的事未必都是上帝直接促成的。「護理」關心的是上帝怎樣持續照顧、引導受造世界。即使沒有這份工作，你會在哪些地方感受到祂的照顧？'],
 ['信靠與保留判斷','你可以相信上帝看顧自己，卻仍然不知道祂為什麼容許這次落選。當朋友也遇到挫折時，你能分享自己相信的事，也能留點空間，聽聽他怎麼理解自己的經歷。']
];
function newEnding(e,a,b){
 return '<h1 id="heading">'+e.title+'</h1><p class="narrative">'+reflections[a][b]+'</p>'+
 '<blockquote class="thought">'+e.thought+'</blockquote>'+
 '<details><summary>'+content.topic+'</summary><p>'+e.note+'</p></details>'+
 '<details><summary>可以怎麼說？</summary><p>「'+e.say+'」</p></details>';
}
function ending(){
 const [a,b]=answers;
 const record=scenes.map((s,i)=>'<figure class="record">'+art(i)+'<figcaption><b>'+ (episode?s.time:i?'接到錄取電話':'收到落選通知') +'</b>'+s.choices[answers[i]]+'</figcaption></figure>').join('');
 return '<section class="recap" aria-label="你在兩幕裡的選擇">'+record+'</section><section class="content ending">'+progress(2,'回看你的選擇')+
 (episode?newEnding(content.ending,a,b):
 '<h1 id="heading"><span>「安排」這兩個字，</span><span>意思變了嗎？</span></h1><p class="narrative">'+reflections[a][b]+'</p>'+
 '<blockquote class="thought"><span>如果那通電話一直沒來，</span><span>你會怎麼理解朋友口中的「最好」？</span></blockquote>'+
 '<details><summary>'+notes[a][0]+'</summary><p>'+notes[a][1]+'</p></details>'+
 '<details><summary>換成朋友落選，你會怎麼說？</summary><p>想像她把手機遞給你，畫面上是那封落選通知。你會想先說什麼？</p><p>「我知道你為了這份工作準備了好久。等一下要不要一起吃個飯？我今天下午有空。」</p><p>這一次，把「安排」先留給她自己慢慢想。你也可以問她，想不想一起禱告。</p></details>')+
 theology[episode?episode.id:'01']+'<div class="actions">'+back+'<button class="back" data-action="restart">重新體驗</button><a class="primary homeLink" href="index.html#contents">回故事目錄</a></div><div class="shareRow"><button type="button" class="shareBtn" data-label="分享這篇故事"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V4m-4 3.5L12 3.5l4 4M6 11H5v9h14v-9h-1"/></svg><span>分享這篇故事</span></button></div></section>';
}
function render(n,initial=false){
 step=n;
 if(n===2)reading.mark(episodeIndex,true);
 story.innerHTML=n===2?ending():scene(n);
 document.title=(n===2?'回看你的選擇':scenes[n].time)+(episode?'｜'+episode.title:'')+'｜教會裡的潛台詞';
 if(!initial){story.focus({preventScroll:true});window.scrollTo(0,0)}
}
story.addEventListener('click',e=>{
 const el=e.target.closest('button');
 if(!el||!story.contains(el)||e.detail>1)return;
 if(el.dataset.action==='restart'){answers.length=0;render(0)}
 else if(el.dataset.action==='back'){render(Math.max(0,step-1))}
 else if(step<2&&el.dataset.choice!==undefined){
 const value=Number(el.dataset.choice);
 if(answers[step]!==value) answers.length=step;
 answers[step]=value;
 render(step+1);
 }
});
render(0,true);
