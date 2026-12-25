const reading=(()=>{
 const historyKey='gbookchurch.subtext.s1.read', doneKey='gbookchurch.subtext.s1.completed';
 let memory = new Map(), offline=false;
 function load(key){
  if(!offline)try {
   const raw=JSON.parse(localStorage.getItem(key)||'[]');
   memory.set(key,Array.isArray(raw)?[...new Set(raw.filter(n=>Number.isInteger(n)&&n>=0&&n<12))]:[]);
  }catch{offline=true}
  return memory.get(key)||[];
 }
 function save(key,rows){
  memory.set(key,rows);
  if(!offline)try {
   if(rows.length)localStorage.setItem(key,JSON.stringify(rows));
   else localStorage.removeItem(key);
  }catch{offline=true}
 }
 function read(){return load(historyKey)}
 function completed(n){return n===0?read().includes(0):load(doneKey).includes(n)}
 function mark(n,done=false){
  const recent=read(),full=load(doneKey);
  save(historyKey,[n,...recent.filter(x=>x!==n)]);
  if(done&&n!==0&&!full.includes(n))save(doneKey,[...full,n]);
 }
 function clear(){save(historyKey,[]);save(doneKey,[])}
 return {read,completed,mark,clear};
})();
