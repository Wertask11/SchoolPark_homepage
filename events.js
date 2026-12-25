(()=>{
const log=event=>{try{window.dataLayer=window.dataLayer||[];window.dataLayer.push({event})}catch{}}
document.addEventListener('sp-contact',()=>log('contact_success'))
document.addEventListener('click',ev=>{
 const el=ev.target.closest('a,button')
 if(!el)return
 if(el.closest('.examples'))log('lesson_open')
 if(el.closest('.lesson'))log('print_requested')
 if(el.matches('a[href$=".pdf"]'))log('document_requested')
 if(el.matches('a[href^="contact.html"]'))log('contact_open')
})
if(location.hash==='#materials'&&location.pathname.endsWith('/business-inquiry.html'))location.replace('business-project.html'+location.search+'#materials')
})()
