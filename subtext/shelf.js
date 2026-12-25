'use strict';
const titles=[
 ['上帝有祂最好的安排','神的護理與自由意志'],
 ...Object.values(episodes).sort((a,b)=>a.id.localeCompare(b.id)).map(d=>[d.title,d.topic]),
];
const $=id=>document.getElementById(id);
const panel=$('panel'),body=$('panelContent');
const number=i=>String(i+1).padStart(2,'0');
const cover=i=>'<span aria-hidden="true" class="cover" style="--x:'+i%4+';--y:'+Math.floor(i/4)+'"></span>';
const visited=i=>reading.completed(i)?'已讀完':'曾試讀';
const status=(i,list)=>list.includes(i)?'<em class="read">✓ '+visited(i)+'</em>':'互動故事';
function row(i,list){
 const escape=value=>value.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
 const [name,topic]=titles[i].slice(0,2).map(escape);
 const item=cover(i)+'<span class="entryText"><span class="entryTop"><span class="num">'+number(i)+'</span>'+status(i,list)+'</span><strong>'+name+'</strong><span class="topic">'+topic+'</span></span>';
 return '<a class="entry" href="'+(i?number(i):'episode')+'.html">'+item+'</a>';
}
function paint(){
 const seen=reading.read();
 $('titles').innerHTML=titles.map((_,i)=>row(i,seen)).join('');
 $('startLabel').textContent=seen.includes(0)?'再讀一次':'開始閱讀';
 $('featureStatus').textContent=seen.includes(0)?'✓ 已讀完':'';
}

function show(html){
 body.innerHTML=html;
 if(!panel.open)panel.showModal();
 panel.scrollTop=0;
 $('panelTitle').focus({preventScroll:true});
}
function log(){
 const seen=reading.read();
 show('<div class="log"><h2 id="panelTitle" tabindex="-1">閱讀紀錄</h2><p class="fine">這台裝置只記下讀過哪些篇目，不保留答案。</p>'+(seen.length?seen.map(i=>row(i,seen)).join('')+'<button class="back clear">清除閱讀紀錄</button>':'<p class="empty">讀完一篇故事，就會在這裡看到它。</p><button class="primary" data-log="no">看故事目錄</button>')+'</div>');
}
$('historyBtn').onclick=log;
panel.onclick=e=>{
 const t=e.target.closest('button');
 if(e.target===panel||t?.matches('.close')){panel.close();return}
 if(!t)return;
 if(t.dataset.log==='yes'){log();return}
 if(t.dataset.log==='no'){panel.close();$('contents').scrollIntoView();return}
 if(t.matches('.clear'))show('<h2 id="panelTitle" tabindex="-1">清除這台裝置上的閱讀紀錄？</h2><div class="actions"><button class="back" data-log="yes">取消</button><button class="primary" id="confirm">確定清除</button></div>');
 else if(t.id==='confirm'){reading.clear();log()}
};
panel.onclose=paint;
window.addEventListener('pageshow',paint);
window.addEventListener('storage',paint);
paint();
