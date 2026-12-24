/* Oynanabilir tahta. Hamlelerin sonucu boards.js içindedir; burası yalnız oynatır. */
{
  const root = document.querySelector('.game');
  const T = JSON.parse(root.dataset.text);
  const stage = root.querySelector('.stage'), grid = root.querySelector('.grid');
  const count = root.querySelector('.hud strong'), tip = root.querySelector('.hud span');
  const end = root.querySelector('.end');
  const DIRS = [[1, 0], [0, 1], [-1, 0], [0, -1]], KEYS = {ArrowRight: 0, ArrowDown: 1, ArrowLeft: 2, ArrowUp: 3};
  const TICK = 105, calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const wait = ms => new Promise(done => setTimeout(done, ms));
  let index = 0, board, w, h, blocks, busy = false, drag = null, selected = null, round = 0;

  // boards.js: D domino, B bomba, R döner, I buz, <>^v ok. Resim sırası blocks.webp ile aynıdır.
  const sprite = (c, x, y) => c === 'D' ? (x * 3 + y * 5) % 3 : {B: 3, '>': 4, v: 5, '<': 6, '^': 7, R: 8, I: 9, i: 10}[c];
  const show = (el, n) => { el.style.backgroundPosition = n * 10 + '% 0'; };
  const place = (el, x, y) => { el.style.left = `calc(var(--c)*${x})`; el.style.top = `calc(var(--c)*${y})`; };

  function load(next) {
    index = next; round++; busy = false; selected = null; end.hidden = true;
    board = TEK_BOARDS[index];
    const [size, cells] = board.code.split(':'); [w, h] = size.split('x').map(Number);
    grid.style.setProperty('--w', w); grid.style.setProperty('--h', h); grid.style.setProperty('--m', Math.max(w, h));
    grid.replaceChildren(); blocks = {};
    for (let i = 0; i < w * h; i++) { const cell = document.createElement('i'); place(cell, i % w, i / w | 0); grid.append(cell); }
    [...cells].forEach((c, i) => {
      if (c === '.') return;
      const x = i % w, y = i / w | 0, el = document.createElement('button');
      el.className = 'blk'; el.type = 'button'; el.dataset.x = x; el.dataset.y = y; el.dataset.c = c;
      el.setAttribute('aria-label', T.cell.replace('{b}', T.names[c]).replace('{r}', y + 1).replace('{c}', x + 1));
      place(el, x, y); show(el, sprite(c, x, y)); grid.append(el); blocks[x + ',' + y] = el;
    });
    count.textContent = `0 / ${board.total}`; tip.textContent = T.tip;
    if (index === 0 && round === 1 && !calm) hint();
  }

  // İlk tahtada parmağın ne yapacağını gösterir; en iyi hamleyi söylemez.
  function hint() {
    const key = Object.keys(board.moves).filter(k => !k.endsWith('4')).sort((a, b) => board.moves[a][0] - board.moves[b][0])[0];
    const [x, y, d] = key.split(',').map(Number), hand = document.createElement('div');
    hand.className = 'hand'; place(hand, x + .25, y + .25);
    hand.style.setProperty('--hx', `calc(var(--c)*${DIRS[d][0] * .9})`); hand.style.setProperty('--hy', `calc(var(--c)*${DIRS[d][1] * .9})`);
    grid.append(hand);
  }

  function burst(x, y, color, size) {
    const el = document.createElement('div'); el.className = 'fx';
    el.style.cssText = `width:var(--c);height:var(--c);background:${color}`; place(el, x, y); grid.append(el);
    el.animate([{transform: 'scale(.3)', opacity: .9}, {transform: `scale(${size})`, opacity: 0}], {duration: 380, easing: 'ease-out'}).onfinish = () => el.remove();
  }
  function leave(el, frames, ms) {
    el.style.zIndex = 2;
    el.animate(frames, {duration: ms, easing: 'cubic-bezier(.4,0,.7,1)', fill: 'forwards'}).onfinish = () => el.remove();
  }

  async function play(x, y, d) {
    const move = board.moves[`${x},${y},${d}`];
    if (!move) { refuse(x, y, d); return; }
    busy = true; grid.querySelector('.hand')?.remove(); blocks[x + ',' + y].classList.remove('sel');
    const mine = round, [cleared, ...events] = move;
    let gone = 0, now = 0;
    tip.textContent = '';
    for (const [kind, t, ex, ey, dx, dy] of events) {
      if (t > now && !calm) { await wait((t - now) * TICK); if (mine !== round) return; }
      now = t;
      const key = ex + ',' + ey, el = blocks[key];
      if (kind === 6) { if (!calm) shot(ex, ey, dx, dy); continue; }
      if (kind === 7) { if (!calm) burst(ex, ey, '#95c1bd66', .7); continue; }
      if (!el) continue;
      if (kind === 4) { show(el, 10); if (!calm) el.animate([{transform: 'translateX(-4px)'}, {transform: 'translateX(4px)'}, {transform: 'none'}], 160); continue; }
      delete blocks[key]; gone++; count.textContent = `${gone} / ${board.total}`;
      if (calm) { el.remove(); continue; }
      if (kind === 0) leave(el, [{transform: 'none'}, {transform: `translate(${dx * 34}%,${dy * 34}%) rotate(${(dx || dy) * 84}deg)`, opacity: 1, offset: .6}, {transform: `translate(${dx * 38}%,${dy * 38}%) rotate(${(dx || dy) * 90}deg)`, opacity: 0}], 420);
      if (kind === 1) leave(el, [{transform: 'none'}, {transform: 'rotate(120deg) scale(1.15)', opacity: 1, offset: .5}, {transform: 'rotate(240deg) scale(.2)', opacity: 0}], 420);
      if (kind === 2) { burst(ex, ey, '#ff5a4e', 3); burst(ex, ey, '#ffc43d', 1.9); leave(el, [{transform: 'scale(1.35)'}, {transform: 'scale(.1)', opacity: 0}], 200); stage.animate([{transform: 'translate(3px,-3px)'}, {transform: 'translate(-3px,2px)'}, {transform: 'none'}], 170); }
      if (kind === 3) leave(el, [{transform: 'none'}, {transform: `translate(${dx * 60}%,${dy * 60}%) scale(.55)`, opacity: 0}], 230);
      if (kind === 5) { burst(ex, ey, '#a8e4f7', 1.5); leave(el, [{transform: 'scale(1.1)'}, {transform: 'scale(.4) rotate(20deg)', opacity: 0}], 260); }
    }
    await wait(calm ? 0 : 520); if (mine === round) finish(cleared);
  }

  function shot(x, y, dx, dy) {
    const el = document.createElement('div'); el.className = 'fx';
    el.style.cssText = 'width:calc(var(--c)*.3);height:calc(var(--c)*.3);background:#ffc43d;box-shadow:0 0 12px #ffc43d'; place(el, x + .35, y + .35); grid.append(el);
    el.animate([{transform: `translate(${-dx * 330}%,${-dy * 330}%)`}, {transform: 'none'}], TICK).onfinish = () => el.remove();
  }

  function refuse(x, y, d) {
    const el = blocks[x + ',' + y]; if (!el) return;
    tip.textContent = el.dataset.c === 'I' ? T.ice : T.swipe;
    if (!calm) el.animate([{transform: 'translateX(-5px)'}, {transform: 'translateX(5px)'}, {transform: 'translateX(-3px)'}, {transform: 'none'}], 220);
    selected?.classList.remove('sel'); if (d === 4 && el.dataset.c !== 'I') { selected = el; el.classList.add('sel'); }
  }

  function finish(cleared) {
    const total = board.total, left = total - cleared;
    const stars = !left ? 3 : cleared * 10 >= total * 9 ? 2 : cleared * 10 >= total * 7 ? 1 : 0;
    end.querySelectorAll('.stars svg').forEach((s, i) => s.classList.toggle('on', i < stars));
    end.querySelector('.stamp').hidden = !!left;
    end.querySelector('p').textContent = !left ? T.perfect : left === 1 ? T.one : T.many.replace('{n}', left);
    end.hidden = false; count.textContent = `${cleared} / ${total}`;
    end.querySelector(left ? '.again' : '.go').focus({preventScroll: true});
  }

  stage.addEventListener('pointerdown', e => {
    const el = e.target.closest('.blk'); if (!el || busy) return;
    drag = {x: e.clientX, y: e.clientY, el}; stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove', e => {
    if (!drag || busy) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (Math.hypot(dx, dy) < 22) return;
    const d = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 0 : 2) : (dy > 0 ? 1 : 3), {x, y} = drag.el.dataset;
    drag = null; play(+x, +y, d);
  });
  stage.addEventListener('pointerup', () => { if (drag && !busy) { const {x, y} = drag.el.dataset; drag = null; play(+x, +y, 4); } drag = null; });
  stage.addEventListener('pointercancel', () => { drag = null; });
  grid.addEventListener('keydown', e => {
    const el = e.target.closest('.blk'); if (!el || busy) return;
    const d = e.key in KEYS ? KEYS[e.key] : e.key === 'Enter' || e.key === ' ' ? 4 : -1;
    if (d < 0) return; e.preventDefault(); play(+el.dataset.x, +el.dataset.y, d);
  });
  root.querySelector('.again').addEventListener('click', () => load(index));
  root.querySelector('.go').addEventListener('click', () => load((index + 1) % TEK_BOARDS.length));
  load(0);
}
