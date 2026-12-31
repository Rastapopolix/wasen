#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# docs/share.png, shown where a link to the game is shared: 1200 x 630, the Tessera family's layout, its picture drawn by the game (needs Playwright).
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent; out = here / "docs/share.png"
PLACE = sys.argv[1] if len(sys.argv) > 1 else "HERON"
SCENE = """(n) => { const f = wasen; f.hold(true); f.go(n, 2); if (document.getElementById('keys').getAttribute('aria-pressed') === 'true') document.getElementById('keys').click();
  const G = f.G, P = f.P; f.play(0, 1, 1); G.drops = []; G.far = 150; for (let i = 0; i < 400; i++) { G.x = 118; G.y = P.gate + 1; G.vx = G.vy = 0; f.step(1 / 60); }
  G.quiet = 0; G.mist = 0; G.drops = []; P.lamps[0].got = P.lamps[2].got = true; P.lamps[1].got = false; G.lamps = 2; G.planks = 3; G.flash = 0; G.x = 118; G.y = P.gate + 1;
  G.drops.push({ x: 90, y: P.gate + 1, r: 15, v: 1, row: 2, hit: true }); f.draw(); return document.getElementById('sea').toDataURL(); }"""
b64 = lambda p: base64.b64encode((here / p).read_bytes()).decode()
tile = lambda x, y, on: f'<rect x="{x}" y="{y}" width="16" height="16" fill="{"#f0f0f0" if on else "none"}" stroke="#f0f0f0" stroke-width="4"/>'
mark = '<svg width="108" height="68" viewBox="0 0 108 68">' + "".join(tile(c * 24 + 2, r * 24 + 2, 0) for r in range(3) for c in range(3)) + tile(84, 44, 1) + "</svg>"   # the firmwares' nine; the game a loose tile
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(color_scheme="dark"); g.goto((here / "index.html").resolve().as_uri()); g.wait_for_timeout(200); pic = g.evaluate(SCENE, PLACE); g.close()
    g = b.new_page(viewport={"width": 1200, "height": 630})
    g.set_content(f"""<style>@font-face{{font-family:M;src:url(data:font/woff;base64,{b64("src/tessera-mono.woff")})}}body{{margin:0;background:#000;color:#f4eedc;font-family:M;white-space:nowrap}}body>*{{position:absolute;margin:0;left:620px}}</style>
<div style="left:60px;top:75px;width:480px;height:480px;overflow:hidden"><img src="{pic}" style="position:absolute;left:-240px;top:0;width:720px;height:480px;image-rendering:pixelated"></div>
<h1 style="top:142px;font-size:128px;line-height:128px;font-weight:400;color:#f0f0f0">WASEN</h1>
<p style="top:290px;font-size:32px;line-height:44px">STEER A BOAT WITH<br>THE NOTES YOU PLAY</p>
<div style="bottom:60px;display:flex;align-items:center;gap:20px;font-size:24px;color:#f0f0f0">{mark}<span>TESSERA FAMILY</span></div>""")
    g.wait_for_timeout(300); g.screenshot(path=out); b.close()
