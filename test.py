#!/usr/bin/env python3
# Plays index.html in a browser: a simple pilot crosses many places, one that never plays doesn't. Pictures into the folder given.
import pathlib, sys
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent; out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/wasen"); out.mkdir(exist_ok=True)
PILOT = """([n, stop, skill, lv = 0, keep = 0]) => { const f = wasen; f.hold(true); if (!keep) f.go(n, lv); const G0 = f.G; if (f.G.c) { f.G.c.seen = 0; } let next = 0, fk = '', F;
  const NX = 60, NY = 22, cell = (x, y) => Math.max(0, Math.min(NY - 1, Math.round((y - 57) / 2.75))) * NX + Math.max(0, Math.min(NX - 1, Math.round(x / 3)));
  const field = (tx, ty) => { const D = Array(NX * NY).fill(1e4), Q = [cell(tx, ty)]; D[Q[0]] = 0;                    // how far by water, round the rocks
    while (Q.length) { const c = Q.shift(), cx = c % NX, cy = c / NX | 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const X = cx + i, Y = cy + j; if (X < 3 || X >= NX || Y < 0 || Y >= NY) continue;
      const x = X * 3, y = 57 + Y * 2.75; const near = f.P.rocks.some(o => Math.hypot(x - o.x, (y - o.y) * 2) < o.w + 8) || x + f.BOW > f.line(y) && (y < f.P.gate + f.LO || y > f.P.gate + f.HI), d = D[c] + Math.hypot(i * 3, j * 5.5) * (near ? 5 : 1), k = Y * NX + X; if (d < D[k] - .01) { D[k] = d; Q.push(k); } } } return D; };
  const look = (c, r) => { const G = f.G, P = f.P; let { x, y, vx, vy } = G, bad = 0, got = 0, close = 1e9;   // three seconds on, with this note
    const l = P.lamps.find(l => !l.got && l.x > G.x - 25), tx = l ? l.x : 162, ty = l ? l.y : P.gate + 1.5, key = tx + ',' + ty; if (key !== fk) { fk = key; F = field(tx, ty); } let pend = G.drops.filter(d => !d.hit).map(d => ({ x: d.x, y: d.y, r: d.r })).concat(G.later.map(d => ({ x: d.x, y: d.y, r: -.28 - (d.t - G.clock) })));
    if (c >= 0) pend.push({ x: f.colX(c), y: f.rowY[r], r: -.28 }), G.lv === 3 && pend.push({ x: f.colX(c), y: f.rowY[r], r: -.28 - f.AFTER });
    const L = f.LV[G.lv], still = L.notes ? 120 : 60;
    for (let i = 0; i < still; i++) { const dt = .05, k = Math.exp(-f.DRAG(G.lv) * dt);
      for (const d of pend) { d.r += dt * (d.r < 0 ? 1 : f.SPEED); const dx = x - d.x, dy = (y - d.y) * 2, q = Math.hypot(dx, dy); if (!d.h && d.r >= q) { d.h = 1; const R = f.reach(1); if (q < R && q > 1) { const j = f.push(1) * (1 - q / R * .75); vx += dx / q * j; vy += dy / q * j * f.TURN; } } }
      vy += (P.gate + 1.5 - y) * .45 * Math.max(0, Math.min(1, (x - 122) / 20)) * dt; vx *= k; vy *= k; x += (vx + L.wind(G.t + i * dt)) * dt; y += vy * dt; y = Math.max(65, Math.min(105, y)); x = Math.max(11, x);
      if (x + f.BOW > f.line(y) && x < f.line(y) && (y < P.gate + f.LO || y > P.gate + f.HI)) { x = f.line(y) - f.BOW; if (vx > 3) bad += .3; vx = -Math.abs(vx) * .6 - 2; }
      for (const o of P.rocks) if (Math.hypot(x - o.x, (y - o.y) * 2) < o.w + 6) bad += .2;
      const d = F[cell(x, y)]; if (G.c && ((x - G.c.x) / 24) ** 2 + ((y - G.c.y) / 9) ** 2 < 1 && G.c.mode !== 'happy' && i < 30) bad += .02;
      if (i > 24) close = Math.min(close, d + i * .3); }
    return -close - bad * 25; };
  for (let i = 0; i < 60 * 150 && f.G === G0 && f.G.mode !== 'over'; i++) {
    if (stop && f.G.t > stop) break;
    if (i >= next) { next = i + skill; let b = [-1, 0], bs = look(-1, 0) + (f.G.mode === 'ready' ? -999 : f.LV[f.G.lv].notes ? (Math.hypot(f.G.vx, f.G.vy) > 6 || f.G.drops.some(d => !d.hit) ? 999 : -50) : .5);
      for (let r = 0; r < 3; r++) for (let c = 0; c < 10; c++) { const s = look(c, r); if (s > bs) { bs = s; b = [c, r]; } }
      if (b[0] >= 0) f.play(b[0], b[1], 1); }
    f.step(1 / 60);
  }
  f.draw(); return [f.G !== G0 ? 'LANDED' : G0.why || G0.mode, G0.lamps, G0.planks, +G0.t.toFixed(1), G0.rec.length]; }"""
