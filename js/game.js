const $ = s => document.querySelector(s);
const map = $('#map');
let city, data, line, strokes = [], live = null, over = false;

/* ---------- stamps ---------- */
function stampArt(c) {
  const W = 400, H = 580, holes = [], nx = 17, ny = 25;
  for (let i = 0; i <= nx; i++) for (const y of [0, H]) holes.push([i * W / nx, y]);
  for (let i = 1; i < ny; i++) for (const x of [0, W]) holes.push([x, i * H / ny]);
  const id = c.name;
  const inside = c.ready ? `<g>${stamp(c)}</g><rect x="17" y="17" width="366" height="546" fill="none" stroke="${c.ink}" stroke-width="1" opacity=".5"/>
      <rect width="400" height="580" filter="url(#worn)" opacity=".22"/>` : `<text x="200" y="300" text-anchor="middle" font-family="Anton" font-size="46" fill="#8b867b">${c.name.toUpperCase()}</text>`;
  return `<svg viewBox="0 0 ${W} ${H}" aria-hidden="true"><defs><mask id="edge-${id}"><rect width="${W}" height="${H}" fill="#fff"/>${holes.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="7.5"/>`).join('')}</mask>
    <filter id="worn" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="8"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .84  0 0 0 -7 3.3"/></filter></defs>
    <g mask="url(#edge-${id})"><rect width="${W}" height="${H}" fill="${c.ready ? c.paper : '#dcd8ce'}"/>${inside}</g></svg>`;
}
for (const [id, c] of Object.entries(CITIES)) {
  const b = document.createElement('button');
  b.className = 'stamp'; b.disabled = !c.ready; b.innerHTML = stampArt(c);
  b.setAttribute('aria-label', c.ready ? `Play ${c.name}` : `${c.name}, not made yet`);
  b.onclick = () => { location.hash = id; };
  $('#stamps').append(b);
}

/* ---------- moving between the stamps and the game ---------- */
async function route() {
  const id = location.hash.slice(1), c = CITIES[id];
  $('#home').hidden = !!c?.ready; $('#game').hidden = !c?.ready;
  if (!c?.ready) { city = null; document.title = 'metro guesser'; return; }
  const m = await (await fetch(`maps/${id}.json`)).json();
  if (location.hash.slice(1) !== id) return;
  city = id; data = m; line = null;
  $('#game').style.setProperty('--ar', data.w / data.h);
  $('#game').className = id; $('#collage').innerHTML = c.collage;
  for (const el of document.querySelectorAll('[data-svg]')) fetch(el.dataset.svg).then(r => r.text()).then(t => { el.innerHTML = t; });
  document.title = `${c.name} · metro guesser`;
  newLine();
}
addEventListener('hashchange', route);
$('#back').onclick = () => { location.hash = ''; };

/* ---------- choosing a line: none repeats until the whole city has been drawn ---------- */
const bag = {};
function newLine() {
  const seen = bag[city] ??= [];
  if (seen.length >= data.lines.length) seen.length = 0;
  const left = data.lines.filter(l => !seen.includes(l.id) && l.id !== line?.id); // never the same line twice running
  line = left[Math.floor(Math.random() * left.length)];
  seen.push(line.id);
  strokes = []; live = null; over = false;
  $('#game').style.setProperty('--line', line.colour);
  $('#ask').innerHTML = `draw the <em class="${line.id === 'yellow' ? 'pale' : ''}">${line.name.toLowerCase()}</em>`;
  $('#left').textContent = `${seen.length}/${data.lines.length}`;
  $('#hint').textContent = line.extra.length ? `just the main stretch: ${line.ends.join(' to ')}` : '';
  $('#tools').hidden = false; $('#result').hidden = true;
  drawMap(); drawMine();
}

/* ---------- the map ---------- */
const px = n => n * data.w / Math.max(280, $('#mapbox').clientWidth); // screen pixels to map units
const pts = p => p.map(q => q.join()).join(' ');
function drawMap() {
  map.setAttribute('viewBox', `0 0 ${data.w} ${data.h}`);
  map.setAttribute('aria-label', `Blank map of ${CITIES[city].name}`);
  map.classList.remove('over');
  const size = px(innerWidth < 500 ? 11 : 13);
  map.innerHTML = `<rect width="${data.w}" height="${data.h}" fill="${data.land ? '#bfe0e2' : '#f3ecd9'}"/>
    <path d="${data.land}" fill="#f3ecd9"/>${data.near.map(d => `<path d="${d}" fill="#ebe2c9" stroke="#c9bd9c" stroke-width="${px(1)}"/>`).join('')}
    <path d="${data.city}" fill="#fffdf4" stroke="#8c7f66" stroke-width="${px(1.5)}"/>
    <path d="${data.water}" fill="#a9d6dc"/><path d="${data.river}" fill="none" stroke="#a9d6dc" stroke-width="${px(3)}"/>
    <g id="real"></g><g id="mine"></g>
    <g fill="#6d6353" font-size="${size}">${data.areas.map(([n, x, y]) => `<text x="${Math.min(data.w - size * n.length * .3, Math.max(size * n.length * .3, x))}" y="${y}">${n}</text>`).join('')}</g>`;
}
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
// Several strokes become one line: each new stroke joins on at whichever end is closer.
function joined() {
  return strokes.reduce((whole, s) => {
    if (!whole.length) return [...s];
    const a = whole[0], z = whole.at(-1), o = [[dist(z, s[0]), 0], [dist(z, s.at(-1)), 1], [dist(a, s.at(-1)), 2], [dist(a, s[0]), 3]].sort((p, q) => p[0] - q[0])[0][1];
    return o === 0 ? [...whole, ...s] : o === 1 ? [...whole, ...[...s].reverse()] : o === 2 ? [...s, ...whole] : [...[...s].reverse(), ...whole];
  }, []);
}
function drawMine() {
  const all = joined();
  $('#mine').innerHTML = (all.length ? `<polyline class="mine" points="${pts(all)}" stroke-width="${px(4)}"/>` : '') + '<polyline class="mine" id="live"/>';
  $('#undo').disabled = $('#clear').disabled = $('#done').disabled = !strokes.length;
}
const at = e => { const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(map.getScreenCTM().inverse()); return [Math.max(0, Math.min(data.w, p.x)), Math.max(0, Math.min(data.h, p.y))]; };
map.onpointerdown = e => {
  if (over || live || e.button) return;
  try { map.setPointerCapture(e.pointerId); } catch {}
  live = { id: e.pointerId, p: [at(e)] };
};
map.onpointermove = e => {
  if (!live || e.pointerId !== live.id) return;
  for (const m of e.getCoalescedEvents?.().length ? e.getCoalescedEvents() : [e]) { const q = at(m); if (dist(q, live.p.at(-1)) > px(2)) live.p.push(q); }
  const l = $('#live'); l.setAttribute('points', pts(live.p)); l.setAttribute('stroke-width', px(4));
};
map.onpointerup = map.onpointercancel = e => {
  if (!live || e.pointerId !== live.id) return;
  if (live.p.length > 2) strokes.push(live.p);
  live = null; drawMine();
};
$('#undo').onclick = () => { strokes.pop(); drawMine(); };
$('#clear').onclick = () => { strokes = []; drawMine(); };
addEventListener('keydown', e => { if ((e.metaKey || e.ctrlKey) && e.key === 'z' && city && !over && strokes.length) { e.preventDefault(); $('#undo').click(); } });

/* ---------- scoring ---------- */
function spread(p, n = 160) { // n points, evenly spaced along the line
  const d = [0]; for (let i = 1; i < p.length; i++) d.push(d[i - 1] + dist(p[i], p[i - 1]));
  const out = []; let j = 1;
  for (let i = 0; i < n; i++) {
    const t = d.at(-1) * i / (n - 1); while (j < p.length - 1 && d[j] < t) j++;
    const k = (t - d[j - 1]) / (d[j] - d[j - 1] || 1); out.push([p[j - 1][0] + (p[j][0] - p[j - 1][0]) * k, p[j - 1][1] + (p[j][1] - p[j - 1][1]) * k]);
  }
  return out;
}
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
function judge(mine, real) {
  const a = spread(mine), b = spread(real), r = [...b].reverse();
  const apart = q => mean(a.map((p, i) => dist(p, q[i]))), match = apart(b) <= apart(r) ? b : r; // point for point, either direction
  const along = apart(match);
  const near = (p, q) => mean(p.map(s => Math.min(...q.map(t => dist(s, t)))));
  const off = (along + near(a, b) + near(b, a)) / 3;
  const xs = real.map(p => p[0]), ys = real.map(p => p[1]);
  const size = Math.max(Math.hypot(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)), 300);
  const n = 30, links = spread(mine, n).map((p, i) => [p, spread(match, n)[i]]); // the thin lines showing how far off each part was
  return { km: along * data.kmPerUnit, links: match === r ? links.reverse() : links, score: Math.round(100 * Math.exp(-7 * Math.max(0, off / size - .006))) };
}
const ends = (p, colour) => [p[0], p.at(-1)].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${px(4.5)}" fill="#fff" stroke="${colour}" stroke-width="${px(2.5)}"/>`).join('');
$('#done').onclick = () => {
  const mine = joined(), { km, score, links } = judge(mine, line.path);
  over = true; map.classList.add('over');
  $('#real').innerHTML = line.extra.map(p => `<polyline class="real" points="${pts(p)}" stroke="${line.colour}" stroke-width="${px(4)}" stroke-dasharray="${px(2)} ${px(8)}"/>`).join('')
    + links.map(([p, q], i) => `<line class="link" x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="${line.colour}" stroke-width="${px(1.3)}" style="animation-delay:${(i / links.length * 1.4).toFixed(2)}s"/>`).join('')
    + `<polyline class="real grow" pathLength="1" points="${pts(line.path)}" stroke="${line.colour}" stroke-width="${px(6)}"/>`
    + line.stops.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${px(1.6)}" fill="#fff"/>`).join('')
    + ends(line.path, line.colour);
  $('#mine').innerHTML += ends(mine, '#1d1a1a');
  $('#hint').textContent = `${line.ends.join(' to ')}, ${line.km} km${line.extra.length ? ' (dotted: the rest of it)' : ''}`;
  $('#score b').textContent = score;
  const i = JOKES.findIndex(([top]) => score <= top), [top, joke] = JOKES[i];
  $('#joke').textContent = joke || `joke for ${i ? JOKES[i - 1][0] + 1 : 0}–${top}`;
  $('#joke').style.cssText = joke ? 'background:none;color:inherit;padding:0;line-height:1.2' : '';
  $('#off').textContent = `avg deviation ${100 - score}% (${km.toFixed(1)} km)`;
  $('#key span').textContent = 'real one';
  $('#tools').hidden = true; $('#result').hidden = false; $('#next').focus({ preventScroll: true });
};
$('#next').onclick = newLine;
addEventListener('resize', () => { if (city && !over) { drawMap(); drawMine(); } });
route();
