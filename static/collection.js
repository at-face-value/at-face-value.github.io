'use strict';
const get=id=>document.getElementById(id);
const all=JSON.parse(get('catalogue').textContent),size=20;
let current=0,items=[];
function norm(s){return s.toLowerCase().replace(/[^a-z0-9]/g,'');}
function el(tag,txt,cls=''){let e=document.createElement(tag);e.textContent=txt;e.className=cls;return e;}
function link(text,url){let a=el('a',text);a.href=url;return a;}
function render(){
 let year=get('year').value,q=norm(get('q').value),match=get('match').value;
 items=all.filter(r=>(!year||r.year===year)&&(!match||(r.comparison_links>0)===(match==='yes'))&&(!q||norm(r.id).includes(q)||norm(r.title).includes(q)));
 document.querySelectorAll('.byyear').forEach(b=>b.setAttribute('aria-pressed',String(year===b.dataset.year)));
 const mode=get('mode').value;
 if(mode==='distinct'){const seen=new Set();items=items.filter(r=>r.text_group&&!seen.has(r.text_group)&&seen.add(r.text_group));}
 if(mode==='shared')items=items.filter(r=>r.same_text_ids.includes(' | '));
 if(mode==='missing')items=items.filter(r=>!r.text_group);
 const start=current*size,end=Math.min(items.length,start+size);
 get('count').textContent=items.length?'Showing '+(start+1)+'–'+end+' of '+items.length+(mode==='distinct'?' distinct texts':' records'):'No matching records. Clear a filter or try another term.';
 get('rows').replaceChildren();
 for(let r of items.slice(start,end)){
  let row=el('div','','listing'),details=el('div',''),actions=el('div','','actions');
  details.append(el('h3',r.title),el('p',r.comparison_links?r.comparison_links+' candidate '+(r.comparison_links===1?'link':'links'):'No candidate match','small'));
  if(r.same_text_ids.includes(' | ')){
   const group=el('details','', 'related'),members=r.same_text_ids.split(' | ');
   group.append(el('summary',members.length+' entries share this text'));
   for(const key of members){const other=all.find(x=>x.id===key);group.append(link(key.replace('ukia/','UKIA '),other.source));}
   details.append(group);
  }
  actions.append(link('Register',r.source),r.access==='PDF unavailable'?el('span','PDF unavailable','small'):link('Official PDF',r.pdf));
  row.append(el('span',r.id.replace('ukia/','UKIA '),'small'),details,actions);get('rows').append(row);
 }
 get('prev').disabled=current===0;get('next').disabled=end>=items.length;
 get('save').disabled=!items.length;
 get('pages').textContent=items.length?'Page '+(current+1)+' of '+Math.ceil(items.length/size):'';
}
function update(){current=0;render();}
get('q').oninput=update;get('year').onchange=update;get('match').onchange=update;get('mode').onchange=update;
get('reset').onclick=()=>{for(let k of ['q','year','match','mode'])get(k).value='';update();get('q').focus();};
for(const b of document.querySelectorAll('.byyear'))b.onclick=()=>{get('year').value=get('year').value===b.dataset.year?'':b.dataset.year;update();};
for(const id of ['prev','next'])get(id).onclick=()=>{current+=id==='prev'?-1:1;render();get('browse').scrollIntoView();get('browse').tabIndex=-1;get('browse').focus();};
get('transfer').oninput=()=>{
 const v='£'+Number(get('transfer').value).toLocaleString('en-GB');
 get('gross').textContent=v;get('math').textContent=v+' saved less '+v+' in receipts forgone less £30,000 to implement = −£30,000';
};
get('save').onclick=()=>{
 const cell=v=>'"'+String(v).replace(/^[=+\-@]/,"'$&").replaceAll('"','""')+'"';
 const lines=[Object.keys(all[0]),...items.map(r=>Object.values(r))].map(arr=>arr.map(cell).join(',')).join('\r\n');
 let url=URL.createObjectURL(new Blob(['\ufeff'+lines],{type:'text/csv;charset=utf-8'}));
 let a=link('Save',url);a.download='UKIA-selection.csv';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);
};
render();
