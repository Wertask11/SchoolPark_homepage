(()=>{
const $=q=>document.querySelector(q),all=q=>Array.from(document.querySelectorAll(q))
if($('#find')){
 const q=$('#find input'),[cat,time]=all('#find select'),more=$('#more'),cards=all('.examples a')
 let full=false
 function render(){
   let n=0
   for(const a of cards){
    const ok=(!cat.value||cat.value===a.dataset.cat)&&(!time.value||time.value===a.dataset.min)&&q.value.toLowerCase().trim().split(/\s+/).every(w=>a.textContent.toLowerCase().includes(w))
    a.hidden=!ok||(++n>6&&!full)
   }
   $('#hits').textContent=n?n+'件の授業案':'該当する授業案がありません。条件を変えてください。'
   more.hidden=n<=6||full
 }
 q.oninput=cat.onchange=time.onchange=()=>{full=false;render()}
 $('#find button').onclick=()=>{q.value=cat.value=time.value='';full=false;render()}
 more.onclick=()=>{full=true;render();cards.filter(a=>!a.hidden)[6]?.focus()}
 render()
}
if($('#materials')){
 const cards=all('.lesson'),tabs=all('#materials .pills button'),sel=$('#lessonSelect'),query=new URLSearchParams(location.search)
 function show(a,update=true){
   let i=cards.indexOf(a)
   if(i<0)return
   sel.replaceChildren()
   cards.forEach((c,k)=>{c.hidden=c!==a;if(c.dataset.cat===a.dataset.cat)sel.add(new Option(c.querySelector('h3').textContent,k,false,k===i))})
   tabs.forEach(t=>{let on=t.textContent===a.dataset.cat;t.classList.toggle('active',on);t.setAttribute('aria-pressed',on)})
   if(update)history.replaceState(null,'','?lesson='+(i+1)+'#materials')
 }
 sel.onchange=()=>show(cards[sel.value])
 tabs.forEach(t=>t.onclick=()=>show(cards.find(c=>c.dataset.cat===t.textContent)))
 show(cards[Number(query.get('lesson'))-1]||cards.find(c=>c.dataset.cat===query.get('type'))||cards[0],false)
}
})()
