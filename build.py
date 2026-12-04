#!/usr/bin/env python3
"""Draw page.png: the world's news of Thursday 3 December 2026 on one 1024 x 1024 page.

Run on a desk machine with Google Chrome; main.py, the entry program, only copies the PNG
this writes. The page is HTML + inline SVG (scenes.py draws every picture, worldmap.py the
map), so every word on it is real text set in a real font, never generated pixels.

    python3 build.py            # write page.png
    python3 build.py --check    # also report any text that overflows its box
"""
import html
import os
import re
import subprocess
import sys
import tempfile

import scenes
import stories
import worldmap

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SIZE = 1024

TIER = {
    "OFFICIAL": ("#174f7a", "an authority's own word, count or data"),
    "CONFIRMED": ("#1d6b3a", "two or more outlets"),
    "REPORTED": ("#a35f00", "one outlet, or a count still moving"),
    "CLAIM": ("#7a3a95", "one side's word, unverified"),
}

CSS = """
:root{--ink:#17140f;--paper:#f4efe2;--card:#fffdf8;--rule:#cdbf9f;--red:#a3191b;--navy:#13213a;--gold:#f2c14e;--grey:#5f584a}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1024px;height:1024px;overflow:hidden}
body{background:var(--paper);color:var(--ink);font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;position:relative;
 -webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.abs{position:absolute;left:8px;width:1008px;overflow:hidden}
.cond{font-family:"Avenir Next Condensed","Arial Narrow",sans-serif}
.serif{font-family:Georgia,"Times New Roman",serif}

#top{position:absolute;left:0;top:0;width:1024px;height:21px;background:var(--navy);color:#fff;font-weight:700;
 font-size:11px;line-height:21px;padding:0 9px;letter-spacing:.8px;white-space:nowrap;display:flex;justify-content:space-between}
#top .r{color:var(--gold);letter-spacing:.5px}
#date{top:21px;height:60px;font-family:Georgia,serif;font-weight:700;font-size:57px;line-height:60px;text-align:center;
 letter-spacing:-.6px;white-space:nowrap;color:var(--navy)}
#deck{top:81px;height:19px;font-family:Georgia,serif;font-style:italic;font-size:14.6px;line-height:19px;color:var(--red);
 text-align:center;white-space:nowrap}

#nums{top:102px;height:38px;display:flex;gap:4px}
.nm{flex:1 1 0;background:var(--card);border:1px solid var(--rule);border-top:3px solid var(--red);display:flex;
 align-items:center;gap:6px;padding:0 6px;overflow:hidden}
.nm{position:relative}
.nm b{font-family:Georgia,serif;font-size:20px;line-height:24px;color:var(--red);white-space:nowrap;flex:none}
.nm span{font-size:9.6px;line-height:11px;font-weight:600;color:var(--ink);padding-right:8px}
.nm i{position:absolute;right:2px;top:2px;font-style:normal;font-size:7.4px;font-weight:800;color:#fff;background:var(--navy);
 border-radius:6px;padding:0 3px;line-height:11px}

#regs{top:143px;height:15px;display:flex;gap:2px}
.rg{flex:1 1 auto;color:#fff;font-size:8.6px;font-weight:700;line-height:15px;text-align:center;white-space:nowrap;
 letter-spacing:.2px;padding:0 3px;border-radius:2px}
#time{top:161px;height:19px;background:var(--navy);color:#fff;font-size:10.4px;line-height:19px;padding:0 8px;display:flex;
 justify-content:space-between;white-space:nowrap;border-radius:2px}
#time b{color:var(--gold);font-weight:700}
#time .lab{color:#fff;font-weight:800;letter-spacing:.6px}

.card{position:absolute;background:var(--card);border:1px solid var(--rule);overflow:hidden;border-radius:3px}
.pic{position:relative;overflow:hidden;border-bottom:1px solid var(--rule)}
.pic svg{display:block;width:100%;height:100%}
.num{position:absolute;left:6px;top:6px;width:22px;height:22px;border-radius:50%;background:var(--navy);color:#fff;
 font-size:12px;font-weight:800;line-height:20px;text-align:center;border:1.5px solid #fff}
.badge{position:absolute;right:6px;bottom:6px;background:var(--red);color:#fff;font-weight:800;letter-spacing:.3px;
 white-space:nowrap;border-radius:2px}
.txt{padding:5px 8px 0 8px}
.kick{font-size:9.4px;font-weight:800;letter-spacing:.5px;color:var(--red);white-space:nowrap;overflow:hidden;text-transform:uppercase}
.kick span{color:var(--grey)}
.hd{font-family:Georgia,serif;font-weight:700;color:var(--ink);letter-spacing:-.2px}
.fx{color:#2c2820}
.fx b{color:var(--red)}
.why{font-size:10.6px;line-height:13px;margin-top:3px;color:#2c2820;white-space:nowrap;overflow:hidden}
.why b{font-size:9px;letter-spacing:.5px;color:var(--navy);margin-right:3px}
.foot{position:absolute;left:8px;right:8px;bottom:5px;display:flex;justify-content:space-between;align-items:center;
 white-space:nowrap}
.src{font-size:8.9px;font-weight:700;color:var(--grey);letter-spacing:.3px;text-transform:uppercase;overflow:hidden}
.tier{color:#fff;font-size:8px;font-weight:800;letter-spacing:.5px;padding:0 5px;line-height:14px;border-radius:7px;flex:none}

.big .hd{font-size:18.6px;line-height:20.4px;margin-top:3px}
.big .fx{font-size:11px;line-height:13.4px;margin-top:4px}
.big .badge{font-size:12px;padding:2px 7px}
.sm .hd{font-size:13.3px;line-height:14.8px;margin-top:2px}
.sm .fx{font-size:9.9px;line-height:11.4px;margin-top:2px}
.sm .badge{font-size:9.6px;padding:1px 5px}
.sm .num{width:19px;height:19px;font-size:10.5px;line-height:17px;left:4px;top:4px}
.sm .txt{padding:4px 6px 0 6px}
.sm .foot{left:6px;right:6px;bottom:4px}

#map{position:absolute;background:var(--card);border:1px solid var(--rule);border-radius:3px;overflow:hidden}
.boxh{font-size:10px;font-weight:800;letter-spacing:.7px;color:var(--navy);text-transform:uppercase;white-space:nowrap;
 display:flex;justify-content:space-between;padding:4px 7px 3px 7px;border-bottom:2px solid var(--navy)}
.boxh span{color:var(--grey);font-weight:700;letter-spacing:.3px}
#mapkey{font-size:9.4px;line-height:11.6px;padding:3px 7px;color:var(--ink);columns:2;column-gap:6px;white-space:nowrap}
#mapkey b{color:var(--red)}

#also{position:absolute;background:var(--card);border:1px solid var(--rule);border-radius:3px;overflow:hidden}
#alsol{display:grid;grid-template-columns:1fr 1fr 1fr;grid-auto-flow:column;column-gap:12px;padding:3px 7px 0 7px}
.al{font-size:10.7px;font-weight:500;line-height:13px;height:14px;white-space:nowrap;overflow:hidden;border-bottom:1px dotted #ddd2b8;
 display:flex;gap:3px;align-items:baseline}
.al .n{color:var(--red);font-weight:800;width:15px;flex:none;text-align:right}
.al .p{font-weight:800;flex:none}
.al .t{overflow:hidden;text-overflow:clip}
.al .o{color:var(--grey);font-size:8.8px;flex:none;margin-left:auto;padding-left:2px}
.al .sq{width:6px;height:6px;border-radius:1px;flex:none;align-self:center}

#check{background:#fbeeea;border:1.5px solid var(--red);border-radius:3px;font-size:10px;line-height:12.8px;padding:4px 8px;
 display:flex;gap:9px;align-items:center}
#check .h{background:var(--red);color:#fff;font-weight:800;font-size:10px;letter-spacing:.6px;padding:3px 6px;
 white-space:nowrap;border-radius:2px;flex:none}
#check b{color:var(--red)}
#legend{font-size:9.3px;line-height:16px;display:flex;gap:10px;align-items:center;white-space:nowrap;color:var(--grey)}
#legend .tier{font-size:8.4px}
#legend .rt{margin-left:auto;font-style:italic}
"""


