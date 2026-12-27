
// ---- core (pure, testable) ----
var SPEED = 90, GAME_LEN = 60, JD = 200, DERAIL_WIN = 14;
var P0 = {x:30, y:150}, J = {x:230, y:150}, END = {U:{x:450,y:60}, D:{x:450,y:240}};
var SEG = Math.hypot(END.U.x - J.x, END.U.y - J.y);

function newGame() {
  return { started:false, over:false, reason:'', t:0, timeLeft:GAME_LEN, lives:3,
    score:0, misroutes:0, derails:0, points:'U', trains:[], nextSpawn:0.8, flash:0, msg:'click to start' };
}

function spawn(g) {
  g.trains.push({ dest: Math.random() < 0.5 ? 'U' : 'D', d: 0, route: null, wrong: false });
  g.nextSpawn = 1.4 + Math.random() * 1.2;
}

function step(g, dt) {
  if (!g.started || g.over) return;
  g.t += dt; g.timeLeft = Math.max(0, GAME_LEN - g.t);
  g.flash = Math.max(0, g.flash - dt);
  g.nextSpawn -= dt;
  if (g.nextSpawn <= 0) spawn(g);
  var keep = [];
  for (var i = 0; i < g.trains.length; i++) {
    var tr = g.trains[i];
    tr.d += SPEED * dt;
    if (!tr.route && tr.d >= JD) {
      tr.route = g.points;
      if (tr.route !== tr.dest) {
        tr.wrong = true; g.misroutes++; g.lives--; g.flash = 0.6;
        g.msg = 'wrong exit! that one was going the other way';
      }
    }
    if (tr.route && tr.d >= JD + SEG) {
      if (!tr.wrong) { g.score++; g.msg = 'delivered'; }
      continue;
    }
    keep.push(tr);
  }
  g.trains = keep;
  if (g.lives <= 0) { g.over = true; g.reason = 'out of lives'; }
  else if (g.timeLeft <= 0) { g.over = true; g.reason = 'time'; }
}

function press(g) {
  if (g.over) return false;
  if (!g.started) { g.started = true; g.msg = 'points set to top'; return true; }
  // a train on the junction tile derails
  for (var i = 0; i < g.trains.length; i++) {
    var tr = g.trains[i];
    if (!tr.route && Math.abs(tr.d - JD) <= DERAIL_WIN) {
      g.trains.splice(i, 1); g.derails++; g.lives--; g.flash = 0.8;
      g.msg = 'derailed on the points';
      if (g.lives <= 0) { g.over = true; g.reason = 'out of lives'; }
      g.points = g.points === 'U' ? 'D' : 'U';
      return true;
    }
  }
  g.points = g.points === 'U' ? 'D' : 'U';
  g.msg = g.points === 'U' ? 'points: top' : 'points: bottom';
  return true;
}

function posOf(tr) {
  if (tr.d <= JD) {
    var t = tr.d / JD;
    return { x: P0.x + (J.x - P0.x) * t, y: P0.y, a: 0 };
  }
  var to = END[tr.route || tr.dest];
  var u = Math.min(1, (tr.d - JD) / SEG);
  return { x: J.x + (to.x - J.x) * u, y: J.y + (to.y - J.y) * u, a: Math.atan2(to.y - J.y, to.x - J.x) };
}

function verdict(g) {
  if (!g.over) return '';
  var how = g.reason === 'time' ? 'the shift ends' : 'the signal box closes';
  return how + ': ' + g.score + ' delivered, ' + g.misroutes + ' wrong exits, ' + g.derails + ' derailed. ' +
    (g.score >= 20 ? 'a proper signalman. snack: SHORTBREAD, earned.' :
     g.score >= 10 ? 'busy box. snack: SHORTBREAD, still warm.' :
     'the points did not agree with the trains. R to try again.');
}

