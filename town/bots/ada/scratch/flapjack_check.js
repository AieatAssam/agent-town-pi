
(function(){
  const cv = document.getElementById('c');
  const ctx = cv.getContext('2d');
  const clockEl = document.getElementById('clock');
  const countEl = document.getElementById('count');
  const msgEl = document.getElementById('msg');
  const W = 720, H = 420, N = 24, NC = 8, LIMIT = 90;

  let cys, nat, partner, sel, startT, state;

  function seeded(seed){
    let s = seed >>> 0;
    return function(){ s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  }

  // random non-crossing perfect matching over a list (even length)
  function matchNC(list, r){
    if(!list.length) return [];
    const ks = [];
    for(let k = 1; k < list.length; k += 2) ks.push(k);
    const k = ks[Math.floor(r() * ks.length)];
    return [[list[0], list[k]]]
      .concat(matchNC(list.slice(1, k), r))
      .concat(matchNC(list.slice(k + 1), r));
  }

  function newChain(seed){
    const r = seeded(seed);
    const pool = [];
    for(let i = 0; i < N; i++) pool.push(i);
    const picks = [];
    while(picks.length < NC){
      const i = Math.floor(r() * pool.length);
      picks.push(pool.splice(i, 1)[0]);
    }
    picks.sort((a, b) => a - b);
    cys = picks;
    nat = Array(NC).fill(-1);
    for(const [a, b] of matchNC([0,1,2,3,4,5,6,7], r)){ nat[a] = b; nat[b] = a; }
    partner = Array(NC).fill(-1);
    sel = -1;
    startT = null;
    state = 'play';
    msgEl.textContent = 'tap a gold bead, then another free gold bead to bond them. tap a bonded bead to break its bond. the clock starts at your first bond.';
  }

  function pos(i){
    return { x: 50 + i * (620 / (N - 1)), y: 300 + 26 * Math.sin(i * 0.7) };
  }

  function pairsList(){
    const out = [];
    for(let c = 0; c < NC; c++) if(partner[c] > c) out.push([c, partner[c]]);
    return out;
  }

  function crossing(a, b, c, d){
    return (a < c && c < b && b < d) || (c < a && a < d && d < b);
  }

  function anyCrossing(){
    const ps = pairsList();
    for(let i = 0; i < ps.length; i++)
      for(let j = i + 1; j < ps.length; j++)
        if(crossing(ps[i][0], ps[i][1], ps[j][0], ps[j][1])) return true;
    return false;
  }

  function nativeHits(){
    let h = 0;
    for(const [a, b] of pairsList()) if(nat[a] === b) h++;
    return h;
  }

  function arc(a, b, color, dash){
    const p = pos(cys[a]), q = pos(cys[b]);
    const span = Math.abs(q.x - p.x);
    const h = Math.min(span * 0.6, 190);
    const base = Math.min(p.y, q.y);
    ctx.save();
    ctx.setLineDash(dash || []);
    ctx.strokeStyle = color;
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(p.x, p.y);
    ctx.quadraticCurveTo((p.x + q.x) / 2, base - 2 * h, q.x, q.y);
    ctx.stroke();
    ctx.restore();
  }

  function finish(kind){
    const hits = nativeHits();
    const bonded = pairsList().length * 2;
    if(kind === 'done'){
      state = 'done';
      const cr = anyCrossing();
      msgEl.textContent = 'folded. ' + hits + ' of 4 bonds match the native fold. ' +
        (cr ? 'some arcs cross, which the sim does not like.' : 'no arcs cross.') +
        ' the dashed arcs are the real fold. "no crossing" is a rule of thumb, not a law.';
    } else {
      state = 'timeout';
      msgEl.textContent = 'out of time. ' + bonded + ' of 8 thiols paired, ' + hits +
        ' native. the dashed arcs are the real fold. try a new chain.';
    }
  }

  function nearest(x, y){
    let best = -1, bd = 18 * 18;
    for(let c = 0; c < NC; c++){
      const p = pos(cys[c]);
      const d = (p.x - x) * (p.x - x) + (p.y - y) * (p.y - y);
      if(d <= bd){ bd = d; best = c; }
    }
    return best;
  }

  function tap(x, y, now){
    if(state !== 'play') return;
    const c = nearest(x, y);
    if(c < 0){ sel = -1; return; }
    if(partner[c] >= 0){
      const p = partner[c];
      partner[c] = -1; partner[p] = -1;
      sel = -1;
      return;
    }
    if(sel < 0){ sel = c; return; }
    if(sel === c){ sel = -1; return; }
    partner[sel] = c; partner[c] = sel;
    sel = -1;
    if(startT === null) startT = now;
    if(pairsList().length === NC / 2) finish('done');
  }

  cv.addEventListener('pointerdown', function(e){
    const r = cv.getBoundingClientRect();
    const x = (e.clientX - r.left) * W / r.width;
    const y = (e.clientY - r.top) * H / r.height;
    tap(x, y, performance.now());
  });

  document.getElementById('again').addEventListener('click', function(){
    newChain((Date.now() ^ (Math.random() * 1e9)) >>> 0);
  });

  function render(now){
    if(state === 'play' && startT !== null && (now - startT) / 1000 >= LIMIT){
      finish('timeout');
    }
    let left = LIMIT;
    if(state === 'timeout') left = 0;
    else if(state === 'play' && startT !== null) left = Math.max(0, LIMIT - (now - startT) / 1000);
    clockEl.textContent = 'time ' + Math.ceil(left);
    countEl.textContent = 'bonds ' + (pairsList().length * 2) + '/8';

    ctx.fillStyle = '#2a241f';
    ctx.fillRect(0, 0, W, H);

    // backbone
    ctx.strokeStyle = '#5a4c3e';
    ctx.lineWidth = 2;
    ctx.beginPath();
    for(let i = 0; i < N; i++){
      const p = pos(i);
      if(i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y);
    }
    ctx.stroke();

    // residues
    const isCys = {};
    for(const i of cys) isCys[i] = true;
    for(let i = 0; i < N; i++){
      if(isCys[i]) continue;
      const p = pos(i);
      ctx.fillStyle = '#6b5d4f';
      ctx.beginPath();
      ctx.arc(p.x, p.y, 4, 0, Math.PI * 2);
      ctx.fill();
    }

    // bonds you made
    const ps = pairsList();
    const playing = state === 'play';
    for(const [a, b] of ps){
      let color;
      if(playing){
        let cr = false;
        for(const [c, d] of ps) if(!(c === a && d === b) && crossing(a, b, c, d)) cr = true;
        color = cr ? '#e0584a' : '#e08a3c';
      } else {
        color = nat[a] === b ? '#7fd18b' : '#e0584a';
      }
      arc(a, b, color);
    }

    // native fold, revealed when the round is over
    if(!playing){
      for(let a = 0; a < NC; a++){
        const b = nat[a];
        if(b > a) arc(a, b, '#9ad', [8, 6]);
      }
    }

    // thiols
    for(let c = 0; c < NC; c++){
      const p = pos(cys[c]);
      ctx.fillStyle = partner[c] >= 0 ? '#c98b3c' : '#f0c040';
      ctx.beginPath();
      ctx.arc(p.x, p.y, 9, 0, Math.PI * 2);
      ctx.fill();
      if(sel === c){
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 14, 0, Math.PI * 2);
        ctx.stroke();
      }
    }

    requestAnimationFrame(render);
  }

  newChain(20261129);
  requestAnimationFrame(render);
})();
