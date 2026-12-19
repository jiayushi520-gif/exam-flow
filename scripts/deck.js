
async function makeDeck(){
let name=course(),group=list.slice(),all=rows()
if(!group.length)return alert('请先组题')
let SQL=await initSqlJs(),db=new SQL.Database(fflate.unzlibSync(Uint8Array.from(atob('EMPTY_DB'),s=>s.charCodeAt(0))))
try{
let get=s=>db.exec(s)[0].values
let [models,decks]=get('select models,decks from col')[0].map(JSON.parse)
let model=Object.values(models)[0],deck=Object.values(decks).find(d=>d.id!==1)
let hash=async s=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-1',new TextEncoder().encode(s))),x=>x.toString(16).padStart(2,'0')).join('')
let did=parseInt((await hash(name)).slice(0,12),16),now=Math.floor(Date.now()/1000)
deck.id=did;deck.name=name;model.did=did;model.id=1929876215;model.name='Exam Flow 整题双面'
db.run('delete from cards;delete from notes;vacuum')
db.run('update col set models=?,decks=?',[JSON.stringify({[model.id]:model}),JSON.stringify({1:decks[1],[did]:deck})])
let i=0,media={},files={}
for(let [q,a,num,,pics,imageId] of group){
let front=esc(q)
for(let src of pics||[]){
 let file=(await hash(src))+(src.startsWith('data:image/png')?'.png':'.jpg')
 let slot=Object.keys(media).length
 media[slot]=file
 files[slot]=Uint8Array.from(atob(src.split(',')[1]),c=>c.charCodeAt(0))
 front+='<br><img src="'+file+'">'
}
let guid=(await hash(JSON.stringify(imageId?[name,q,imageId]:[name,q]))).slice(0,16),nid=now*1000+i++
db.run('insert into notes values(?,?,?,?,?,?,?,?,?,?,?)',[nid,guid,model.id,now,-1,'',[front,esc(a)].join('\x1f'),q,parseInt((await hash(q)).slice(0,8),16),0,''])
db.run('insert into cards values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',[nid,nid,did,0,now,-1,0,0,i,0,0,0,0,0,0,0,0,''])
}
return fflate.zipSync({'collection.anki2':db.export(),...files,media:fflate.strToU8(JSON.stringify(media))})
}finally{db.close()}}
async function downloadDeck(btn){
btn.disabled=true
let msg=$('downloadmsg'),n=list.length
try{if(!n)return alert('请先组题')
msg.textContent='正在生成…'
save('整题背诵-'+n+'.apkg',await makeDeck())
msg.textContent='已请求下载 '+n+' 张卡。请打开 .apkg 文件，在 Anki 中确认导入。'}
catch(e){msg.textContent='生成失败，请用 Safari 或 Chrome 打开本文件重试。'+e.message}
finally{btn.disabled=false}}