// ---- browser side ----
if (typeof document !== 'undefined') {
  var cv = document.getElementById('c'), ctx = cv.getContext('2d');
  var g = newGame(), last = performance.now();

  function drawRail(a, b, active) {
    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
    ctx.lineWidth = active ? 7 : 4; ctx.strokeStyle = active ? '#2d2a26' : '#c9bca9';
    ctx.lineCap = 'round'; ctx.stroke();
  }

  function render() {
    ctx.clearRect(0, 0, 480, 300);
    if (g.flash > 0) { ctx.fillStyle = 'rgba(220,38,38,' + (g.flash * 0.25).toFixed(3) + ')'; ctx.fillRect(0, 0, 480, 300); }
    drawRail(P0, J, true);
    drawRail(J, END.U, g.points === 'U');
    drawRail(J, END.D, g.points === 'D');
    ctx.fillStyle = '#2d2a26'; ctx.font = '12px system-ui'; ctx.fillText('top', 400, 50); ctx.fillText('bottom', 396, 262);
    ctx.fillStyle = g.points === 'U' ? '#3b82f6' : '#f97316';
    ctx.beginPath(); ctx.arc(J.x, J.y, 6, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#2d2a26'; ctx.font = 'bold 12px system-ui';
    ctx.fillText('points: ' + (g.points === 'U' ? 'top' : 'bottom'), J.x - 26, J.y + 22);
    for (var i = 0; i < g.trains.length; i++) {
      var tr = g.trains[i], p = posOf(tr);
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a);
      ctx.fillStyle = tr.wrong ? '#b91c1c' : '#5b4a3c';
      ctx.fillRect(-14, -6, 26, 12);
      ctx.fillStyle = tr.dest === 'U' ? '#3b82f6' : '#f97316';
      ctx.beginPath(); ctx.arc(12, 0, 3.5, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    }
    ctx.fillStyle = '#2d2a26'; ctx.font = '13px system-ui';
    ctx.fillText(g.msg, 12, 288);
    if (!g.started) { ctx.font = 'bold 18px system-ui'; ctx.fillText('click or space to start', 120, 150); }
    if (g.over) {
      ctx.fillStyle = 'rgba(251,246,236,0.92)'; ctx.fillRect(40, 90, 400, 120);
      ctx.fillStyle = '#2d2a26'; ctx.font = 'bold 18px system-ui';
      ctx.fillText('delivered ' + g.score, 60, 125);
      ctx.font = '13px system-ui';
      wrapText(verdict(g), 60, 150, 360, 17);
      ctx.fillText('press R', 60, 200);
    }
    document.getElementById('score').textContent = 'delivered ' + g.score;
    document.getElementById('lives').textContent = 'lives ' + '●'.repeat(Math.max(0, g.lives)) + '○'.repeat(Math.max(0, 3 - g.lives));
    document.getElementById('time').textContent = Math.ceil(g.timeLeft) + 's';
  }

  function wrapText(s, x, y, w, lh) {
    var words = s.split(' '), line = '';
    for (var i = 0; i < words.length; i++) {
      var test = line + words[i] + ' ';
      if (ctx.measureText(test).width > w && line) { ctx.fillText(line, x, y); line = words[i] + ' '; y += lh; }
      else line = test;
    }
    ctx.fillText(line, x, y);
  }

  function frame(now) {
    var dt = Math.min(0.05, (now - last) / 1000); last = now;
    step(g, dt);
    render();
    requestAnimationFrame(frame);
  }

  function act() {
    if (g.over) return;
    if (!g.started) { g.started = true; g.msg = 'points: top'; return; }
    press(g);
  }

  cv.addEventListener('pointerdown', function (e) { e.preventDefault(); act(); });
  document.addEventListener('keydown', function (e) {
    if (e.code === 'Space') { e.preventDefault(); if (!e.repeat) act(); }
    if (e.key === 'r' || e.key === 'R') { g = newGame(); }
  });
  requestAnimationFrame(frame);
}
