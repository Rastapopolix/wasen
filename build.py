#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# index.html from src/page.html: puts in Tessera's face (src/mo_font.h for the picture, src/tessera-mono.woff for the words)
# and the logo (src/icon.svg).
import base64, json, pathlib, re
here = pathlib.Path(__file__).parent; src = here / "src"
rows = re.findall(r"^\s*\{([\d, ]+)\}", (src / "mo_font.h").read_text(), re.M)
font = [[int(v) for v in r.split(",")] for r in rows]
assert len(font) == 93 and all(len(g) == 7 for g in font), len(font)
s = (src / "page.html").read_text()
s = s.replace("@@FONT@@", json.dumps(font, separators=(",", ":"))).replace("@@WOFF@@", base64.b64encode((src / "tessera-mono.woff").read_bytes()).decode())
s = s.replace("@@ICON@@", base64.b64encode((src / "icon.svg").read_bytes()).decode())
(here / "index.html").write_text(s)
