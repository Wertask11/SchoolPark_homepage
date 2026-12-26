// Run from repository root with node docs/check-homepage.mjs. Never sends a request.
import {readFileSync as read} from 'node:fs'
import assert from 'node:assert/strict'
import vm from 'node:vm'
const src=file=>read(file,'utf8')
const home=src('index.html'),desk=src('inquiry/index.html'),note=src('inquiry/note.html'),project=src('business-project.html')
assert(!desk.includes('spNotebook')&&!note.includes('spDesk'))
assert(!src('business-inquiry.html').includes('id="materials"'))
assert(home.includes('探究の窓口</h3>')&&home.includes('探究の提供とWIL</h3>'))
assert(!src('home.css').includes(',main>:not(#materials)'))
const lessons=[...project.matchAll(/<article class="lesson" data-cat="(.*?)"/g)]
const links=[...home.matchAll(/data-cat="(.*?)" data-min="(.*?)" href="business-project.html\?lesson=(\d+)#materials"/g)]
assert.equal(lessons.length,20)
assert.equal(links.length,20)
for(const cat of ['School','Park','Society','WIL'])assert.equal(lessons.filter(m=>m[1]===cat).length,5)
links.forEach(([,cat,min,num],i)=>{assert.equal(Number(num),i+1);assert.equal(lessons[i][1],cat);assert.equal(min,cat==='WIL'?'45':'10')})
const v=JSON.parse(src('vercel.json'))
for(const r of v.redirects.filter(r=>r.statusCode===307)){
 const [file,id]=r.destination.substring(1).split('#')
 assert(src(file).includes(id?'id="'+id+'"':'<main'))
 assert(!src('sitemap.xml').includes(r.source+'</loc>'))
}
assert(v.rewrites.some(r=>r.source==='/api/contact'&&r.destination==='https://emu-realtime.onrender.com/api/contact'))
assert(v.rewrites.some(r=>r.source==='/api/billing/features'))
assert(src('contact.html').includes('defer src="contact-form.js"'))
for(const scenario of ['preview','success','failure','bad-body','offline']){
 const calls=[],status={focus(){}},send={},box={close(){},showModal(){},querySelector:()=>({}),querySelectorAll:()=>[{},send]}
 const form={elements:{topic:{add(){},value:'探究の提供とWIL'},who:{value:'Demo'},email:{value:'demo@example.com'},message:{value:'test'}},reset(){this.done=true},querySelector:q=>q==='button'?{}:status}
 const preview=scenario==='preview'
 vm.runInNewContext(src('contact-form.js'),{document:{querySelector:q=>q==='.draft'?form:box,querySelectorAll:()=>[],getElementById:()=>({}),dispatchEvent(){}},location:{hostname:preview?'localhost':'school-park-homepage.vercel.app'},setTimeout,clearTimeout,Event,AbortController,Option:class{},addEventListener(){},fetch:async(url,d)=>{calls.push({url,...JSON.parse(d.body)});if(scenario==='offline')throw Error();return {ok:scenario!=='failure',json:async()=>({success:scenario!=='bad-body'})}}})
 form.onsubmit({preventDefault(){}})
 await Promise.all([send.onclick(),send.onclick()])
 assert.equal(calls.length,preview?0:1)
 if(!preview){assert.equal(calls[0].source,'hp-form');assert.equal(calls[0].url,'/api/contact')}
 assert.equal(Boolean(form.done),scenario==='success')
}
console.log('PASS: separate stores, print scope, 20 worksheets, redirects, API config, 5 submission scenarios')
