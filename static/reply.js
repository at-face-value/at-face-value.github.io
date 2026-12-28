(() => {
 const root=document.getElementById('signed-replies');
 if(!root)return;
 const base='https://afv-author-replies.sergei-v-alexeev.workers.dev';
 const make=(tag,text)=>{const el=document.createElement(tag);el.textContent=text;return el};
 fetch(base+'/record?id='+encodeURIComponent(root.dataset.id),{credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(12000)})
 .then(res=>{if(!res.ok)throw Error();return res.json()})
 .then(data=>{
  if(data.work.id!==root.dataset.id)throw Error();
  for(const r of data.replies){
   const article=document.createElement('article');article.className='statement';
   const meta=make('p',r.name+' · '+r.created.slice(0,10)+' · ');meta.className='small';
   const link=make('a','Reply to Version '+r.version+(r.version<data.work.version?' (earlier version)':''));link.href='v'+Number(r.version)+'.html';meta.append(link);
   const text=make('p',r.body);text.className='verbatim';text.dir='auto';
   article.append(make('h3','Author reply'),meta,text);
   if(r.pdf){const download=make('a','Supporting PDF');download.href=base+'/file?id='+encodeURIComponent(r.id);download.rel='noreferrer';article.append(download)}
   root.append(article);
   window.prepareStatement?.(article);
  }
  if(data.ready&&data.work.available&&data.work.version===Number(root.dataset.version)){
   document.getElementById('direct-reply').hidden=false;
  }
 }).catch(()=>root.append(make('p','Signed replies could not be loaded. Please refresh later.')));
})();