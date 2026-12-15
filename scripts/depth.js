// The reader only switches between measured runs or illustrated cases.
const viewLang=()=>zh?'zh':'en';
const deepState={},labState={},openGroups={};
const dataFor=(design,which)=>D.lab.runs.find(r=>r.design===design&&r.case===which);
const options=pairs=>pairs.map(([value,name])=>`<option value="${esc(value)}">${esc(name)}</option>`).join('');
function saveText(filename,value){
 const link=document.createElement('a');
 link.href=URL.createObjectURL(new Blob([value],{type:'text/plain;charset=utf-8'}));
 link.download=filename;link.click();setTimeout(()=>URL.revokeObjectURL(link.href),3000)
}
function illustrated(k){
 const figures=D.views[viewLang()][k],f=document.createElement('figure');
 f.className='lesson';
 const old=art.querySelector('img[data-figure]').closest('p');
 old.replaceWith(f);
 const buttonGroups={
  rewrite:[t('可复用的与节点','Reusable ANDs'),['0','1','2'],2],
  'gia-dch':[t('等价证明后','After proof'),['&dch','&dch -e'],0],
  'gia-if':[t('LUT 输入上限','LUT input limit'),['K = 2','K = 3','K = 4'],3],
  cec:[t('输入 (a, b)','Inputs (a, b)'),['0, 0','0, 1','1, 0','1, 1'],2]
 };
 if(k==='resyn2'){
  let state=deepState[k]??={design:'i10',pass:6};
  const select=t('实验电路','Design'),step=t('第几步','Pass');
  f.innerHTML=`<div class="tune"><label>${select} <select class="traceSelect">${options(Object.keys(figures).map(d=>[d,d]))}</select></label><strong>${t('逐步实测','Recorded trace')}</strong></div><div class="plot"></div><div class="slide"><input aria-label="${step}" type="range" min="0" max="10" step="1"><output></output></div><div class="counter" aria-live="polite"></div>`;
  const pick=f.querySelector('select'),bar=f.querySelector('input');
  pick.value=state.design;bar.value=state.pass;
  function update(){
   const i=+bar.value,run=dataFor(pick.value,'trace'),s=run.stats[i],x=118+49*i;
   const alt=dataFor(pick.value,'nozero').stats[i];
   f.querySelector('.counter').textContent=t('对照组（全程去掉 -z）同一步','Same step in the run without the three -z flags')+' · '+alt.and+' AND · '+alt.lev+' '+t('层','levels');
   Object.assign(state,{design:pick.value,pass:i});
   f.querySelector('.plot').innerHTML=figures[pick.value].replace('fill="#f4f8fd"/>',`fill="#f4f8fd"/><path d="M${x} 14V205" stroke="#1455bb" opacity=".6" stroke-width="1.7" stroke-dasharray="4 4"/>`);
   const note=`${i}/10 · ${['strash',...D.lab.steps][i]}`;
   bar.setAttribute('aria-valuetext',note);
   f.querySelector('output').innerHTML=`<b>${note}</b><span>${s.and} AND · ${s.lev} ${t('层','levels')}</span>`
  }
  pick.onchange=bar.oninput=update;update();
 }else{
  const [title,labels,initial]=buttonGroups[k],start=k==='gia-if'?2:0;
  f.innerHTML=`<div class="tune"><strong>${title}</strong><div class="switches" role="group" aria-label="${title}">${labels.map((l,i)=>`<button data-val="${i+start}">${esc(l)}</button>`).join('')}</div></div><div class="plot"></div><figcaption aria-live="polite"></figcaption>`;
  function draw(n){
   deepState[k]=n;
   f.querySelector('.plot').innerHTML=figures[n];
   const note={
    rewrite:n===2?t('shared.blif 实测 · 整张图由 5 个与节点减到 3 个。','Measured on shared.blif · the whole graph shrinks from 5 ANDs to 3.'):t('成本手算 · 假设原来的三个节点都能删。实际候选还要通过割和层级检查。','Cost model · assume three nodes can be removed. Cut and level checks still apply.'),
    'gia-dch':n?t('合并示意 · 只留下一个实现，实际代表由算法选取。','Merge illustration · only one implementation survives. The algorithm picks the representative.'):t('选择示意 · 两种不同的结合顺序，可以给映射器提供不同的割。','Choice illustration · different associations can expose different cuts to the mapper.'),
    'gia-if':t('手算根节点的割','Root cut in this example')+' · '+({2:'{u, v}',3:'{u, c, d}',4:'{a, b, c, d}'}[n])+'　u = a ∧ b, v = c ∧ d',
    cec:t('手算','Worked example')+' · '+(n===1||n===2?t('找到了使差异输出变成 1 的输入。','This input makes the miter output 1.'):t('换成两个不同的输入值再看。','Try different values for a and b.'))
   };
   f.querySelector('figcaption').textContent=note[k];
   f.querySelectorAll('button').forEach(b=>{b.setAttribute('aria-pressed',+b.dataset.val===n);b.onclick=()=>draw(+b.dataset.val)})
  }
  draw(deepState[k]??initial)
 }
}
function explore(k,before){
 const defaults={'gia-if':['i10','area4'],'gia-dch':['i10','choice4'],rewrite:['shared','rw'],cec:['gates','logic'],resyn2:['i10','trace'],lab:['shared','rw']};
 const state=labState[k]??=[...defaults[k]];
 const box=document.createElement('section');
 box.className='lab';
 before.before(box);
 const designs=k==='lab'?[...D.lab.designs,'gates']:k==='cec'?['gates']:D.lab.designs;
 const tests={
   base:'strash',balance:'balance',rw:'rewrite -v',rwz:'rewrite -z -v',rwz_b:'rewrite -z → balance',
   resyn:'resyn',nozero:t('十步，去掉三处 -z','Ten passes without -z'),resyn2:'resyn2',twice:'resyn2 × 2',
   trace:t('resyn2 逐步统计','resyn2 step by step'),merge4:'&dch -e → &if -K 4',area4:'&if -K 4 -a',cuts4:'&if -K 4 -C 4',resyn4:'resyn2 → &get → &if -K 4'
 };
 for(let n of [3,4,6]){tests['direct'+n]='&if -K '+n;tests['choice'+n]='&dch → &if -K '+n}
 box.innerHTML=`<div class="labTitle"><strong>${t('查阅实测记录','Explore recorded runs')}</strong><button class="csv">↓ CSV · 205 ${t('行','rows')}</button></div><div class="pair"><label>${t('电路','Design')}<select id="design">${options(designs.map(v=>[v,v]))}</select></label><label>${t('流程','Flow')}<select id="which"></select></label></div><div class="numbers" aria-live="polite"></div><details class="capture"><summary>${t('查看命令、输入和原始输出','Commands, inputs and raw output')}</summary><div class="run-here"></div><pre class="stdout"></pre></details>`;
 box.querySelector('.csv').onclick=()=>saveText('measurements.csv',D.csv);
 const design=box.querySelector('#design'),which=box.querySelector('#which');
 design.value=state[0];
 function fill(){
  const all=D.lab.runs.filter(r=>r.design===design.value);
  which.innerHTML=options(all.map(r=>[r.case,tests[r.case]||r.script.split('; ')[1]]));
  if(all.some(r=>r.case===state[1]))which.value=state[1];
  show()
 }
 function show(){
  state[0]=design.value;state[1]=which.value;
  let r=dataFor(...state),value=r.mapping[0]||r.stats.at(-1),ok=r.verdict==='equivalent';
  const data=value?`${value.lut??value.and} ${value.lut?'LUT':'AND'} · ${value.lev} ${t('层','levels')}`:r.output.split('Input pattern:').slice(1).join('').trim();
  box.querySelector('.numbers').innerHTML=`<span>${esc(data||t('按名比较','By name'))}</span><b class="${ok?'verified':'diff'}">${ok?t('等价','Equivalent'):t('预期反例','Expected mismatch')}</b>`;
  box.querySelector('.run-here').replaceChildren(experimentCard(r));
  box.querySelector('.stdout').textContent=r.output;
 }
 design.onchange=fill;which.onchange=show;fill()
}
function enhance(k){
 illustrated(k);
 const heads=[...art.querySelectorAll('h2')];
 const compare=art.querySelector('h3');
 compare.classList.add('experiment');
 for(let e=compare.nextElementSibling;e&&e.tagName!=='H2';e=e.nextElementSibling){
  if(e.classList.contains('scroll')&&k!=='cec')e.classList.add('matrix')
 }
 explore(k,heads[2]);
 const labels=[t('快速上手','Quick start'),t('对照实验','Experiments'),t('参数','Options')];
 const jumps=document.createElement('div');jumps.className='jumps';
 [heads[1],compare,heads[3]].forEach((e,i)=>{
  const b=document.createElement('button');b.textContent=labels[i]+' ↓';b.onclick=()=>e.scrollIntoView();jumps.append(b)
 });
 jumps.insertAdjacentHTML('beforeend',`<a href="#glossary">${t('术语速查','Glossary')}</a>`);
 art.querySelector('h1+p').after(jumps);
 const lesson=art.querySelector('.lesson'),plot=lesson.querySelector('.plot');
 const zoom=document.createElement('button');
 zoom.className='zoom';
 const caption=()=>zoom.textContent=plot.classList.contains('magnified')?t('缩回图解','Fit diagram'):t('放大图解','Enlarge diagram');
 zoom.onclick=()=>{plot.classList.toggle('magnified');caption()};
 caption();lesson.append(zoom);
 const folds=[];
 for(let [i,h] of heads.entries()){
  if(![2,3,5].includes(i))continue;
  let groups=[];
  for(let e=h.nextElementSibling;e&&e.tagName!=='H2';e=e.nextElementSibling)if(e.tagName==='H3')groups.push(e);
  groups.forEach((g,j)=>{
   if(i===3&&j===0)return;
   const body=document.createElement('details'),title=document.createElement('summary'),tag=k+'-'+i+'-'+j;
   body.className='more';title.innerHTML=g.innerHTML;
   body.open=openGroups[tag]??(i===2&&j===0);
   body.ontoggle=()=>{openGroups[tag]=body.open;sync()};
   g.replaceWith(body);body.append(title);
   while(body.nextElementSibling&&!/^H[23]$/.test(body.nextElementSibling.tagName))body.append(body.nextElementSibling);
   folds.push(body)
  })
 }
 const expand=document.createElement('button');
 expand.className='expand';heads[2].append(expand);
 const allOpen=()=>folds.every(d=>d.open);
 function sync(){expand.textContent=allOpen()?t('收起全部详解','Collapse all'):t('展开全部详解','Expand all')}
 expand.onclick=()=>{const open=!allOpen();folds.forEach(d=>d.open=open);sync()};sync();
}
