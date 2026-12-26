(()=>{
const form=document.querySelector('.draft'), {topic,who,email,message}=form.elements, status=form.querySelector('[role=status]'),btn=form.querySelector('button'),box=document.querySelector('#confirm'),[edit,send]=box.querySelectorAll('button')
const preview=location.hostname!=='school-park-homepage.vercel.app'
const labels=[...document.querySelectorAll('.contact-list a')].map(a=>a.textContent.trim()).concat(['探究の窓口（仮称）','Emu Inquiry OS（探究の提供・WIL）','Emu for SchoolPark','Camellia'])
labels.forEach(l=>topic.add(new Option(l,l)))
function prefill(){
 let key=new URLSearchParams(location.search).get('service')
 try{key=decodeURIComponent(location.hash.slice(1))||key}catch{}
 key=new Map([['Emu','Emu for SchoolPark'],['探究の窓口','探究の窓口（仮称）'],['探究の提供とWIL','Emu Inquiry OS（探究の提供・WIL）']]).get(key)||key
 if(labels.includes(key)){topic.value=key;requestAnimationFrame(()=>form.scrollIntoView())}
}
addEventListener('load',prefill);addEventListener('hashchange',prefill)
document.getElementById('notice').textContent=preview?'確認用です。架空の情報でお試しください。外部に送信されません。':'送信前に内容を確認できます。'
btn.disabled=false
let busy=false,payload
function show(s){status.textContent=s;status.focus()}
form.onsubmit=e=>{
 e.preventDefault()
 if(busy)return
 if(!who.value.trim()||!message.value.trim()||!/^\S+@[^\s@]+\.[^\s@]+$/.test(email.value.trim()))return show('お名前、ご相談内容、メールアドレスをご確認ください。')
 payload={type:topic.value==='取材・メディア'?'media':'general',source:'hp-form',name:who.value.trim(),email:email.value.trim(),message:'【'+topic.value+'】\n'+message.value.trim()}
 box.querySelector('p').textContent=[payload.name,payload.email,payload.message].join('\n')
 send.textContent=preview?'体験を終える（送信なし）':'送信する'
 box.showModal()
}
edit.onclick=()=>box.close()
send.onclick=async()=>{
 if(busy)return
 box.close()
 if(preview)return show('プレビューの確認が完了しました。外部送信は行っていません。')
 busy=btn.disabled=true;send.disabled=true
 const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),45000)
 try{
  show('送信中です。画面を閉じずにお待ちください。')
  const response=await fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload),signal:controller.signal})
  if(!response.ok||(await response.json()).success!==true)throw Error()
  form.reset();payload=null;show('送信が完了しました。お問い合わせありがとうございます。')
  document.dispatchEvent(new Event('sp-contact'))
 }catch{show('送信完了を確認できませんでした。内容は残っています。重複送信にご注意のうえ、下のメール窓口もご利用ください。')}
 finally{clearTimeout(timer);busy=btn.disabled=send.disabled=false}
}
})()
