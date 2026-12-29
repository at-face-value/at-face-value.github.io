// Dependency-free Chromium smoke test of the built site. Uses one disposable browser profile.
// Run after python build.py build --out _site.
// node tests/browser_check.mjs [--screenshots DIRECTORY] [--base-url https://at-face-value.github.io/] [--expect-taxonomy]
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {createServer} from "node:http";
import {existsSync, readFileSync, mkdirSync, mkdtempSync, rmSync, writeFileSync, statSync} from "node:fs";
import {tmpdir} from "node:os";
import {resolve, join, extname, sep} from "node:path";
import {once} from "node:events";
import {fileURLToPath} from "node:url";
const root=resolve(fileURLToPath(new URL("../_site/",import.meta.url)));
const screenshotArg=process.argv.indexOf("--screenshots");
const screenshots=screenshotArg>=0?resolve(process.argv[screenshotArg+1]):null;
const baseArg=process.argv.indexOf("--base-url");
const liveBase=baseArg>=0?process.argv[baseArg+1]:null;
if(baseArg>=0) assert.equal(liveBase,"https://at-face-value.github.io/","Specify the exact public origin");
if(screenshots) mkdirSync(screenshots,{recursive:true});
const candidates=[process.env.CHROME_PATH,
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "/usr/bin/google-chrome","/usr/bin/chromium","/usr/bin/chromium-browser"].filter(Boolean);
const chrome=candidates.find(existsSync);
assert(chrome,"No supported Chromium browser found");
if(!liveBase) assert(existsSync(join(root,".generated-afv")),"Build _site first");
const mime={".html":"text/html; charset=utf-8",".css":"text/css",".js":"application/javascript",".svg":"image/svg+xml",".pdf":"application/pdf",".xml":"application/xml",".json":"application/json"};
const server=createServer((req,res)=>{
  try {
    let file=resolve(root,"."+decodeURIComponent(new URL(req.url,"http://localhost").pathname));
    if(file!==root&&!file.startsWith(root+sep)) {res.writeHead(403).end();return;}
    if(statSync(file).isDirectory()) file=join(file,"index.html");
    const bytes=readFileSync(file);
    res.writeHead(200,{"Content-Type":mime[extname(file)]||"application/octet-stream","Content-Length":bytes.length});
    res.end(bytes);
  }catch{res.writeHead(404).end("Not found");}
});
if(!liveBase){
  server.listen(0,"127.0.0.1");
  await once(server,"listening");
}
const base=liveBase || "http://127.0.0.1:"+server.address().port+"/";
const profile=mkdtempSync(join(tmpdir(),"afv-browser-"));
const browser=spawn(chrome,["--headless=new","--disable-gpu","--no-first-run","--no-default-browser-check","--remote-debugging-port=0","--remote-debugging-address=127.0.0.1","--user-data-dir="+profile,...(!liveBase&&!screenshots?["--disable-background-networking","--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"]:[]),...(process.env.CI&&process.platform!=="win32"?["--no-sandbox"]:[]),"about:blank"],{stdio:"ignore",windowsHide:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let socket, next=0;
const pending=new Map();
let checks=0;
try {
  const active=join(profile,"DevToolsActivePort");
  for(let i=0;!existsSync(active)&&i<100;i++) await sleep(100);
  assert(existsSync(active),"Browser debugging port not established");
  const port=readFileSync(active,"utf8").split(/\r?\n/)[0];
  const targets=await (await fetch("http://127.0.0.1:"+port+"/json/list")).json();
  socket=new WebSocket(targets.find(t=>t.type==="page").webSocketDebuggerUrl);
  await new Promise((ok,fail)=>{socket.addEventListener("open",ok,{once:true});socket.addEventListener("error",fail,{once:true});});
  socket.addEventListener("message",event=>{
    const m=JSON.parse(event.data);
    if(m.id&&pending.has(m.id)){
      const p=pending.get(m.id);pending.delete(m.id);clearTimeout(p.timer);
      m.error?p.reject(Error(m.error.message)):p.resolve(m.result);
    }
  });
  const cdp=(method,params={})=>new Promise((resolve,reject)=>{
    const id=++next;
    const timer=setTimeout(()=>{pending.delete(id);reject(Error("CDP timeout: "+method));},15000);
    pending.set(id,{resolve,reject,timer});socket.send(JSON.stringify({id,method,params}));
  });
  const js=async expression=>{
    const r=await cdp("Runtime.evaluate",{expression,returnByValue:true,awaitPromise:true});
    if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
    return r.result.value;
  };
  await cdp("Page.enable");
  const go=async url=>{
    const reply=await cdp("Page.navigate",{url});
    assert(!reply.errorText,reply.errorText);
    for(let i=0;i<150;i++){
      if(await js("location.href === "+JSON.stringify(url)+" && document.readyState === 'complete'"))return;
      await sleep(100);
    }
    throw Error("Load timeout: "+url);
  };
  const viewport=async(width,height=920)=>cdp("Emulation.setDeviceMetricsOverride",{width,height,deviceScaleFactor:1,mobile:false});
  const scheme=async value=>cdp("Emulation.setEmulatedMedia",{features:[{name:"prefers-color-scheme",value}]});
  const snapshot=async name=>{
    if(!screenshots)return;
    const r=await cdp("Page.captureScreenshot",{format:"png",captureBeyondViewport:false});
    writeFileSync(join(screenshots,name+".png"),Buffer.from(r.data,"base64"));
  };
  const choose=async value=>js("(()=>{const s=document.getElementById('theme-select');s.value="+JSON.stringify(value)+";s.dispatchEvent(new Event('change',{bubbles:true}));return s.value;})()");
  const checkPage=async(width,mode,path)=>{
    const result=await js("(()=>{const r=document.documentElement;const s=getComputedStyle(r);return {width:innerWidth,scrollWidth:r.scrollWidth,scheme:s.colorScheme,background:getComputedStyle(document.body).backgroundColor,icon:!!document.querySelector('link[rel=icon]'),main:!!document.querySelector('main#main'),h1:document.querySelectorAll('h1').length,theme:!document.getElementById('appearance-control').hidden}})()");
    assert(result.width===width,JSON.stringify(result));
    assert(result.scrollWidth<=width,path+" "+width+"px overflow "+JSON.stringify(result));
    assert(result.scheme===mode,path+" scheme "+JSON.stringify(result));
    assert(result.icon&&result.main&&result.h1===1&&result.theme,path+" invalid page structure "+JSON.stringify(result));
    checks++;
  };
  const pages=["","records.html","technical-notes.html","technical-reports/","methodology.html","about.html","records/AFV-2026-001/","records/AFV-2026-001/v1.html","records/AFV-2026-001/v1/"];
  await viewport(1280);
  await go(base);
  await js("localStorage.removeItem('afv-appearance')");
  await choose("system");
  for(const path of pages){
    await go(base+path);
    for(const mode of ["light","dark"]){
      await scheme(mode);
      for(const width of [320,390,768,1280]){
        await viewport(width);
        await checkPage(width,mode,path);
        if(screenshots && width===1280 && path==="") await snapshot("home-"+mode);
        if(screenshots && width===390 && mode==="dark" && path==="records.html") await snapshot("records-mobile-dark");
        if(screenshots && width===1280 && mode==="light" && path==="records/AFV-2026-001/") await snapshot("record-desktop-light");
        if(screenshots && width===1280 && mode==="light" && path==="records/AFV-2026-001/v1/") await snapshot("report-desktop-light");
        if(screenshots && width===390 && mode==="dark" && path==="records/AFV-2026-001/v1/") await snapshot("report-mobile-dark");
      }
    }
    console.log("Responsive light/dark passed: "+(path||"home"));
  }
  await scheme("light");
  await choose("dark");
  assert.equal(await js("getComputedStyle(document.documentElement).colorScheme"),"dark");
  await go(base+"records.html");
  assert.equal(await js("getComputedStyle(document.documentElement).colorScheme"),"dark");
  assert.equal(await js("document.getElementById('theme-select').value"),"dark");
  await scheme("dark");
  await choose("light");
  assert.equal(await js("getComputedStyle(document.documentElement).colorScheme"),"light");
  await choose("system");
  assert.equal(await js("getComputedStyle(document.documentElement).colorScheme"),"dark");
  const searchTest=await js("(()=>{const s=document.getElementById('record-search'),o=document.getElementById('record-outcome');const items=[...document.querySelectorAll('article.record')];const visible=()=>items.filter(x=>!x.hidden);const set=q=>{s.value=q;s.dispatchEvent(new Event('input',{bubbles:true}))};set('10.1027/0227-5910/a000362');const doi=visible().length===1&&visible()[0].textContent.includes('AFV-2026-001');set('MATES');const title=visible().some(x=>x.textContent.includes('AFV-2026-001'));set('zz-no-match-afv-xxxxxxxx');const empty=visible().length===0&&!document.getElementById('no-results').hidden;document.getElementById('clear-filters').click();const clear=visible().length===items.length&&s.value==='';o.value='methodological_sensitivity';o.dispatchEvent(new Event('change',{bubbles:true}));const outcome=visible().length>0&&visible().every(x=>x.dataset.outcome===o.value);document.getElementById('clear-filters').click();return {doi,title,empty,clear,outcome,count:items.length}})()");
  assert(searchTest.doi&&searchTest.title&&searchTest.empty&&searchTest.clear&&searchTest.outcome,JSON.stringify(searchTest));
  console.log("Search by DOI, text, empty state, clear and outcome filter passed: "+searchTest.count+" records");
  await viewport(390);
  const visibleIds=()=>js("[...document.querySelectorAll('article.record:not([hidden]) .eyebrow')].map(h=>h.textContent.split(' ')[0]).sort()");
  const searchFor=async query=>js(`(() => {
    const search=document.getElementById('record-search');
    search.value=${JSON.stringify(query)};
    search.dispatchEvent(new Event('input',{bubbles:true}));
  })()`);
  for(const [doi,ids] of [
    ["10.1186/s12913-026-14551-w",["AFV-2026-092","AFV-2026-108","AFV-2026-202"]],
    ["10.3390/curroncol33040220",["AFV-2026-081","AFV-2026-109"]],
    ["10.36740/WLek202404123",["AFV-2026-138","AFV-2026-194"]]
  ]){
    for(const prefix of ["","https://doi.org/","doi: ","DOI:","http://dx.doi.org/"]){
      await searchFor(prefix+doi);
      assert.deepEqual(await visibleIds(),ids,prefix+doi);
    }
  }
  await searchFor("AFV-2026-138");
  assert.deepEqual(await visibleIds(),["AFV-2026-138"]);
  await searchFor("RR1036");
  assert.deepEqual(await visibleIds(),["AFV-2026-121","AFV-2026-169"]);
  await go(base);
  const panel=await js("document.querySelector('.causal-panel a')?.textContent");
  if(panel) {
    const total=Number(panel.match(/[0-9]+/)[0]);
    await go(await js("document.querySelector('.causal-panel a').href"));
    assert(await js("document.querySelector('#record-causal').checked"));
    assert.equal(await js("document.querySelectorAll('article.record:not([hidden])').length"),total);
    assert.equal(await js("document.querySelectorAll('article.record:not([hidden]) .causal-badge').length"),total);
    await js("document.querySelector('#clear-filters').click()");
    assert.equal(await js("location.search"),"");
    assert.equal(await js("document.querySelectorAll('article.record:not([hidden])').length"),searchTest.count);
    await js("document.querySelector('#record-causal').click()");
    assert.equal(await js("location.search"),"?causal=1");
    await go(await js("document.querySelector('article.record:not([hidden]) .causal-badge').href"));
    assert(await js("location.hash==='#causal-attribution' && !!document.getElementById('causal-attribution')"));
    console.log("Causal attribution link, filter, reset and badge passed for "+total+" records");
  }
  const bookmarked=base+"records.html?q=MATES&outcome=methodological_sensitivity#main";
  await go(bookmarked);
  assert.equal(await js("document.getElementById('record-search').value"),"MATES");
  assert.equal(await js("document.getElementById('record-outcome').value"),"methodological_sensitivity");
  // Substring search also matches "estimates" in the sensitivity records.
  assert.deepEqual((await visibleIds()).sort(),["AFV-2026-001","AFV-2026-117","AFV-2026-407","AFV-2026-427"]);
  await js("document.getElementById('clear-filters').focus()");
  await cdp("Input.dispatchKeyEvent",{type:"rawKeyDown",key:" ",code:"Space",windowsVirtualKeyCode:32});
  await cdp("Input.dispatchKeyEvent",{type:"keyUp",key:" ",code:"Space",windowsVirtualKeyCode:32});
  assert.equal(await js("document.activeElement.id"),"record-search");
  assert.equal(await js("location.href"),base+"records.html#main");
  assert.equal((await visibleIds()).length,searchTest.count);

  const hasFacets=await js("!!document.querySelector('fieldset[data-facet]')");
  const hasWorks=await js("!!document.querySelector('a[href=\"works/index.html\"]')");
  if(process.argv.includes("--expect-taxonomy")) assert(hasFacets,"The published taxonomy controls are missing");
  if(hasFacets){
    const assertPanel=(shown, expected, excluded)=> {
      for(const id of expected.split(" ")) assert(shown.includes("AFV-2026-"+id),"Expected panel record "+id);
      for(const id of excluded.split(" ")) assert(!shown.includes("AFV-2026-"+id),"Excluded panel record "+id);
    };
    await go(base+"records.html?topic=oncology");
    const oncology=await visibleIds();
    assertPanel(oncology,"023 034 047 105 160 161 162 081 109 027 104 106 155 156 158","095 145 086");
    for(const term of ["cancer","oncology"]){
      await go(base+`records.html?q=${term}&literal=1`);
      assert.equal(await js("document.getElementById('include-topic-matches').checked"),false);
      const literal=await visibleIds();
      assert(literal.length>0);
      await go(base+`records.html?q=${term}`);
      const expanded=await visibleIds();
      assert(literal.every(id=>expanded.includes(id)) && expanded.length>literal.length);
      assert(oncology.every(id=>expanded.includes(id)));
      assert(await js("document.getElementById('filter-status').textContent.includes('added by topic match')"));
      await js("document.getElementById('include-topic-matches').click()");
      assert.deepEqual(await visibleIds(),literal);
      assert.equal(await js("new URLSearchParams(location.search).get('literal')"),"1");
    }
    await go(base+"records.html?topic=oncology&mechanism=uncertainty");
    assertPanel(await visibleIds(),"032 109 158","095 145 086");
    assert(await js(`[...document.querySelectorAll("article.record:not([hidden])")].every(record=>
      record.dataset.topic.split(" ").includes("oncology") && record.dataset.mechanism.split(" ").includes("uncertainty"))`));
    await js(`(() => {
      const option=document.querySelector("fieldset[data-facet=topic] input[value=respiratory]");
      option.closest("details").open=true;
      option.focus();
    })()`);
    await cdp("Input.dispatchKeyEvent",{type:"rawKeyDown",key:" ",code:"Space",windowsVirtualKeyCode:32});
    await cdp("Input.dispatchKeyEvent",{type:"keyUp",key:" ",code:"Space",windowsVirtualKeyCode:32});
    assert.deepEqual(await js("new URLSearchParams(location.search).getAll('topic')"),["oncology","respiratory"]);
    assert(await js(`[...document.querySelectorAll("article.record:not([hidden])")].every(record=>
      record.dataset.topic.split(" ").some(topic=>["oncology","respiratory"].includes(topic))
      && record.dataset.mechanism.split(" ").includes("uncertainty"))`));
    await go(base+"records.html?q=RR1036&evaluation=cba");
    assert((await visibleIds()).includes("AFV-2026-121"));
    await go(base+"records.html?evaluation=cba&mechanism=report");
    const agencyCases=await visibleIds();
    assertPanel(agencyCases,"063 170 188 223 224 051 169 235 045 049 072 131 177 189 236","057 066 118 185 239");
    await go(base+"records.html?q=QALY&mechanism=uncertainty");
    assert((await visibleIds()).length>0);
    await go(base+"records.html?evaluation=cua&context=probabilistic");
    assertPanel(await visibleIds(),"086 091 145 150 092 109 113 158","079 099 146 161 191 241");
    await go(base+"records.html?topic=unsupported&context=unsupported");
    assert.equal((await visibleIds()).length,searchTest.count);
    await go(base+"records.html?q=zz-no-match-afv-xxxxxxxx&topic=oncology");
    assert.equal((await visibleIds()).length,0);
    assert(await js("!document.getElementById('no-results').hidden && document.querySelector('input[name=topic][value=oncology]').checked"));
    await js("document.getElementById('clear-filters').click()");
    assert.equal(await js("location.href"),base+"records.html");
    assert.equal(await js("document.querySelectorAll('fieldset[data-facet] input:checked').length"),0);
    assert.equal((await visibleIds()).length,searchTest.count);
    await checkPage(390,"dark","records.html");
  }
  if(hasWorks){
    await go(base+"works/?q=10.1186%2Fs12913-026-14551-w");
    const workLink=await js("document.querySelector('article.record:not([hidden]) h2 a').href");
    assert(workLink.startsWith(base+"works/"));
    assert.equal(await js("document.querySelectorAll('article.record:not([hidden])').length"),1);
    await go(workLink);
    const relatives=await js("[...document.querySelectorAll('main section:first-of-type li > a')].map(link=>link.getAttribute('href'))");
    for(const id of ["092","108","202"]) assert(relatives.includes("../../records/AFV-2026-"+id+"/v1.html"));
    await checkPage(390,"dark","shared COPD work");
  }
  await go(base+"updates/");
  assert(await js(`["records/AFV-2026-001/v2.html","records/AFV-2026-001/v1/index.html",
    "records/AFV-2026-088/v2.html","records/AFV-2026-088/v2/index.html"].every(path=>
    document.querySelector('main a[href="../'+path+'"]'))`));
  const data=await js(`(async()=>{
    const response=await fetch("/data/discovery.json");
    if(!response.ok) throw Error("Discovery data returned HTTP "+response.status);
    return await response.json();
  })()`);
  assert.equal(data.schema_version,1);
  assert.equal(Boolean(data.taxonomy),hasFacets);
  assert.equal(data.case_versions["AFV-2026-001/v2"].report_path,"records/AFV-2026-001/v1/");
  assert.equal(data.case_versions["AFV-2026-088/v2"].report_path,"records/AFV-2026-088/v2/");
  if(hasFacets){
    for(const id of ["AFV-2026-001","AFV-2026-088"]){
      assert.deepEqual(data.taxonomy.cases[id+"/v1"],data.taxonomy.cases[id+"/v2"]);
    }
    assert.equal(data.sources.cases["AFV-2026-001/v1"][1].locator,"Tables 7–8");
    assert.equal(data.sources.cases["AFV-2026-088/v1"][0].locator,"Table 3, deterministic scenario CS5");
    await go(base+"records/AFV-2026-088/v1.html");
    assert(await js("Boolean(document.getElementById('classifications'))"));
  }

  if(data.case_versions["AFV-2026-317/v2"]){
    await go(base+"records/AFV-2026-317/v2.html");
    assert(await js(`(() => {
      const section=document.querySelector('section[aria-labelledby="causal-attribution"]');
      return section?.querySelector("h2").textContent==="Causal attribution" &&
        ["£1,400,000","£1,165,834","£338,800","1.15","0.47","24.2%"].every(value=>section.textContent.includes(value));
    })()`));
    await checkPage(390,"dark","Bonymaen v2 record");
    if(screenshots){
      await js("document.getElementById('causal-attribution').scrollIntoView()");
      await snapshot("bonymaen-mobile-dark");
    }
    await go(base+"records/AFV-2026-317/v1.html");
    assert(await js("!document.getElementById('causal-attribution')"));
    await go(base+"records/AFV-2026-317/v2/");
    assert(await js("document.querySelector('meta[name=citation_pdf_url]').content.endsWith('/AFV-2026-317/v2/technical_note.pdf')"));
  }

  const reportPaths=["records/AFV-2026-001/v1/","records/AFV-2026-088/v1/","records/AFV-2026-088/v2/"];
  const reports=[];
  await cdp("Emulation.setFocusEmulationEnabled",{enabled:true});
  await cdp("Browser.grantPermissions",{origin:new URL(base).origin,permissions:["clipboardReadWrite","clipboardSanitizedWrite"]});
  for(const path of reportPaths){
    await go(base+path);
    const info=await js(`({
      title: document.getElementById("report-title").textContent,
      canonical: document.querySelector("link[rel=canonical]").href,
      text: document.getElementById("report-citation").value,
      bibtex: document.getElementById("report-bibtex").value
    })`);
    assert(info.text.includes(info.canonical) && info.bibtex.includes(info.canonical));
    reports.push(info);
    for(const id of ["report-citation","report-bibtex"]){
      if(id==="report-bibtex") await js("document.querySelector('.report-bibtex').open=true");
      const click=await cdp("Runtime.evaluate",{expression:`document.querySelector('[data-copy="${id}"]').click()`,userGesture:true});
      assert(!click.exceptionDetails,JSON.stringify(click.exceptionDetails));
      for(let i=0;i<30;i++){
        if(await js(`document.querySelector('[data-copy="${id}"]').nextElementSibling.textContent`)) break;
        await sleep(100);
      }
      const copied=await js("navigator.clipboard.readText()");
      assert.equal(copied.replace(/\r\n/g,"\n"),id==="report-citation"?info.text:info.bibtex);
    }
    await checkPage(390,"dark",path);
  }
  assert.notEqual(reports[1].bibtex,reports[2].bibtex);
  await js(`Object.defineProperty(navigator.clipboard,"writeText",{value:()=>Promise.reject(new Error("Clipboard denied"))});
    document.querySelector('[data-copy="report-bibtex"]').click()`);
  assert(await js(`(() => {
    const text=document.getElementById("report-bibtex");
    return document.activeElement===text && text.selectionStart===0 && text.selectionEnd===text.value.length
      && document.querySelector('[data-copy="report-bibtex"]').nextElementSibling.textContent.includes("Copy the selected text manually");
  })()`));
  await cdp("Emulation.setFocusEmulationEnabled",{enabled:false});

  await go(base+"technical-reports/");
  const currentReportLink=await js(`(() => {
    const cards=document.querySelectorAll('[data-report-family="AFV-2026-088"]');
    return cards.length===1 ? cards[0].querySelector("h2 a").href : null;
  })()`);
  assert.equal(currentReportLink,base+reportPaths[2]+"index.html");
  await go(currentReportLink);
  const historicLink=await js(`[...document.querySelectorAll("#report-editions a")]
    .find(link=>link.textContent.startsWith(${JSON.stringify(reports[1].title)}))?.href`);
  assert.equal(historicLink,base+reportPaths[1]+"index.html");
  await go(historicLink);
  assert.equal(await js("document.querySelector('.history-notice strong').textContent"),"Superseded report edition.");
  assert.equal(await js("document.querySelector('.history-notice a').href"),base+reportPaths[2]+"index.html");

  for(const cluster of [["081","109"],["092","108","202"],["121","169"],["138","194"]]){
    for(const id of cluster){
      await go(base+"records/AFV-2026-"+id+"/");
      assert.deepEqual(await js(`[...document.querySelectorAll("#related-records ~ ul li a")]
        .map(link=>link.href.split("/").at(-2).slice(-3)).sort()`),cluster.filter(other=>other!==id).sort());
      assert(await js('[...document.querySelectorAll("#related-records ~ ul li .small")].every(locator=>locator.textContent.trim())'));
    }
  }
  await cdp("Emulation.setScriptExecutionDisabled",{value:true});
  await go(bookmarked);
  assert.equal((await visibleIds()).length,searchTest.count);
  assert(await js("document.getElementById('record-filters').hidden"));
  if(hasFacets){
    await go(base+"discovery/#topic-oncology");
    assert(await js(`(() => {
      const topic=document.getElementById("topic-oncology");
      topic.querySelector("summary").click();
      return topic.open && !!topic.querySelector('a[href="../records/AFV-2026-109/v1.html"]');
    })()`));
  }
  await go(historicLink);
  assert(await js("document.getElementById('report-citation').readOnly && document.getElementById('report-bibtex').readOnly && document.querySelector('[data-copy]').hidden"));
  await go(base+"records/AFV-2026-001/");
  assert(await js("!document.getElementById('plain-replies').hidden && !!document.querySelector('.register-actions a[href*=\"verify.html\"]')"));
  await cdp("Emulation.setScriptExecutionDisabled",{value:false});
  console.log("DOI forms, bookmarked filters, keyboard reset, edition citations, superseded title, reciprocal links, updates and no-script access passed");
  if(hasFacets) console.log("Topic aliases, literal mode, facet combinations, agency CBA, QALY uncertainty and static classifications passed");
  if(hasWorks) console.log("Audited-source search and exact-version work links passed");
  await go(base+"records/AFV-2026-001/");
  assert(await js("document.getElementById('correspondence').nextElementSibling.textContent.includes('An author acknowledged the concern') && document.querySelector('.versions').textContent.includes('Original assessment.') && !document.querySelector('.history-notice')"));
  assert.deepEqual(await js("[...document.querySelectorAll('.record-actions a')].slice(1).map(a=>a.textContent)"),["Sources","Downloads","Right of reply"]);
  assert.deepEqual(await js("[...document.querySelectorAll('.record-section h2')].map(h=>h.id).filter(id=>['sources','materials','author-response','versions'].includes(id))"),["sources","materials","author-response","versions"]);
  await go(base+"records/AFV-2026-001/v1.html");
  assert(await js("!!document.querySelector('.history-notice') && document.querySelector('.history-notice a').getAttribute('href')==='index.html'"));
  for(const mode of ["light","dark"]){
    await scheme(mode);
    await choose("system");
    const contrast=await js("(()=>{const s=getComputedStyle(document.documentElement),hex=v=>{let x=v.trim().replace('#','');if(x.length===3)x=x.split('').map(c=>c+c).join('');return [0,2,4].map(i=>parseInt(x.slice(i,i+2),16)/255)},lum=v=>hex(v).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0),ratio=(a,b)=>{const l=[lum(s.getPropertyValue(a)),lum(s.getPropertyValue(b))].sort((x,y)=>y-x);return (l[0]+.05)/(l[1]+.05)};return [['--ink','--paper'],['--muted','--paper'],['--muted','--surface'],['--accent','--paper'],['--accent','--wash'],['--action-ink','--accent'],['--action-ink','--accent-hover']].map(p=>[...p,ratio(...p)])})()");
    assert(contrast.every(x=>x[2]>=4.5),mode+" contrast "+JSON.stringify(contrast));
    console.log(mode+" text contrast minimum: "+Math.min(...contrast.map(x=>x[2])).toFixed(2)+":1");
  }
  console.log(checks+" viewport/theme/page combinations passed; theme persistence, filters and version history passed.");
  // Capture the actual benchmark homepage in the same disposable browser, if requested.
  if(screenshots){await viewport(1280);await scheme("light");await go("https://as-stated.github.io/");await snapshot("as-stated-benchmark-light");}
  await cdp("Browser.close").catch(()=>{});
}finally{
  if(socket)socket.close();
  if(browser.exitCode===null){browser.kill();await Promise.race([once(browser,"exit").catch(()=>{}),sleep(1500)]);}
  if(server.listening){
    server.close();
    server.closeAllConnections();
  }
  try {
    rmSync(profile,{recursive:true,force:true,maxRetries:6,retryDelay:400});
  } catch(error) {
    // Windows can retain an antivirus/Chromium handle after shutdown.
    // Preserve assertion failures; distinguish a locked disposable profile
    // from failure of a site test.
    if(process.platform!=="win32" || !["EPERM","EBUSY"].includes(error.code)) throw error;
    console.warn("Disposable browser profile cleanup deferred: "+profile);
  }
}
