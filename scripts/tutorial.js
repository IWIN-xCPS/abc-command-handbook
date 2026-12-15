// Interactive companions to the six tutorials. ABC traces always come from the archive.
const enhanceTutorial = (() => {
 const memory = new Map();
 const plots = {
  balance: {
   design:'pilot', selected:'balanced', baseline:'strash', fields:['and','lev'],
   cases:{strash:'strash', balanced:'balance', duplicate:'balance -d', selective:'balance -s'}
  },
  if: {
   design:'i10', selected:'area', baseline:'lut4', fields:['nd','lev'],
   cases:{lut3:'if -K 3', lut4:'if -K 4', lut6:'if -K 6', area:'if -K 4 -a'}
  },
  dch: {
   design:'i10', selected:'dch4', baseline:'lut4', fields:['nd','lev'],
   cases:{lut4:'if -K 4', dch4:'dch → if -K 4'}
  },
  map: {
   design:'mux16', selected:'mapArea', baseline:'map', fields:['area','delay'],
   cases:{map:'map', mapArea:'map -a'}
  }
 };
 const pair = k => [k >> 1, k & 1];
 const findRun = (design, key) => D.tutorials.runs.find(r => r.design === design && r.case === key);
 const finalStats = r => r.stats[r.stats.length - 1];
 const number = (x, key) => key === 'area' || key === 'delay' ? x.toFixed(2) : String(x);
 const metric = key => ({
  and:t('与节点','AND nodes'), nd:t('LUT 数','LUTs'), lev:t('逻辑层数','Depth'),
  area:t('面积','Area'), delay:t('时延','Delay')
 })[key];

 function group(label, items, selected, pick) {
  const g = document.createElement('div');
  g.className = 'tu-options';
  g.setAttribute('role','group');
  g.setAttribute('aria-label', label);
  for (const [key, text] of items) {
   const b = document.createElement('button');
   b.type = 'button';
   b.textContent = text;
   b.setAttribute('aria-pressed', String(selected === key));
   b.onclick = () => {
    for (const other of g.children) other.setAttribute('aria-pressed', String(other === b));
    pick(key);
   };
   g.append(b);
  }
  return g;
 }

 // The formula panels below recompute examples. This separate disclosure always shows
 // the exact command and output captured in tutorials.json for the selected experiment.
 function evidence(f, runs, state) {
  const box = document.createElement('details');
  box.className = 'tu-evidence';
  box.innerHTML = '<summary></summary><div class="tu-record"><pre></pre></div>';
  const text = box.querySelector('pre');
  const runHere = document.createElement('div');
  text.before(runHere);
  const draw = (r, label) => {
   box.querySelector('summary').textContent = t('查看实测记录','Recorded run') + ' · ' + label;
   runHere.replaceChildren(experimentCard(r));
   text.textContent = r.output;
  };
  if (runs) {
   const list = Object.entries(runs);
   const select = key => {
    state.record = key;
    draw(runs[key].data, runs[key].label);
   };
   text.before(group(t('选择实测记录','Choose a recorded run'), list.map(([key, item]) => [key, item.label]),
     state.record, select));
   select(state.record);
  }
  f.append(box);
  return draw;
 }

 function compare(f, id, cfg, state) {
  const keys = Object.keys(cfg.cases);
  const designs = [...new Set(D.tutorials.runs.map(r => r.design))].filter(d =>
    keys.every(k => {
     const r = findRun(d,k);
     return r && cfg.fields.every(field => Number.isFinite(finalStats(r)?.[field]));
    }));
  if (!designs.length) return false;
  if (!designs.includes(state.design)) state.design = designs.includes(cfg.design) ? cfg.design : designs[0];
  state.selected ??= cfg.selected;
  const titles = {
   balance:t('平衡前后的 AIG','AIG balancing'),
   if:t('不同 LUT 映射策略','LUT mapping strategies'),
   dch:t('选择结构与映射结果','Choices and LUT mapping'),
   map:t('标准单元映射','Cell mapping')
  };
  const details = {
   balance:t('比较同一电路的与节点数和最长路径层数。','Compare the AND count and longest path in levels.'),
   if:t('以 if -K 4 为基准。每个 LUT 计一个节点。','Reference flow is if -K 4. Each LUT counts as one node.'),
   dch:t('两组均以 if -K 4 结束，比较最终的 LUT 网络。','Both flows end with if -K 4. Compare the final LUT networks.'),
   map:t('面积与时延取自 teaching.genlib 的库模型。','Area and delay use the teaching.genlib library model.')
  };
  const bars = cfg.fields.map(field => '<span>' + metric(field) + '</span>').join('');
  f.innerHTML = `<div class="tu-toolbar"><strong>${titles[id]}</strong><span class="tu-kicker">${t('ABC 实测','ABC measurements')}</span></div>
   <div class="tu-controls"></div>
   <div class="tu-graph"><div class="tu-head"><span>${t('选择流程','Select a flow')}</span>${bars}</div>
   <div class="tu-rows" role="group" aria-label="${t('选择流程查看结果','Choose a flow to inspect')}"></div></div>
   <div class="tu-note" aria-live="polite" aria-atomic="true"></div>
   <figcaption>${details[id]} ${t('每列从零起独立缩放。','Each column has its own scale from zero.')}</figcaption>`;
  const rows = f.querySelector('.tu-rows');
  f.querySelector('.tu-controls').append(group(t('选择电路','Choose a circuit'),
   designs.map(x => [x,x]), state.design, design => { state.design = design; update(); }));
  const renderRecord = evidence(f);
  function update() {
   const data = keys.map(k => findRun(state.design,k));
   const stats = data.map(finalStats);
   const maxima = cfg.fields.map(field => Math.max(...stats.map(row => row[field]), 0));
   const select = key => {
    state.selected = key;
    const r = data[keys.indexOf(key)], values = finalStats(r);
    const ref = finalStats(data[keys.indexOf(cfg.baseline)]);
    const deltas = cfg.fields.map(field => {
     const diff = values[field] - ref[field];
     const sign = diff > 0 ? '+' : diff < 0 ? '−' : '';
     return metric(field) + ' ' + sign + number(Math.abs(diff), field);
    });
    const summary = key === cfg.baseline
     ? t('当前为基准流程','Selected baseline') + ' · ' + cfg.cases[key]
     : t('相对 ','Change from ') + cfg.cases[cfg.baseline] + ' · ' + deltas.join(' · ');
    let note = '';
    if (id === 'dch') {
     const pre = data[keys.indexOf('dch4')].stats[0];
     note = t('dch 后、映射前','After dch, before mapping') + ' · ' + pre.and + ' AND · ' + pre.choice + ' ' + t('个选择','choices');
    } else if (id === 'map') {
     note = values.nd + ' ' + t('个节点','nodes') + ' · ' + values.lev + ' ' + t('层','levels');
    } else if (id === 'if') {
     note = values.edge + ' ' + t('条边','edges');
    }
    if (r.verdict === 'equivalent') note += (note ? ' · ' : '') + t('CEC 等价','CEC equivalent');
    const result = f.querySelector('.tu-note');
    result.innerHTML = '<b>' + esc(summary) + '</b><span>' + esc(note) + '</span>';
    for (const b of rows.children) b.setAttribute('aria-pressed', String(b.dataset.flow === key));
    renderRecord(r, state.design + ' · ' + cfg.cases[key]);
   };
   rows.replaceChildren();
   keys.forEach((key, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.dataset.flow = key;
    b.setAttribute('aria-label', [cfg.cases[key], ...cfg.fields.map(field =>
     metric(field) + ' ' + number(stats[i][field],field))].join(', '));
    b.innerHTML = '<span>' + cfg.cases[key].replace('if -K 4','<span class="tu-command">if -K 4</span>') + '</span>' + cfg.fields.map((field,j) => {
     const x = stats[i][field];
     const percent = maxima[j] ? 100*x/maxima[j] : 0;
     return `<span class="tu-value"><b>${number(x,field)}</b><i><i style="width:${percent}%"></i></i></span>`;
    }).join('');
    b.onclick = () => select(key);
    rows.append(b);
   });
   select(state.selected);
  }
  update();
  return true;
 }
 function truthTable(f, state) {
  // "identical" is the archive's identifier for the one-way implication miter.
  const operators = {
   AND:['AND','a ∧ b',(a,b) => a & b],
   XOR:['XOR','a ⊕ b',(a,b) => a ^ b],
   different:['miter','(a ∧ b) ⊕ (a ∨ b)',(a,b) => (a & b) ^ (a | b)],
   identical:['miter -i','(a ∧ b) ∧ ¬(a ∨ b)',(a,b) => (a & b) & (1 - (a | b))],
   zero:[t('常量 0','Zero'),'0',() => 0]
  };
  const keys = Object.keys(operators);
  if (keys.some(k => !findRun('sat', k))) return false;
  state.target ??= 'different';
  state.row ??= 2;
  f.innerHTML = `<div class="tu-toolbar"><strong>${t('哪些输入让目标为 1？','Which inputs make the target true?')}</strong>
   <span class="tu-kicker">${t('真值表推演','Truth-table model')}</span></div>
   <div class="tu-controls"></div>
   <div class="tu-formula"></div>
   <div class="tu-truth">
    <div class="tu-head"><span>a, b</span><span>AND</span><span>XOR</span><span>≠</span><span>↛</span><span>0</span></div>
    <div class="tu-rows" role="group" aria-label="${t('选择输入 a 和 b','Choose inputs a and b')}"></div>
   </div>
   <div class="tu-note" aria-live="polite" aria-atomic="true"></div>
   <figcaption>${t('选目标，再点输入行。≠ 检查与门和或门是否不同，↛ 检查与门为 1 且或门为 0。','Select a target and an input row. ≠ detects unequal AND and OR outputs. ↛ tests AND high with OR low.')}</figcaption>`;
  const rows = f.querySelector('.tu-rows');
  const controls = group(t('目标函数','Target function'), keys.map(k => [k,operators[k][0]]),
    state.target, key => { state.target = key; update(); });
  f.querySelector('.tu-controls').append(controls);
  const renderRecord = evidence(f);
  for (let i = 0; i < 4; i++) {
   const [a,b] = pair(i);
   const values = keys.map(k => operators[k][2](a,b));
   const btn = document.createElement('button');
   btn.type = 'button';
   btn.innerHTML = '<span>' + a + ', ' + b + '</span>' + values.map(x => '<span>' + x + '</span>').join('');
   btn.setAttribute('aria-label', ['a = ' + a, 'b = ' + b, ...keys.map((k,j) => operators[k][0] + ' = ' + values[j])].join(', '));
   btn.onclick = () => { state.row = i; update(); };
   rows.append(btn);
  }
  function update() {
   const k = state.target;
   const [label,formula,compute] = operators[k];
   let matches = 0;
   for (let i = 0; i < 4; i++) {
    const hit = compute(...pair(i));
    matches += hit;
    const row = rows.children[i];
    row.setAttribute('aria-pressed', String(i === state.row));
    Array.from(row.children).forEach((cell,j) => {
     const current = keys[j-1] === k;
     cell.classList.toggle('tu-target', current);
     cell.classList.toggle('tu-hit', current && hit === 1);
    });
   }
   Array.from(f.querySelector('.tu-head').children).forEach((c,j) => c.classList.toggle('tu-active', keys[j-1] === k));
   const bits = pair(state.row), answer = compute(...bits);
   const run = findRun('sat',k);
   const result = t('满足的输入组合','Satisfying inputs') + ' ' + matches + '/4';
   const measured = 'ABC · ' + (finalStats(run).status === 0 ? 'SAT' : 'UNSAT');
   f.querySelector('.tu-formula').innerHTML = '<span>' + formula + ' = ' + answer + '</span><span>(a, b) = (' + bits.join(', ') + ')</span>';
   f.querySelector('.tu-note').innerHTML = '<b>' + result + '</b><span>' + measured + '</span>';
   renderRecord(run, label);
  }
  update();
  return true;
 }

 function trace(f, state) {
  const cases = {
   safe:{label:'pdr · safe.blif',data:findRun('pdr','safe')},
   unsafe:{label:'pdr · bug.blif',data:findRun('pdr','unsafe')},
   two:{label:'bmc -F 2',data:findRun('pdr','two')},
   three:{label:'bmc -F 3',data:findRun('pdr','three')}
  };
  if (Object.values(cases).some(x => !x.data)) return false;
  state.bits ??= [1,1];
  const designs = [
   ['safe.blif', 'q⁺ = en ∧ ¬r,  r⁺ = ¬en ∧ ¬q', (en,q,r) => [en & (1-r), (1-en) & (1-q)]],
   ['bug.blif', 'q⁺ = en,  r⁺ = q', (en,q) => [en,q]]
  ];
  const frame = t('帧','Frame');
  f.innerHTML = `<div class="tu-toolbar"><strong>${t('两拍后能否到达 11？','Can two cycles reach 11?')}</strong>
    <span class="tu-kicker">${t('状态推演','State model')}</span></div>
    <div class="tu-controls tu-cycles"></div>
    <div class="tu-timeline">
     <div class="tu-head"><span>(q, r)</span>${[0,1,2].map(i => '<span>' + frame + ' ' + i + '</span>').join('')}</div>
     ${designs.map(([name,rule]) => `<div class="tu-path"><span>${name}</span><b></b><b></b><b></b></div>
      <div class="tu-rule">${rule}</div>`).join('')}
    </div>
    <div class="tu-note" aria-live="polite" aria-atomic="true"></div>
    <figcaption>${t('两路从 00 开始，共用两拍输入。bad = q ∧ r。这条轨迹只展示一种输入序列。','Both start at 00 with the same two inputs. The bad output is q ∧ r. This trace covers just one input sequence.')}</figcaption>`;
  const picks = f.querySelector('.tu-cycles');
  for (const i of [0,1]) {
   const box = document.createElement('div');
   const key = 'en' + (i ? '₁' : '₀');
   box.innerHTML = '<b>' + key + '</b>';
   box.append(group('en · ' + frame + ' ' + i, [[0, '0'], [1, '1']], state.bits[i],
     value => { state.bits[i] = value; update(); }));
   picks.append(box);
  }
  function update() {
   const bits = state.bits;
   const bad = designs.map(([, , next],i) => {
    let q = 0, r = 0;
    const row = f.querySelectorAll('.tu-path')[i];
    for (const k of [0,1,2]) {
     const cell = row.children[k+1];
     cell.textContent = '' + q + r;
     cell.classList.toggle('tu-bad', Boolean(q && r));
     if (k < 2) [q,r] = next(bits[k],q,r);
    }
    return q & r;
   });
   const message = bad[1]
    ? t('第 2 帧只有 bug.blif 触发错误。','Only bug.blif fails in frame 2.')
    : t('本次都未触发。试试连续两拍输入 1。','Neither fails here. Try driving 1 twice.');
   f.querySelector('.tu-note').innerHTML = '<b>' + message + '</b><span>bad₂ · ' + bad.join(' / ') + '</span>';
  }
  update();
  state.record ??= 'unsafe';
  evidence(f, cases, state);
  return true;
 }

 return function enhanceTutorial(id) {
  const cfg = Object.prototype.hasOwnProperty.call(plots,id) ? plots[id] : null;
  if (!cfg && id !== 'sat' && id !== 'pdr') return;
  if (!Array.isArray(D.tutorials?.runs) || art.querySelector('.abc-tutorial')) return;
  const f = document.createElement('figure');
  f.className = 'abc-tutorial';
  f.dataset.tutorial = id;
  const state = memory.get(id) || {};
  const ready = cfg ? compare(f,id,cfg,state) : id === 'sat' ? truthTable(f,state) : trace(f,state);
  if (!ready) return;
  memory.set(id,state);
  const img = art.querySelector('img[data-figure="' + id + '.svg"], img[src$="/' + id + '.svg"]');
  // Build the full control first. Keep a static rendition for readers and printing.
  if (img) {
   const parent = img.parentElement;
   const anchor = parent?.tagName === 'P' && parent.children.length === 1 && !parent.textContent.trim() ? parent : img;
   const fallback = document.createElement('details');
   fallback.className = 'tu-still';
   fallback.innerHTML = '<summary>' + t('查看静态图解','View static diagram') + '</summary>';
   anchor.replaceWith(f);
   fallback.append(anchor);
   f.append(fallback);
  } else {
   art.querySelector('h1 + p')?.after(f);
  }
 };
})();
