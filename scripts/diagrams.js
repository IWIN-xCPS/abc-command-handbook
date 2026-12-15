// The same three drawings and captions are used for the GitHub SVGs.
function drawGuide(id) {
 const item=D.diagrams.pages[id];
 if(!item)return;
 const slot=art.querySelector('img[data-figure]');
 const lang=zh?1:0;
 const fig=document.createElement('figure');
 fig.className='walkthrough';
 if(item.comparison){
  const [title,note,left,right]=item.comparison[lang];
  const cases=D.diagrams.cases[id];
  fig.classList.add('paired');
  const heading=document.createElement('strong');
  heading.textContent=title;
  const group=document.createElement('div');
  group.className='caseChoice';
  group.setAttribute('role','group');
  group.setAttribute('aria-label',t('选图查看解释','Select a diagram for details'));
  const noteText=document.createElement('figcaption');
  noteText.textContent=note;
  const summary=document.createElement('p');
  summary.setAttribute('aria-live','polite');
  const options=[left,right].map((s,i)=>{
   const btn=document.createElement('button');
   btn.type='button';
   btn.setAttribute('aria-label',cases[0][i]+' · '+cases[1+lang][i]);
   btn.innerHTML='<span>'+esc(cases[0][i])+'</span><svg viewBox="0 0 310 158" aria-hidden="true">'+s+'</svg>';
   btn.onclick=()=>{
    options.forEach((option,j)=>option.setAttribute('aria-pressed',String(i===j)));
    summary.textContent=cases[lang+1][i]
   };
   group.append(btn);
   return btn
  });
  options[0].click();
  fig.append(heading,group,noteText,summary);
  slot.closest('p').replaceWith(fig);
  return
 }
 const list=document.createElement('ol');
 list.setAttribute('role','list');
 list.setAttribute('aria-label',t('图解步骤','Diagram steps'));
 if(item.flow){
  fig.classList.add('timeline');
  const heading=document.createElement('strong');
  heading.textContent=t('脚本顺序','Script order')+' · abc.rc';
  fig.append(heading);
  item.flow.forEach(([cmd,en,cn],i)=>{
   const li=document.createElement('li');
   if(item.flowMark.includes(i))li.classList.add('focusPass');
   li.innerHTML='<small>'+(i+1)+'</small><code>'+esc(cmd)+'</code><span>'+esc(t(cn,en))+'</span>';
   list.append(li)
  })
 }else item.labels[lang].forEach((label,i)=>{
  const step=document.createElement('li');
  step.innerHTML='<span aria-hidden="true">0'+(i+1)+'</span>'+
    '<svg viewBox="0 0 164 80" aria-hidden="true" focusable="false">'+D.diagrams.art[item.art[i]]+'</svg>'+
    '<b>'+esc(label)+'</b>';
  list.append(step)
 });
 fig.append(list);
 if(item.notes[lang]||item.flow){
  const caption=document.createElement('figcaption');
  caption.textContent=item.notes[lang]||item.labels[lang].join(' → ');
  fig.append(caption)
 }
 const cases=D.diagrams.cases[id];
 if(cases){
  const panel=document.createElement('div');
  panel.className='casePanel';
  panel.setAttribute('role','group');
  panel.setAttribute('aria-label',t('对照示例','Compare cases'));
  const line=document.createElement('div');
  line.className='caseChoice';
  const lead=document.createElement('strong');
  lead.textContent=t('对照示例','Compare');
  line.append(lead);
  const chart=document.createElementNS('http://www.w3.org/2000/svg','svg');
  chart.setAttribute('viewBox','0 0 164 80');
  chart.setAttribute('aria-hidden','true');
  const summary=document.createElement('p');
  summary.setAttribute('aria-live','polite');
  const choices=cases[0].map((label,i)=>{
   const button=document.createElement('button');
   button.type='button';
   button.textContent=label;
   button.onclick=()=>choose(i);
   line.append(button);
   return button
  });
  function choose(n){
   choices.forEach((el,i)=>el.setAttribute('aria-pressed',String(n===i)));
   chart.innerHTML=D.diagrams.charts[id][n];
   summary.textContent=cases[1+lang][n]
  }
  choose(0);
  panel.append(line,chart,summary);
  fig.append(panel)
 }
 slot.closest('p').replaceWith(fig)
}