# the same pilot on an FM-1's 27 keys, over MIDI
KEYS = """([n, stop, skill, lv = 0, keep = 0]) => { const f = wasen; f.hold(true); if (!keep) f.go(n, lv); const G0 = f.G; if (f.G.c) { f.G.c.seen = 0; } let next = 0, fk = '', F;
  const NX = 60, NY = 22, cell = (x, y) => Math.max(0, Math.min(NY - 1, Math.round((y - 57) / 2.75))) * NX + Math.max(0, Math.min(NX - 1, Math.round(x / 3)));
  const field = (tx, ty) => { const D = Array(NX * NY).fill(1e4), Q = [cell(tx, ty)]; D[Q[0]] = 0;                    // how far by water, round the rocks
    while (Q.length) { const c = Q.shift(), cx = c % NX, cy = c / NX | 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const X = cx + i, Y = cy + j; if (X < 3 || X >= NX || Y < 0 || Y >= NY) continue;
      const x = X * 3, y = 57 + Y * 2.75; const near = f.P.rocks.some(o => Math.hypot(x - o.x, (y - o.y) * 2) < o.w + 8) || x + f.BOW > f.line(y) && (y < f.P.gate + f.LO || y > f.P.gate + f.HI), d = D[c] + Math.hypot(i * 3, j * 5.5) * (near ? 5 : 1), k = Y * NX + X; if (d < D[k] - .01) { D[k] = d; Q.push(k); } } } return D; };
  const NOTE = [...Array(27).keys()].map(i => 53 + i), spot = n => { const k = n - 53, far = [1, 3, 5, 8, 10, 13, 15, 17, 20, 22, 25].includes(k); return [f.keyX(k), far ? 62 : 108]; };
  const look = (c, r) => { const G = f.G, P = f.P; let { x, y, vx, vy } = G, bad = 0, got = 0, close = 1e9;   // three seconds on, with this note
    const l = P.lamps.find(l => !l.got && l.x > G.x - 25), tx = l ? l.x : 162, ty = l ? l.y : P.gate + 1.5, key = tx + ',' + ty; if (key !== fk) { fk = key; F = field(tx, ty); } let pend = G.drops.filter(d => !d.hit).map(d => ({ x: d.x, y: d.y, r: d.r })).concat(G.later.map(d => ({ x: d.x, y: d.y, r: -.28 - (d.t - G.clock) })));
    if (c >= 0) pend.push({ x: spot(c)[0], y: spot(c)[1], r: -.28 }), G.lv === 3 && pend.push({ x: spot(c)[0], y: spot(c)[1], r: -.28 - f.AFTER });
    const L = f.LV[G.lv], still = L.notes ? 120 : 60;
    for (let i = 0; i < still; i++) { const dt = .05, k = Math.exp(-f.DRAG(G.lv) * dt);
      for (const d of pend) { d.r += dt * (d.r < 0 ? 1 : f.SPEED); const dx = x - d.x, dy = (y - d.y) * 2, q = Math.hypot(dx, dy); if (!d.h && d.r >= q) { d.h = 1; const R = f.reach(G.lv === 4 ? 3.3 : 2); if (q < R && q > 1) { const j = f.push(G.lv === 4 ? 3.3 : 2) * (1 - q / R * .75); vx += dx / q * j; vy += dy / q * j * f.TURN; } } }
      vy += (P.gate + 1.5 - y) * .45 * Math.max(0, Math.min(1, (x - 122) / 20)) * dt; vx *= k; vy *= k; x += (vx + L.wind(G.t + i * dt)) * dt; y += vy * dt; y = Math.max(65, Math.min(105, y)); x = Math.max(11, x);
      if (x + f.BOW > f.line(y) && x < f.line(y) && (y < P.gate + f.LO || y > P.gate + f.HI)) { x = f.line(y) - f.BOW; if (vx > 3) bad += .3; vx = -Math.abs(vx) * .6 - 2; }
      for (const o of P.rocks) if (Math.hypot(x - o.x, (y - o.y) * 2) < o.w + 6) bad += .2;
      const d = F[cell(x, y)]; if (G.c && ((x - G.c.x) / 24) ** 2 + ((y - G.c.y) / 9) ** 2 < 1 && G.c.mode !== 'happy' && i < 30) bad += .02;
      if (i > 24) close = Math.min(close, d + i * .3); }
    return -close - bad * 25; };
  for (let i = 0; i < 60 * 150 && f.G === G0 && f.G.mode !== 'over'; i++) {
    if (stop && f.G.t > stop) break;
    if (i >= next) { next = i + skill; let b = [-1, 0], bs = look(-1, 0) + (f.G.mode === 'ready' ? -999 : f.LV[f.G.lv].notes ? (Math.hypot(f.G.vx, f.G.vy) > 6 || f.G.drops.some(d => !d.hit) ? 999 : -50) : .5);
      for (const n of NOTE) { const s = look(n, 0); if (s > bs) { bs = s; b = [n, 0]; } }
      if (b[0] >= 0) f.midi(b[0], 100); }
    f.step(1 / 60);
  }
  f.draw(); return [f.G !== G0 ? 'LANDED' : G0.why || G0.mode, G0.lamps, G0.planks, +G0.t.toFixed(1), f.runs[lv] && f.G !== G0 ? f.runs[lv].notes.length : G0.rec.length]; }"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1100, "height": 860}, color_scheme="dark"); bad = []
    pg.on("pageerror", lambda e: bad.append(str(e))); pg.on("console", lambda m: m.type == "error" and "ERR_" not in m.text and bad.append(m.text))
    pg.goto((here / "index.html").resolve().as_uri()); pg.wait_for_timeout(300); pg.screenshot(path=out / "ready.png")
    names = ["MOSS", "HERON", "LOW TIDE", "KASA", "SALT", "PLUM RAIN", "DRIFT", "OXBOW", "REEDS", "INLAND", "SLOW BELL", "KITE", "FERRY", "STILL", "EMBER", "WREN"]
    lv_won = []
    for lv in range(5):
        res = [pg.evaluate(PILOT, [n, 0, 36, lv]) for n in names]; ok_ = [r for r in res if r[0] == "LANDED"]; lv_won.append(len(ok_))
        print("level", lv + 1, "landed", len(ok_), "of 16; seconds", sorted(r[3] for r in ok_), "notes", sorted(r[4] for r in ok_), "lost:", [(n, r) for n, r in zip(names, res) if r[0] != "LANDED"])
        pg.evaluate(PILOT, ["KASA", 7, 36, lv]); pg.screenshot(path=out / f"level{lv + 1}.png")
    won = min(lv_won)
    idle = pg.evaluate("() => { const f = wasen; f.go('MOSS'); f.play(0, 1, 1); for (let i = 0; i < 60 * 70; i++) f.step(1 / 60); return f.G.lv + f.G.why }"); print("one note only:", idle)
    # the rocks: over many places, how far they spread from far to near, and never in a row; lanterns clear of them
    sp = pg.evaluate("""() => { const f = wasen, o = []; for (let i = 0; i < 400; i++) for (const lv of [0, 1, 2, 3]) { f.go('P' + i, lv); const y = f.P.rocks.map(r => r.y); o.push([Math.max(...y) - Math.min(...y), Math.min(...f.P.lamps.map(l => Math.min(...f.P.rocks.map(r => Math.hypot(l.x - r.x, (l.y - r.y) * 2) - r.w))))]); } return o }""")
    print("rocks: smallest spread", round(min(q[0] for q in sp)), "of 48, middling", round(sorted(q[0] for q in sp)[len(sp) // 2]), "| lanterns' least clearance", round(min(q[1] for q in sp)))
    # the torii: a boat sent straight at it from any height either goes between the posts or doesn't count, and is never stuck there
    gate = pg.evaluate("""() => { const f = wasen, out = []; f.hold(true);
      for (const n of ['MOSS', 'KASA', 'KITE', 'SALT']) for (let y = 65; y <= 105; y += 2) { f.go(n, 0); f.play(0, 0, 1); f.P.rocks.length = 0; const G = f.G; G.drops = []; G.x = 120; G.y = y; G.vx = 26; let ok = 1, hit = 0, i = 0;
        for (; i < 60 * 60 && f.G === G; i++) { const v = G.vx; f.step(1 / 60); if (f.G === G) { if (v > 3 && G.vx < 0) hit = 1; const d = G.y - f.P.gate; if (G.x + f.BOW > f.line(G.y) + .01 && (d < f.LO - .01 || d > f.HI + .01)) ok = 0; } }
        out.push([ok, hit, f.G !== G ? 1 : 0]); }
      return out }"""); print("torii: clean", all(g[0] for g in gate), "knocked", sum(g[1] for g in gate), "through first time", sum(1 - g[1] for g in gate), "of", len(gate), "got through in the end", sum(g[2] for g in gate))
    for lv in range(5):
        res = [pg.evaluate(KEYS, [n, 0, 36, lv]) for n in names]; ok_ = [r for r in res if r[0] == "LANDED"]; lv_won.append(len(ok_))
        print("by MIDI, level", lv + 1, "landed", len(ok_), "of 16; seconds", sorted(r[3] for r in ok_)[len(ok_) // 2:][:1], "notes", sorted(r[4] for r in ok_)[len(ok_) // 2:][:1], "lost:", [(n, r) for n, r in zip(names, res) if r[0] != "LANDED"])
    won = min(lv_won)
    md = pg.evaluate("""() => { const f = wasen, o = {}; f.go('MOSS', 0); f.midi(53, 100); f.midi(79, 100); const a = f.G.rec.filter(q => !q.s); o.white = [a[0].x, a[0].y]; o.chord = [f.G.rec.length, f.drops()];
      f.go('MOSS', 0); f.midi(54, 100); o.black = [f.G.rec[0].x, f.G.rec[0].y]; f.midi(91, 100); o.span = f.span; f.midi(53, 100); o.back = f.span;
      f.go('MOSS', 1); o.key = [...Array(12).keys()].map(i => f.snap(60 + i)); return o }"""); print("keys:", md)
    # the capybara: never still, whatever it is doing; it comes to a note, and only then pushes
    cb = pg.evaluate("""() => { const f = wasen, o = []; f.hold(true);
      for (const n of ['MOSS', 'KASA', 'KITE', 'SALT', 'WREN']) { f.go(n, 1); const G = f.G, c = G.c; let still = 0, x = c.x, y = c.y, worst = 0, seen = new Set(); const run = s => { for (let i = 0; i < s * 60; i++) { f.step(1 / 60); if (i % 60 === 59) { const d = Math.hypot(c.x - x, c.y - y); still = d < 1 ? still + 1 : 0; worst = Math.max(worst, still); x = c.x; y = c.y; seen.add(Math.round(c.x / 20) + ',' + Math.round(c.y / 12)); } } };
        run(60); const x0 = G.x, places = seen.size, w0 = worst; f.midi(53, 100); G.x = 16; const d0 = Math.hypot(c.x - 9, (c.y - 108) * 2); G.x = 140; G.vx = G.vy = 0; run(4); const d1 = Math.hypot(c.x - 9, (c.y - 108) * 2); o.push([w0, places, x0 === 16, d1 < d0]); }
      return o }"""); print("capybara: [longest still, places visited, boat untouched before the first note, comes to a note]", cb)
    # a whole journey, then all of it played back
    way = [pg.evaluate(PILOT, ["KITE", 0, 36, 0])[0]]
    for lv in range(1, 5):
        pg.evaluate("() => { for (let i = 0; i < 70; i++) wasen.step(1 / 60); wasen.draw() }"); pg.screenshot(path=out / f"scroll{lv}.png")
        pg.evaluate("() => { while (wasen.S) wasen.step(1 / 60) }")
        for go in range(4):
            way.append(pg.evaluate(PILOT, ["KITE", 0, 36, lv, 1])[0])
            if way[-1] == "LANDED": break
            pg.evaluate("() => wasen.load(wasen.G.lv)")
    print("journey:", way)
    seen = pg.evaluate("() => { const f = wasen, s = []; for (let i = 0; i < 60 * 400; i++) { f.step(1 / 60); if (!f.S && s[s.length - 1] !== f.G.lv) s.push(f.G.lv); if (s.length > 6) break } f.draw(); return s }"); print("played back:", seen)
    lit = pg.evaluate("() => wasen.runs.map(u => [u.lamps, u.P.hung])"); print("lanterns brought, lit:", lit)
    pg.evaluate("() => { for (let i = 0; i < 500; i++) wasen.step(1 / 60); wasen.draw() }"); pg.screenshot(path=out / "back.png")
    # a pretend FM-1, plugged in after the page asked
    mp = b.new_page(color_scheme="dark"); mp.on("pageerror", lambda e: bad.append(str(e)))
    mp.add_init_script("""const M = { inputs: new Map() }; Object.defineProperty(navigator, 'requestMIDIAccess', { value: async () => M }); window.plug = () => { M.inputs.set('1', { name: 'FM-1', state: 'connected' }); M.onstatechange(); }; window.key = (n, v) => M.inputs.get('1').onmidimessage({ data: [0x90, n, v] });""")
    mp.goto((here / "index.html").resolve().as_uri()); mp.wait_for_timeout(200); mp.click("#midi"); mp.wait_for_timeout(100); w0 = mp.inner_text("#say"); mp.evaluate("plug()"); w1 = mp.inner_text("#say"); mp.wait_for_timeout(100); mp.screenshot(path=out / "midi.png")
    mp.evaluate("key(60, 100)"); mp.evaluate("key(60, 0)"); mp.wait_for_timeout(300); mk = mp.evaluate("() => [wasen.G.mode, wasen.G.rec.length]"); print("MIDI:", w0, "|", w1, "|", mk, "| in key shown:", mp.is_visible("#inkey"))
    pg.evaluate("() => { wasen.hold(false); wasen.go('KITE') }"); pg.locator("#sea").click(position={"x": 60, "y": 420}); pg.keyboard.press("d"); pg.keyboard.press("Shift+KeyX"); pg.wait_for_timeout(200)
    k = pg.evaluate("() => wasen.G.rec.length"); print("hands:", k)
    ph = b.new_page(viewport={"width": 360, "height": 740}, color_scheme="light", has_touch=True, is_mobile=True); ph.goto((here / "index.html").resolve().as_uri()); ph.wait_for_timeout(300)
    ph.locator("#sea").tap(position={"x": 30, "y": 160}); ph.wait_for_timeout(500); ph.screenshot(path=out / "phone.png"); print("phone:", ph.evaluate("() => [wasen.G.rec.length, document.documentElement.scrollWidth]"))
    pg.evaluate("() => { wasen.go('MOSS', 2); document.querySelector('footer a').focus() }"); pg.keyboard.press("Shift"); en = pg.evaluate("() => { const a = document.querySelector('footer a'); a.addEventListener('click', e => e.preventDefault()); wasen.play(0, 1, 1); const G = wasen.G; a.dispatchEvent(new KeyboardEvent('keydown', { code: 'Enter', key: 'Enter', bubbles: true })); return wasen.G === G }"); print("Enter on a link leaves the game alone:", en)
    print("errors:", bad); ok = not bad and en and mk == ['play', 1] and 'FM-1' in w1 and md['chord'] == [2, 1] and md['white'][1] == 108 and md['black'][1] == 62 and md['span'] == 65 and md['back'] == 53 and idle == "0" and k >= 2 and all(q[0] <= 2 and q[1] >= 6 and q[2] and q[3] for q in cb) and min(q[0] for q in sp) > 15 and all(g[0] and g[2] for g in gate) and won >= 13 and seen == [0, 1, 2, 3, 4, 0, 1] and all(a == b for a, b in lit) and sum(a for a, _ in lit) > 5; print("OK" if ok else "NOT OK"); sys.exit(not ok)
