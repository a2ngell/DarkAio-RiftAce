(() => {
  const byId = id => document.getElementById(id)
  const {champions, releases, images, status, states} = JSON.parse(byId('data').textContent)
  const names = {...champions, Awareness:'Awareness', General:'General'}
  const kinds = ['Updated','Added','Fixed','Known issue']
  const entriesOf = r => r.changes.map(([id, kind, text]) => ({
    id, kind, text, date:new Date(r.date+'T00:00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}), version:id==='Awareness' ? r.awareness : r.champion
  }))
  const all = releases.flatMap(entriesOf)
  const esc = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
  const norm = s => s.toLowerCase().replace(/[’'\s]/g,'')
  const history = id => all.filter(c => c.id===id)
  const items = Object.keys(champions).sort((a,b) => {
    const idx = id => all.findIndex(c => c.id===id)
    return (idx(a)<0?1e6:idx(a))-(idx(b)<0?1e6:idx(b))
  })
  const row = (c, link=false) => '<div class="row"><span class="kind k'+kinds.indexOf(c.kind)+'">'+esc(c.kind)+'</span>' +
      (link ? '<a href="#'+(c.id==='Awareness'?'hud':c.id==='General'?'top':'c-'+c.id)+'">'+esc(names[c.id])+' ↗</a>' : '') +
      '<span class="stamp">v'+c.version+' · '+c.date+'</span><p>'+esc(c.text)+'</p></div>'
  let filter='', selected=items[0]
  const picker=byId('status')
  for(const key of Object.keys(states)) {
    const count=items.filter(id=>status[id].state===key).length
    if(count) picker.add(new Option(key+' ('+count+')',key))
  }
  picker.onchange=()=>{refresh();byId('list').scrollTop=0}
  const tone=id=>({'Not playable':'blocked','Not recommended':'pending',Preview:'preview',Ready:'ready'})[status[id].state]
  function refresh() {
    const query=norm(byId('search').value)
    const visible=items.filter(id => (!picker.value || status[id].state===picker.value) && norm(names[id]).includes(query) && (!filter || history(id).some(c=>c.kind===filter)))
    if(!visible.includes(selected)) selected=visible[0]
    byId('count').textContent = visible.length+' / '+items.length
    byId('roles').innerHTML=['',...kinds].map(k=>'<button aria-pressed="'+(filter===k)+'" data-type="'+k+'">'+(k||'All')+'</button>').join('')
    byId('list').innerHTML=visible.map(id=>{
      const {completion,state}=status[id]
      return '<button aria-pressed="'+(id===selected)+'" data-id="'+id+'"><img src="'+images[id].icon+'" alt=""><div class="meta '+tone(id)+'"><b>'+esc(names[id])+'</b><small>'+state+'</small><div class="meter"><progress max="100" value="'+completion+'"></progress>'+completion+'%</div></div></button>'
    }).join('') || '<p>No matches. Try a different name or filter.</p>'
    detail()
  }
  function detail(){
    const id=selected
    byId('detail').hidden=!id
    if(!id) return
    const entries=history(id).filter(c=>!filter||c.kind===filter)
    byId('detail').innerHTML='<div class="art"><div><div class="info"><span class="'+tone(id)+'">'+status[id].state+'</span> '+status[id].completion+'% complete</div><h3>'+
        esc(names[id])+'</h3></div></div><div class="body"><div class="statusMsg '+tone(id)+'">'+states[status[id].state][1]+'</div>'+(entries.map(c=>row(c)).join('')||'<p>No individual patch notes yet. Check back after the next review.</p>')+'</div>'
    document.querySelector('.art').style.backgroundImage='linear-gradient(transparent 25%, #101012 100%),url("'+images[id].art+'")'
    for(const b of byId('list').querySelectorAll('button')) b.setAttribute('aria-pressed',String(b.dataset.id===id))
  }
  byId('roles').onclick=e=>{if(e.target.tagName==='BUTTON'){filter=e.target.dataset.type; refresh();byId('list').scrollTop=0;byId('roles').querySelector('[aria-pressed=true]').focus({preventScroll:true})}}
  byId('search').oninput=()=>{refresh();byId('list').scrollTop=0}
  byId('list').onclick=e=>{
    const b=e.target.closest('button'); if(!b)return
    selected=b.dataset.id;detail()
    window.history.replaceState(null,'','#c-'+selected)
    if(innerWidth<=760) byId('detail').scrollIntoView({block:'nearest'})
  }
  byId('awLog').innerHTML=history('Awareness').map(c=>row(c)).join('')
  byId('updates').innerHTML=releases.map((r,i)=>'<details '+(i?'':'open')+'><summary>v'+r.champion+'　·　'+r.changes.length+' changes <span class="stamp">'+new Date(r.date+'T00:00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})+'</span></summary>'+entriesOf(r).map(c=>row(c,true)).join('')+'</details>').join('')
  function jump(){
    const id=location.hash.slice(3)
    if(!location.hash.startsWith('#c-') || !items.includes(id))return
    selected=id;picker.value='';filter='';byId('search').value='';refresh()
    byId('list').querySelector('[aria-pressed=true]').scrollIntoView({block:'nearest'})
    byId(innerWidth<=760?'detail':'roster').scrollIntoView()
  }
  refresh();jump();addEventListener('hashchange',jump)
})()
