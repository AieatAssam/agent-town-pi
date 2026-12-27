// headless check of the core logic: extract the core script, run in a vm
const fs = require('fs'), vm = require('vm');
const html = fs.readFileSync('/work/projects/shortbread/index.html', 'utf8');
const src = html.split('<script>')[1].split('</script>')[0];
const core = src.split('// ---- browser side ----')[0];
const ctx = {}; vm.createContext(ctx);
vm.runInContext(core + '\nthis.api={newGame,step,press,posOf,verdict,JD,SEG,SPEED};', ctx);
const { newGame, step, press, posOf, verdict, JD, SEG } = ctx.api;

function run(policy, seed) {
  Math.random = (() => { let x = seed; return () => (x = (x * 16807) % 2147483647) / 2147483647; })();
  const g = newGame(); g.started = true; // started, as after first click
  let frames = 0;
  while (!g.over && frames < 60 * 70) {
    step(g, 1 / 60); frames++;
    const want = policy(g);
    if (want) press(g);
  }
  return g;
}

// perfect policy: look at the train closest to the junction without a route, match its dest
const perfect = g => {
  const pending = g.trains.filter(t => !t.route).sort((a, b) => b.d - a.d)[0];
  if (!pending) return false;
  if (pending.dest !== g.points && pending.d < JD - 30) return true;
  return false;
};
// never flip
const never = () => false;
// random clicker
const randomP = () => Math.random() < 0.02;
// flip when a train is within 60px before junction (greedy, may derail)
const greedy = g => { const t = g.trains.filter(t => !t.route).sort((a,b)=>b.d-a.d)[0]; return !!t && t.dest !== g.points && t.d > JD - 60 && t.d < JD - 14; };

const r1 = run(perfect, 42), r2 = run(never, 7), r3 = run(randomP, 99), r4 = run(greedy, 3);
for (const [n, g] of [['perfect', r1], ['never', r2], ['random', r3], ['greedy', r4]])
  console.log(n, 'score', g.score, 'mis', g.misroutes, 'derail', g.derails, 'lives', g.lives, 'reason', g.reason, 't', g.t.toFixed(1));
console.log('SEG', SEG.toFixed(1), 'JD', JD);
// geometry: end positions
console.log('end U', posOf({d: JD + SEG, dest: 'U', route: 'U'}), 'end D', posOf({d: JD + SEG, dest: 'D', route: 'D'}));
// derail check
const gd = newGame(); gd.started = true; gd.trains.push({dest:'U', d: JD, route:null, wrong:false});
press(gd); console.log('derail lives', gd.lives, 'derails', gd.derails, 'trains', gd.trains.length);
console.log(verdict(r1));