# Two page densities. "dense" prints every story ALSO holds in small type; "clear" prints fewer
# list lines in larger type and gives the cards bigger headlines, for a page that still reads
# when it is shown small. PAGE_STYLE picks one (the committed page.png names its style in the README).
LAYOUTS = {
    "dense": dict(list_rows=15, row_h=14.0, small_h=156, extra_css="""
.al{font-family:"Avenir Next Condensed","Arial Narrow",sans-serif;font-size:12.6px;line-height:13.4px;font-weight:500}
.al .p{font-weight:700}
.al .o{font-size:10px;font-weight:600}
"""),
    "clear": dict(list_rows=12, row_h=16.0, small_h=164, extra_css="""
.al{font-size:11.2px;line-height:15px;height:16px}
.al .o{font-size:9px}
.sm .hd{font-size:14.4px;line-height:15.9px}
.sm .fx{font-size:10.3px;line-height:12px}
"""),
}
LAYOUTS["airy"] = dict(list_rows=10, row_h=17.6, small_h=172, small_pic=76, extra_css="""
.al{font-family:"Avenir Next Condensed","Arial Narrow",sans-serif;font-size:13.2px;line-height:16.4px;height:17.6px;font-weight:500}
.al .p{font-weight:700}
.al .o{font-size:10.4px;font-weight:600}
.al .n{width:17px}
.sm .hd{font-size:14.8px;line-height:16.2px}
.sm .fx{font-size:10.6px;line-height:12.4px}
.kick{font-size:9.8px}
.src{font-size:9.2px}
""")
LAYOUT = LAYOUTS[os.environ.get("PAGE_STYLE", "dense")]


