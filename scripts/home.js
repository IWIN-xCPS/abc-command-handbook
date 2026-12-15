function homePage(){
 const topics=[
 ['读写电路','Read and write circuits',['read','read_verilog','write','print_stats'],'M3 7h7l2 3h10l-3 10H3z M3 7V4h7l2 3h7v3'],
 ['逻辑优化','Optimize logic',['strash','rewrite','balance','resyn2'],'M3 6h11m4 0h3M3 12h3m4 0h11M3 18h10m4 0h4M14 4v4M8 10v4M15 16v4'],
 ['切换工作区','Switch workspaces',['gia-get','gia-ps','gia-put'],'M3 8h18l-5-5m5 13H3l5 5'],
 ['技术映射','Map to LUTs or cells',['if','gia-if','read_lib','map'],'M5 5h14v14H5zM9 9h6v6H9zM9 2v3m6-3v3M9 19v3m6-3v3M2 9h3m-3 6h3M19 9h3m-3 6h3'],
 ['形式验证','Verify a design',['cec','sat','bmc3','pdr'],'M12 2l9 4v6q-1 7-9 10-8-3-9-10V6z M8 12l3 3 5-6']
 ];
 const courses=[
 [1,'读懂第一份电路统计','Read your first circuit report','read → strash → print_stats'],
 [6,'选择 FPGA 查找表大小','Choose a LUT size for an FPGA','&get → &if → &ps'],
 [8,'寻找两个电路的差异','Find a counterexample','miter → sat']
 ];
 const samples=['rwz','&if -K 4','cec',t('反例','counterexample')];
 const link=k=>`<a href="#${k}"><code>${esc(keys.get(k).name)}</code></a>`;
 const prompt=t('搜索命令、别名或粘贴一行脚本','Search a command, alias or script line');
 const trace=`<svg aria-hidden="true" viewBox="0 0 320 280" fill="none">
 <g stroke="currentColor" stroke-linecap="round" stroke-width="2" stroke-linejoin="round">
 <path d="M-8 38H54L87 71h38M-8 92h133M-8 195h58l31-31h37M-8 240h92l34-34h18M186 82h23l44 44h67M192 185h32l30-30h66"/>
 <path d="M125 61h24a21 21 0 0 1 0 42h-24zM118 154l56 31-56 31z" fill="var(--paper)"/>
 <circle cx="178" cy="82" r="8" fill="var(--paper)"/><circle cx="183" cy="185" r="9" fill="var(--paper)"/>
 <path d="M38 92v37l23 23v32M16 240v23h76l21-21h62" stroke-opacity=".45"/>
 <g fill="currentColor"><circle cx="38" cy="92" r="4"/><circle cx="61" cy="184" r="4"/><circle cx="16" cy="240" r="4"/><circle cx="175" cy="242" r="4"/></g>
 </g></svg>`;
 art.innerHTML=`<div class="hero">
 <div class="schematic">${trace}${trace}</div>
 <h1>${t('ABC 命令手册','ABC Command Handbook')}</h1>
 <p>${t('查阅 Berkeley ABC 的 827 个命令，了解参数、适用场景和输出。','Explore 827 Berkeley ABC commands for logic synthesis and formal verification.')}</p>
 <div class="lookup">
 <form id="lookup" role="search">
 <svg width="23" height="23" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10.5" cy="10.5" r="7.5"/><path d="M16 16l5 5"/></svg>
 <input id="query" type="search" spellcheck="false" autocomplete="off" aria-label="${prompt}" placeholder="${prompt}" aria-keyshortcuts="/" aria-controls="hits" aria-expanded="false" role="combobox" aria-autocomplete="list">
 <kbd>/</kbd><button type="submit">${t('搜索','Search')}</button></form>
 <div id="hits" role="listbox" aria-label="${t('搜索结果','Search results')}" hidden></div>
 </div>
 <div class="try">${t('试试','Try')}${samples.map(x=>`<button>${esc(x)}</button>`).join('')}</div></div>
 <div class="directory"><section><div class="rowTitle"><h2>${t('按任务查找','Browse by task')}</h2><a href="#index">${t('全部命令','All commands')}</a></div>
 ${topics.map(([cn,en,ids,path])=>`<div class="task">
 <h3><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${path}"/></svg>${t(cn,en)}</h3>
 <div>${ids.map(link).join('')}</div></div>`).join('')}</section>
 <section><div class="rowTitle"><h2>${t('学习路线','Learning paths')}</h2><a href="#paths">${t('全部路线','All paths')}</a></div>
 ${courses.map(([n,cn,en,steps])=>`<a class="course" href="#paths/${n}"><strong>${t(cn,en)}</strong><span>${esc(steps)}</span></a>`).join('')}
 <a class="first" href="#start">${t('准备示例文件并运行第一条命令','Set up the examples and run ABC')}</a></section></div>
 <footer><a href="#audit">${t('关于手册','About')}</a><a href="#glossary">${t('术语表','Glossary')}</a><a href="#lab">${t('对照实验','Experiments')}</a><a href="#versions">${t('版本对照','Versions')}</a>
 <a href="https://github.com/IWIN-xCPS/abc-command-handbook">GitHub</a>
 ${siteRoot?`<a class="offline" href="${new URL('ABC-Handbook.html',siteRoot)}" download>${t('下载离线手册','Download offline handbook')} ↓</a>`:''}</footer>`;
 homeSearch()
}
function homeSearch(){
 const box=$('#query'),results=$('#hits');
 let active=-1,options=[];
 function close(){results.hidden=true;box.setAttribute('aria-expanded','false');highlight(-1)}
 function highlight(i){
  active=i;box.removeAttribute('aria-activedescendant');
  options.forEach((a,j)=>a.setAttribute('aria-selected',String(i===j)));
  if(i>=0){box.setAttribute('aria-activedescendant',options[i].id);options[i].scrollIntoView({block:'nearest'})}
 }
 function update(){
  const value=box.value.trim();
  if(!value){close();return}
  const rows=match(value),missing=searchIntent(value).missing;
  const more=t('在索引中查看全部结果','See all results in the index');
  const text=t('没有匹配项。试试更短的关键词。','No match. Try a shorter keyword.');
  results.innerHTML=missing?unresolvedNotice(value):rows.slice(0,5).map(r=>{
   const snippet=document.createElement('div');
   snippet.innerHTML=first(D.docs[r.id][viewLang()]);
   return `<a href="#${r.id}"><code>${esc(r.name)}</code><span>${esc(snippet.textContent)}</span></a>`
  }).join('')+(rows.length?`<button type="button">${more} (${rows.length})</button>`:`<span role="status">${text}</span>`);
  const all=results.querySelector('button');
  if(all)all.onclick=()=>openIndex(value);
  options=[...results.querySelectorAll('a,button')];
  options.forEach((a,i)=>{a.id='hit'+i;a.setAttribute('role','option');a.tabIndex=-1});
  results.hidden=false;results.scrollTop=0;box.setAttribute('aria-expanded','true');highlight(-1)
 }
 box.oninput=update;box.onfocus=update;
 box.onkeydown=e=>{
  if(e.isComposing)return;
  if(e.key==='Escape'){e.preventDefault();close();box.blur();return}
  if(!['ArrowDown','ArrowUp'].includes(e.key))return;
  e.preventDefault();if(results.hidden)update();
  const n=options.length;
  if(n&&!results.hidden)highlight(active<0?(e.key==='ArrowDown'?0:n-1):(active+(e.key==='ArrowDown'?1:-1)+n)%n)
 };
 $('#lookup').onsubmit=e=>{
  e.preventDefault();
  if(active>=0&&!results.hidden){options[active].click();return}
  const value=box.value.trim(),{missing,target}=searchIntent(value),k=missing||target;
  if(k)go(k);else openIndex(value)
 };
 $('.lookup').onfocusout=e=>{if(!$('.lookup')?.contains(e.relatedTarget))close()};
 results.onmousedown=e=>e.preventDefault();
 art.querySelectorAll('.try button').forEach(b=>b.onclick=()=>{
  box.value=b.textContent;box.focus();$('#lookup').requestSubmit()
 });
}
