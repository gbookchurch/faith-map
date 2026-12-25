// 只分享這一頁的固定網址，不帶讀者的選擇。
document.addEventListener('click',async e=>{
 const b=e.target.closest('.shareBtn');if(!b)return;
 const url=document.querySelector('link[rel=canonical]').href,title=document.querySelector('meta[property="og:title"]').content,label=b.querySelector('span');
 const say=t=>{label.textContent=t;setTimeout(()=>label.textContent=b.dataset.label,2200)};
 if(navigator.share)try{await navigator.share({title,url});return}catch(err){if(err.name==='AbortError')return}
 try{await navigator.clipboard.writeText(url);say('已複製連結')}catch{prompt('複製這個網址',url)}
});