def esc(s):
    return html.escape(s, quote=False)


def rich(s):
    """Escape, then turn **x** into <b>x</b> for the one or two numbers a line should lift."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(s))


def tier_chip(t):
    colour = TIER[t][0]
    return '<span class="tier" style="background:%s">%s</span>' % (colour, t)


def card(s, n, x, y, w, h, pic_h, cls):
    svg = scenes.draw(s["scene"])
    why = '<div class="why"><b>WHY IT MATTERS</b> %s</div>' % esc(s["why"]) if s.get("why") else ""
    return (
        '<div class="card %s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">'
        '<div class="pic" style="height:%dpx">%s<div class="num">%d</div><div class="badge">%s</div></div>'
        '<div class="txt"><div class="kick">%s <span>· %s</span></div><div class="hd">%s</div><div class="fx">%s</div>%s</div>'
        '<div class="foot"><span class="src">%s</span>%s</div></div>'
    ) % (cls, x, y, w, h, pic_h, svg, n, esc(s["badge"]), esc(s["kicker"]), esc(s["place"]), esc(s["head"]),
         rich(s["fact"]), why, esc(s["src"]), tier_chip(s["tier"]))


def map_box(x, y, w, h):
    mh = 98
    proj = worldmap.Projection(w - 2, mh)
    pins = []
    for i, s in enumerate(stories.DRAWN, 1):
        if s.get("lonlat") is None:
            continue
        px, py = proj.xy(*s["lonlat"])
        pins.append('<g><circle cx="%.1f" cy="%.1f" r="5.4" fill="#a3191b" stroke="#fff" stroke-width="1"/>'
                    '<text x="%.1f" y="%.1f" font-size="6.8" font-weight="800" fill="#fff" text-anchor="middle" '
                    'font-family="Helvetica Neue,Arial">%d</text></g>' % (px, py, px, py + 2.4, i))
    svg = ('<svg width="%d" height="%d" viewBox="0 0 %d %d"><rect width="%d" height="%d" fill="#d6e6ea"/>%s%s%s</svg>'
           % (w - 2, mh, w - 2, mh, w - 2, mh, worldmap.graticule(proj, "#c6dade"), worldmap.land_paths(proj), "".join(pins)))
    key = "".join('<div><b>%d</b> %s</div>' % (i, esc(s["pin"])) for i, s in enumerate(stories.DRAWN, 1))
    return ('<div id="map" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="boxh">Where it happened'
            '<span>pin = story</span></div>%s<div id="mapkey">%s</div></div>' % (x, y, w, h, svg, key))


def also_box(x, y, w, h, first, also, row_h):
    items = []
    for i, a in enumerate(also, first):
        _region, _field, place, text, src, t = a
        items.append('<div class="al"><span class="sq" style="background:%s"></span><span class="n">%d</span>'
                     '<span class="p">%s:</span><span class="t">%s</span><span class="o">%s</span></div>'
                     % (TIER[t][0], i, esc(place), esc(text), esc(src)))
    rows = (len(items) + 2) // 3
    return ('<div id="also" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="boxh">Also on Thursday 3 December'
            '<span>%d more stories, each with its source · the square shows how sure</span></div>'
            '<div id="alsol" style="grid-template-rows:repeat(%d,%.1fpx)">%s</div></div>'
            % (x, y, w, h, len(items), rows, row_h, "".join(items)))


def page():
    d = stories
    also = d.shown_also(LAYOUT["list_rows"] * 3)
    parts = ['<div id="top"><span>THE WORLD IN ONE DAY</span><span class="r">%s</span></div>' % esc(d.topline(also))]
    parts.append('<div id="date" class="abs">Thursday 3 December 2026</div>')
    parts.append('<div id="deck" class="abs">%s</div>' % esc(d.DECK))
    parts.append('<div id="nums" class="abs">%s</div>' % "".join(
        '<div class="nm"><b>%s</b><span>%s</span><i>%s</i></div>' % (esc(v), esc(l), esc(k)) for v, l, k in d.NUMBERS))
    parts.append('<div id="regs" class="abs">%s</div>' % "".join(
        '<div class="rg" style="background:%s">%s %d</div>' % (c, esc(r.upper()), k) for r, k, c in d.region_tally(also)))
    parts.append('<div id="time" class="abs"><span class="lab">THURSDAY IN UTC</span>%s</div>' % "".join(
        '<span><b>%s</b> %s</span>' % (esc(t), esc(e)) for t, e in d.TIMELINE))

    # lead row: three big cards, then the map
    top, gap = 184, 6
    mw = 224
    bw = (1008 - mw - 3 * gap) // 3
    bh, bpic = 212, 82
    for i in range(3):
        parts.append(card(d.DRAWN[i], i + 1, 8 + i * (bw + gap), top, bw, bh, bpic, "big"))
    parts.append(map_box(1016 - mw, top, mw, bh))
    # two rows of five small cards
    sw = (1008 - 4 * gap) // 5
    sh, spic = LAYOUT["small_h"], LAYOUT.get("small_pic", 64)
    for r in range(2):
        yy = top + bh + gap + r * (sh + gap)
        for c in range(5):
            k = 3 + r * 5 + c
            parts.append(card(d.DRAWN[k], k + 1, 8 + c * (sw + gap), yy, sw, sh, spic, "sm"))
    low = top + bh + gap + 2 * (sh + gap)
    parts.append(also_box(8, low, 1008, 1024 - 62 - low, len(d.DRAWN) + 1, also, LAYOUT["row_h"]))
    parts.append('<div id="check" class="abs" style="top:%dpx;height:36px"><span class="h">DATE CHECK</span><span>%s</span></div>'
                 % (1024 - 58, rich(d.DATE_CHECK)))
    legend = "".join('%s<span>%s</span>' % (tier_chip(t), esc(TIER[t][1])) for t in TIER)
    parts.append('<div id="legend" class="abs" style="top:%dpx;height:16px">%s<span class="rt">%s</span></div>'
                 % (1024 - 18, legend, esc(d.FOOTNOTE)))
    return parts


CHECK_JS = """
<script>
window.addEventListener('load', () => {
  const bad = [];
  for (const el of document.querySelectorAll('.hd,.fx,.kick,.src,.al .t,.al,.nm span,#deck,#date,#time,#check,#mapkey,.rg,.badge,#legend,#top,.txt')) {
    if (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1)
      bad.push((el.className || el.id) + ' :: ' + el.textContent.slice(0, 70) + ' :: ' + el.scrollWidth + 'x' + el.scrollHeight + ' in ' + el.clientWidth + 'x' + el.clientHeight);
  }
  // a card's text block must end above its footer line
  for (const c of document.querySelectorAll('.card')) {
    const t = c.querySelector('.txt'), f = c.querySelector('.foot');
    const tb = t.getBoundingClientRect(), fb = f.getBoundingClientRect();
    if (tb.top + t.scrollHeight > fb.top + 1) bad.push('card text hits footer :: ' + c.querySelector('.hd').textContent.slice(0, 60));
  }
  const pre = document.createElement('pre'); pre.id = 'report'; pre.style.display = 'none';
  pre.textContent = bad.length ? bad.join('\\n') : 'OK';
  document.body.appendChild(pre);
});
</script>
"""


def html_doc(check=False):
    body = "\n".join(page())
    return ('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s</body></html>'
            % (CSS + LAYOUT["extra_css"], body, CHECK_JS if check else ""))


def render(out_png, check=False):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "page.html")
        with open(src, "w", encoding="utf-8") as f:
            f.write(html_doc(check))
        if check:
            dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1024,1024",
                                  "--virtual-time-budget=3000", "--dump-dom", "file://" + src],
                                 capture_output=True, text=True).stdout
            m = re.search(r'<pre id="report"[^>]*>(.*?)</pre>', dom, re.S)
            print("overflow check:", html.unescape(m.group(1)) if m else "no report")
        shot = os.path.join(tmp, "shot.png")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1024,1024", "--virtual-time-budget=3000", "--screenshot=" + shot, "file://" + src],
                       capture_output=True)
        squeeze(shot, out_png)


def squeeze(src, dst):
    """Re-save the screenshot as a smaller PNG when Pillow is at hand; the pixels stay the same."""
    try:
        from PIL import Image
    except ImportError:
        with open(src, "rb") as a, open(dst, "wb") as b:
            b.write(a.read())
        return
    im = Image.open(src).convert("RGB")
    assert im.size == (SIZE, SIZE), im.size
    im.save(dst, optimize=True)


if __name__ == "__main__":
    out = os.path.join(HERE, "page.png")
    render(out, check="--check" in sys.argv)
    print("wrote", out, os.path.getsize(out), "bytes")
