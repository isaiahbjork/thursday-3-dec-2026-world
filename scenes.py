"""The page's pictures: one small flat illustration per drawn story, as inline SVG.

Every scene is drawn on a 400 x 200 canvas and scaled into its card with 'slice', so the
middle of the canvas is what always shows. Each picture carries one plain idea a reader can
name at a glance (a mall on fire, a missile over a skyline, a seat count growing) and the
flag or landmark that says where.
"""

INK = "#2a241c"


def svg(body, bg="#dfe9ee"):
    return ('<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="400" height="200" fill="%s"/>%s</svg>' % (bg, body))


def sky(top, bottom, gid):
    return ('<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/>'
            '<stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="400" height="200" fill="url(#%s)"/>'
            % (gid, top, bottom, gid))


def flag_pole(x, y, stripes, h=26, w=40, vertical=False):
    """A flag on a pole; stripes are colours top to bottom (or left to right when vertical)."""
    out = ['<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x, y, x, y + h + 34, INK)]
    n = len(stripes)
    for i, c in enumerate(stripes):
        if vertical:
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s"/>' % (x + 1 + i * w / n, y, w / n + .3, h, c))
        else:
            out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (x + 1, y + i * h / n, w, h / n + .3, c))
    out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width=".8"/>' % (x + 1, y, w, h, INK))
    return "".join(out)


def smoke(cx, cy, scale=1.0, colour="#5b5650"):
    puffs = [(0, 0, 16), (-14, -16, 18), (10, -28, 20), (-6, -46, 22), (16, -60, 21), (2, -78, 24)]
    return "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f"/>'
                   % (cx + dx * scale, cy + dy * scale, r * scale, colour, 0.92 - i * 0.07) for i, (dx, dy, r) in enumerate(puffs))


def fire(cx, cy, s=1.0):
    return ('<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f z" fill="#f08a24"/>'
            '<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f z" fill="#ffd34d"/>') % (
        cx - 22 * s, cy, -4 * s, -18 * s, 8 * s, -30 * s, 2 * s, 14 * s, 10 * s, 8 * s, 2 * s, -16 * s, 10 * s, -26 * s,
        6 * s, 22 * s, 4 * s, 48 * s,
        cx - 10 * s, cy, 0, -12 * s, 8 * s, -18 * s, 2 * s, 8 * s, 6 * s, 6 * s, 6 * s, -6 * s, 6 * s, 12 * s)


def kyiv_mall():
    b = [sky("#9fb7c9", "#d9e3e8", "kv")]
    b.append(smoke(222, 86, 1.25))
    # mall: long low glass box with a sign
    b.append('<rect x="40" y="100" width="300" height="66" fill="#e8e1d2" stroke="%s" stroke-width="1.5"/>' % INK)
    b.append('<rect x="40" y="92" width="300" height="10" fill="#7f8c99" stroke="%s" stroke-width="1.5"/>' % INK)
    for i in range(14):
        b.append('<rect x="%d" y="110" width="16" height="22" fill="#9cc3d8" stroke="#6d8797" stroke-width=".8"/>' % (50 + i * 20))
    b.append('<rect x="70" y="72" width="84" height="20" rx="2" fill="#1f5fa8"/><text x="112" y="87" font-size="13" '
             'font-weight="800" fill="#fff" text-anchor="middle" font-family="Helvetica Neue,Arial">MALL</text>')
    b.append('<rect x="160" y="140" width="36" height="26" fill="#4d4a45"/>')
    # blast hole and fire
    b.append('<path d="M196 100 l10 -8 l8 10 l12 -6 l6 12 l10 4 l-4 14 l-12 6 l-18 -2 l-14 -10 z" fill="#2b2622"/>')
    b.append(fire(226, 118, 1.15))
    # ground, fire engine, ambulance
    b.append('<rect x="0" y="166" width="400" height="34" fill="#8d8a82"/>')
    b.append('<rect x="20" y="148" width="52" height="20" rx="2" fill="#c8221c"/><rect x="58" y="142" width="16" height="12" fill="#c8221c"/>'
             '<circle cx="32" cy="170" r="5" fill="%s"/><circle cx="62" cy="170" r="5" fill="%s"/>'
             '<line x1="22" y1="146" x2="56" y2="140" stroke="#ddd" stroke-width="2"/>' % (INK, INK))
    b.append('<rect x="300" y="146" width="48" height="22" rx="3" fill="#fff" stroke="%s" stroke-width="1.2"/>'
             '<rect x="318" y="150" width="12" height="4" fill="#c8221c"/><rect x="322" y="146" width="4" height="12" fill="#c8221c"/>'
             '<circle cx="312" cy="170" r="5" fill="%s"/><circle cx="338" cy="170" r="5" fill="%s"/>' % (INK, INK, INK))
    b.append(flag_pole(356, 60, ["#1f5fbf", "#f5d000"], h=22, w=34))
    # missile streak
    b.append('<line x1="20" y1="10" x2="186" y2="88" stroke="#fff" stroke-width="3" stroke-dasharray="7 5" opacity=".9"/>')
    return svg("".join(b))


def riyadh_missile():
    b = [sky("#0f1b38", "#3b4a72", "rd")]
    for x, y in [(30, 20), (80, 40), (140, 14), (300, 30), (360, 16), (250, 10)]:
        b.append('<circle cx="%d" cy="%d" r="1.3" fill="#fff"/>' % (x, y))
    # interception burst
    b.append('<circle cx="218" cy="46" r="20" fill="#ffd34d" opacity=".35"/><circle cx="218" cy="46" r="9" fill="#fff3b0"/>')
    for a in range(0, 360, 30):
        import math
        x2, y2 = 218 + 30 * math.cos(math.radians(a)), 46 + 30 * math.sin(math.radians(a))
        b.append('<line x1="218" y1="46" x2="%.1f" y2="%.1f" stroke="#ffd34d" stroke-width="2"/>' % (x2, y2))
    b.append('<path d="M60 0 Q150 40 210 44" stroke="#ff8a3d" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/>')
    b.append('<path d="M340 200 Q300 120 226 52" stroke="#cfd8e8" stroke-width="2" fill="none"/>')
    # falling debris onto an office block
    for dx in (-8, 4, 14):
        b.append('<line x1="%d" y1="66" x2="%d" y2="112" stroke="#ff9a3d" stroke-width="2" stroke-dasharray="3 3"/>' % (214 + dx, 236 + dx))
    # skyline: Kingdom Centre (tower with an arch cut-out) and Al Faisaliah (point and sphere)
    b.append('<path d="M120 200 L120 70 Q132 40 144 70 L144 200 Z" fill="#1c2233" stroke="#8fa0c0" stroke-width="1"/>'
             '<path d="M126 76 Q132 58 138 76 Z" fill="#3b4a72"/>')
    b.append('<path d="M300 200 L306 96 L318 50 L330 96 L336 200 Z" fill="#1c2233" stroke="#8fa0c0" stroke-width="1"/>'
             '<circle cx="318" cy="82" r="7" fill="#d9b15a"/>')
    for x, w, h in [(20, 40, 70), (64, 46, 54), (160, 30, 60), (196, 60, 84), (262, 32, 50), (344, 50, 64)]:
        b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#26304a" stroke="#56658a" stroke-width=".8"/>' % (x, 200 - h, w, h))
        for yy in range(200 - h + 8, 196, 12):
            for xx in range(x + 5, x + w - 4, 9):
                b.append('<rect x="%d" y="%d" width="4" height="5" fill="#e9c96a" opacity=".75"/>' % (xx, yy))
    b.append(fire(240, 120, 0.75))
    b.append(flag_pole(366, 30, ["#0f7a3c"], h=22, w=30))
    return svg("".join(b))


def india_seats():
    import math
    b = ['<rect width="400" height="200" fill="#f6ead8"/>']
    # parliament: a low round house with columns
    b.append('<path d="M30 150 L30 120 Q100 92 170 120 L170 150 Z" fill="#e2c9a3" stroke="%s" stroke-width="1.5"/>' % INK)
    for x in range(40, 166, 12):
        b.append('<rect x="%d" y="122" width="5" height="28" fill="#f4e7d0" stroke="#a88f6a" stroke-width=".6"/>' % x)
    b.append('<rect x="20" y="150" width="160" height="10" fill="#cdb38c" stroke="%s" stroke-width="1"/>' % INK)
    b.append(flag_pole(96, 54, ["#ff9933", "#ffffff", "#138808"], h=21, w=32))
    b.append('<circle cx="113" cy="64.5" r="3" fill="none" stroke="#1a3c8f" stroke-width="1"/>')

    def hemicycle(cx, cy, rows, per_row0, colour, r=3.0, step=7.2):
        out = []
        for k in range(rows):
            rad = 22 + k * step
            n = per_row0 + k * 4
            for j in range(n):
                a = math.pi * (j + .5) / n
                out.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx - rad * math.cos(a), cy - rad * math.sin(a), r, colour))
        return "".join(out)

    b.append(hemicycle(222, 98, 3, 9, "#9a948a", 2.6, 7.0))
    b.append('<text x="222" y="120" font-size="17" font-weight="800" text-anchor="middle" fill="%s" font-family="Georgia">550</text>' % INK)
    b.append('<path d="M258 86 L280 86 L280 78 L294 90 L280 102 L280 94 L258 94 Z" fill="#a3191b"/>')
    b.append(hemicycle(344, 98, 5, 9, "#e07b12", 2.6, 7.0))
    b.append('<text x="344" y="120" font-size="17" font-weight="800" text-anchor="middle" fill="#a3191b" font-family="Georgia">850</text>')
    return svg("".join(b))


def ethiopia_vote():
    b = ['<rect width="400" height="200" fill="#efe6cf"/>']
    # chamber with rising hands, and the flag
    b.append('<rect x="0" y="140" width="400" height="60" fill="#8a6a43"/>')
    for i in range(9):
        x = 40 + i * 38
        b.append('<circle cx="%d" cy="126" r="9" fill="#5b3a22"/><rect x="%d" y="135" width="22" height="24" rx="6" fill="#2f3a55"/>'
                 '<line x1="%d" y1="128" x2="%d" y2="100" stroke="#5b3a22" stroke-width="4" stroke-linecap="round"/>' % (x, x - 11, x + 9, x + 14))
    b.append('<rect x="20" y="150" width="360" height="12" fill="#6b4f30"/>')
    fx, fy, fw, fh = 150, 38, 100, 54
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#078930"/><rect x="%d" y="%d" width="%d" height="%d" fill="#fcdd09"/>'
             '<rect x="%d" y="%d" width="%d" height="%d" fill="#da121a"/>' % (fx, fy, fw, fh / 3, fx, fy + fh / 3, fw, fh / 3, fx, fy + 2 * fh / 3, fw, fh / 3))
    b.append('<circle cx="200" cy="65" r="15" fill="#0f47af"/><path d="M200 54 L203 62 L211 62 L205 67 L207 75 L200 70 L193 75 L195 67 L189 62 L197 62 Z" '
             'fill="none" stroke="#fcdd09" stroke-width="1.4"/>')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1"/>' % (fx, fy, fw, fh, INK))
    return svg("".join(b))


def denmark_france():
    b = [sky("#a9c4dc", "#e6eef4", "dk")]
    # an umbrella (the deterrent) over Denmark's flag, a French flag beside
    b.append('<path d="M110 92 Q200 12 290 92 Q275 82 260 92 Q245 82 230 92 Q215 82 200 92 Q185 82 170 92 Q155 82 140 92 Q125 82 110 92 Z" '
             'fill="#1f3f86" stroke="%s" stroke-width="1.5"/>' % INK)
    b.append('<path d="M200 22 L200 12" stroke="%s" stroke-width="2"/>' % INK)
    b.append('<line x1="200" y1="92" x2="200" y2="168" stroke="%s" stroke-width="3"/>' % INK)
    b.append('<path d="M200 168 q0 10 -9 10" stroke="%s" stroke-width="3" fill="none"/>' % INK)
    # Danish flag under it
    b.append('<rect x="146" y="112" width="48" height="34" fill="#c60c30"/><rect x="160" y="112" width="6" height="34" fill="#fff"/>'
             '<rect x="146" y="126" width="48" height="6" fill="#fff"/>')
    # French flag on the right
    b.append(flag_pole(300, 100, ["#0055a4", "#ffffff", "#ef4135"], h=28, w=42, vertical=True))
    b.append('<rect x="0" y="176" width="400" height="24" fill="#7aa36d"/>')
    # a jet overhead
    b.append('<path d="M40 40 L92 46 L100 40 L104 47 L120 49 L104 52 L100 59 L92 53 L40 50 L50 45 Z" fill="#5d6873"/>')
    return svg("".join(b))


def nepal_dead():
    b = [sky("#c9d7e3", "#eef1f2", "np")]
    b.append('<path d="M0 150 L60 70 L95 110 L150 40 L205 105 L245 60 L300 120 L340 80 L400 140 L400 200 L0 200 Z" fill="#7d8796"/>')
    b.append('<path d="M150 40 L170 64 L160 60 L150 72 L140 62 L132 64 Z M245 60 L260 78 L248 74 L238 80 Z M60 70 L74 88 L62 84 L52 90 Z" fill="#fff"/>')
    b.append('<path d="M0 140 Q100 126 200 140 T400 136 L400 200 L0 200 Z" fill="#8a7a5c"/>')
    # a row of memorial candles
    for i in range(9):
        x = 20 + i * 28
        b.append('<rect x="%d" y="140" width="11" height="20" fill="#f5efe0" stroke="%s" stroke-width=".8"/>'
                 '<path d="M%d 140 q-4 -8 0 -13 q4 5 0 13 z" fill="#f5a623"/>' % (x, INK, x + 5.5))
    b.append('<line x1="330" y1="20" x2="330" y2="96" stroke="%s" stroke-width="2"/>' % INK)
    b.append('<path d="M331 20 L362 38 L342 38 L364 56 L331 56 Z" fill="#dc143c" stroke="#1f3f86" stroke-width="2.2"/>')
    return svg("".join(b))


def korea_court():
    b = ['<rect width="400" height="200" fill="#e9eef3"/>']
    b.append('<path d="M60 70 L200 26 L340 70 Z" fill="#d6d0c4" stroke="%s" stroke-width="1.5"/>' % INK)
    b.append('<rect x="60" y="70" width="280" height="10" fill="#c9c2b3" stroke="%s" stroke-width="1"/>' % INK)
    for x in range(76, 330, 34):
        b.append('<rect x="%d" y="80" width="14" height="74" fill="#f3efe6" stroke="#a69c88" stroke-width="1"/>' % x)
    b.append('<rect x="44" y="154" width="312" height="14" fill="#c9c2b3" stroke="%s" stroke-width="1"/>' % INK)
    b.append('<rect x="0" y="168" width="400" height="32" fill="#a9a395"/>')
    # gavel
    b.append('<g transform="rotate(-30 300 120)"><rect x="270" y="104" width="54" height="22" rx="4" fill="#7a4a24" stroke="%s" stroke-width="1.2"/>'
             '<rect x="294" y="126" width="7" height="50" fill="#9a6232" stroke="%s" stroke-width="1"/></g>' % (INK, INK))
    # South Korean flag
    b.append('<rect x="28" y="100" width="64" height="42" fill="#fff" stroke="%s" stroke-width="1"/>'
             '<path d="M50 121 a10 10 0 0 1 20 0 z" fill="#cd2e3a"/><path d="M50 121 a10 10 0 0 0 20 0 z" fill="#0047a0"/>' % INK)
    b.append('<text x="200" y="64" font-size="15" font-weight="800" text-anchor="middle" fill="%s" font-family="Georgia">5 YEARS</text>' % INK)
    return svg("".join(b))


def papua_unrest():
    b = [sky("#5b4a5e", "#c98a5a", "pp")]
    b.append(smoke(120, 90, 1.0, "#3d3434"))
    b.append(smoke(290, 96, 0.8, "#3d3434"))
    for x, w, h in [(30, 70, 46), (120, 60, 52), (210, 80, 40), (300, 70, 50)]:
        b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#e7d3b0" stroke="%s" stroke-width="1.2"/>'
                 '<path d="M%d %d L%d %d L%d %d Z" fill="#9b3d22" stroke="%s" stroke-width="1.2"/>'
                 % (x, 160 - h, w, h, INK, x - 6, 160 - h, x + w / 2, 160 - h - 24, x + w + 6, 160 - h, INK))
    b.append(fire(150, 112, 0.9))
    b.append(fire(318, 116, 0.8))
    b.append('<rect x="0" y="160" width="400" height="40" fill="#6d5a48"/>')
    for x in (60, 84, 250, 274, 298):
        b.append('<circle cx="%d" cy="168" r="6" fill="#2a1f19"/><rect x="%d" y="174" width="14" height="20" rx="4" fill="#2a1f19"/>' % (x, x - 7))
    b.append(flag_pole(360, 40, ["#ce1126", "#ffffff"], h=24, w=34))
    return svg("".join(b))


def gaza_storm():
    b = [sky("#5d6670", "#a3abb3", "gz")]
    for cx, cy, r in [(60, 30, 34), (120, 24, 40), (200, 30, 38), (290, 22, 44), (360, 32, 36)]:
        b.append('<circle cx="%d" cy="%d" r="%d" fill="#3e454d"/>' % (cx, cy, r))
    for i in range(36):
        x = (i * 37) % 400
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#d6e2ec" stroke-width="1.3" opacity=".8"/>' % (x, 60 + (i * 13) % 50, x - 8, 80 + (i * 13) % 50))
    for i, x in enumerate((20, 100, 180, 260, 340)):
        b.append('<path d="M%d 160 L%d 112 L%d 160 Z" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x, x + 34, x + 68, ["#e8e0cc", "#cfd6dc", "#e8e0cc", "#d9cfb4", "#cfd6dc"][i], INK))
    b.append('<path d="M0 150 Q50 144 100 150 T200 150 T300 150 T400 150 L400 200 L0 200 Z" fill="#6b8aa0" opacity=".92"/>')
    b.append('<path d="M0 166 Q50 160 100 166 T200 166 T300 166 T400 166" stroke="#c4d6e2" stroke-width="2" fill="none"/>')
    return svg("".join(b))


def venezuela_return():
    b = [sky("#7fb6e0", "#dceefa", "ve")]
    b.append('<rect x="0" y="150" width="400" height="50" fill="#4c88b0"/>')
    b.append('<path d="M40 70 Q200 10 330 96" stroke="#fff" stroke-width="3" stroke-dasharray="8 6" fill="none"/>')
    # airliner
    b.append('<g transform="translate(250 56) rotate(18)"><path d="M-46 0 L34 -4 Q48 0 34 4 Z" fill="#f4f4f4" stroke="%s" stroke-width="1.2"/>'
             '<path d="M-6 -2 L-24 -26 L-14 -26 L10 -2 Z M-6 2 L-24 26 L-14 26 L10 2 Z M-40 -1 L-48 -14 L-42 -14 L-32 -1 Z" fill="#cfd6dc" stroke="%s" stroke-width="1"/></g>' % (INK, INK))
    b.append('<text x="40" y="94" font-size="12" font-weight="800" fill="%s" font-family="Helvetica Neue,Arial">MADRID</text>' % INK)
    b.append('<text x="300" y="120" font-size="12" font-weight="800" fill="%s" font-family="Helvetica Neue,Arial">CARACAS</text>' % INK)
    # Venezuelan flag
    fx, fy = 150, 110
    b.append('<rect x="%d" y="%d" width="96" height="20" fill="#ffcc00"/><rect x="%d" y="%d" width="96" height="20" fill="#00247d"/>'
             '<rect x="%d" y="%d" width="96" height="20" fill="#cf142b"/>' % (fx, fy, fx, fy + 20, fx, fy + 40))
    import math
    for k in range(8):
        a = math.pi * (k + .5) / 8
        b.append('<circle cx="%.1f" cy="%.1f" r="1.8" fill="#fff"/>' % (fx + 48 - 15 * math.cos(a), fy + 34 - 11 * math.sin(a)))
    b.append('<rect x="%d" y="%d" width="96" height="60" fill="none" stroke="%s" stroke-width="1"/>' % (fx, fy, INK))
    return svg("".join(b))


def jobless_chart():
    b = ['<rect width="400" height="200" fill="#eef1ea"/>']
    vals = [232, 224, 219, 210, 205, 198, 191, 181]
    for i, v in enumerate(vals):
        h = (v - 160) * 1.3
        c = "#a3191b" if i == len(vals) - 1 else "#7a9a8a"
        b.append('<rect x="%d" y="%.1f" width="30" height="%.1f" fill="%s"/>' % (96 + i * 38, 160 - h, h, c))
    b.append('<line x1="86" y1="160" x2="398" y2="160" stroke="%s" stroke-width="2"/>' % INK)
    b.append('<text x="46" y="112" font-size="22" font-weight="800" text-anchor="middle" fill="#a3191b" font-family="Georgia">181K</text>')
    b.append('<path d="M74 106 Q300 70 376 126" stroke="#a3191b" stroke-width="1.6" fill="none" stroke-dasharray="4 3"/>')
    b.append('<rect x="18" y="44" width="56" height="34" fill="#fff" stroke="%s" stroke-width=".8"/>' % INK)
    for k in range(7):
        b.append('<rect x="18" y="%.1f" width="56" height="2.4" fill="#b22234"/>' % (44 + k * 4.86))
    b.append('<rect x="18" y="44" width="24" height="18" fill="#3c3b6e"/>')
    return svg("".join(b))


def bitcoin_crash():
    b = ['<rect width="400" height="200" fill="#101a2b"/>']
    for y in range(30, 200, 34):
        b.append('<line x1="0" y1="%d" x2="400" y2="%d" stroke="#22324d" stroke-width="1"/>' % (y, y))
    pts = [(0, 60), (40, 52), (80, 64), (120, 56), (160, 70), (200, 66), (232, 74), (250, 120), (270, 108), (300, 150),
           (330, 140), (360, 168), (400, 160)]
    b.append('<polyline points="%s" fill="none" stroke="#ff4d4d" stroke-width="4" stroke-linejoin="round"/>'
             % " ".join("%d,%d" % p for p in pts))
    b.append('<circle cx="110" cy="100" r="38" fill="#f7931a" stroke="#c46f00" stroke-width="3"/>'
             '<text x="110" y="118" font-size="50" font-weight="800" text-anchor="middle" fill="#fff" '
             'font-family="Helvetica Neue,Arial">₿</text>')
    # a padlock: the encryption in question
    b.append('<rect x="300" y="44" width="44" height="34" rx="4" fill="#c9d3e0" stroke="#fff" stroke-width="1.5"/>'
             '<path d="M308 44 v-10 a14 14 0 0 1 28 0 v10" fill="none" stroke="#c9d3e0" stroke-width="5"/>'
             '<circle cx="322" cy="60" r="4" fill="#101a2b"/><path d="M330 40 l10 12 l-6 4 l8 10" stroke="#ff4d4d" stroke-width="2.5" fill="none"/>')
    return svg("".join(b))


def el_nino():
    b = ['<rect width="400" height="200" fill="#2d5f86"/>']
    b.append('<path d="M0 0 L60 0 L40 60 L60 120 L20 200 L0 200 Z" fill="#c9b98f"/>')  # Asia/Australia edge
    b.append('<path d="M400 0 L360 0 L372 70 L352 110 L380 200 L400 200 Z" fill="#c9b98f"/>')  # Americas edge
    b.append('<defs><radialGradient id="hot" cx=".62" cy=".5" r=".55"><stop offset="0" stop-color="#d7191c"/>'
             '<stop offset=".45" stop-color="#f46d43"/><stop offset=".8" stop-color="#fdae61" stop-opacity=".7"/>'
             '<stop offset="1" stop-color="#fdae61" stop-opacity="0"/></radialGradient></defs>')
    b.append('<ellipse cx="240" cy="100" rx="160" ry="38" fill="url(#hot)"/>')
    b.append('<line x1="0" y1="100" x2="400" y2="100" stroke="#fff" stroke-width="1" stroke-dasharray="4 4" opacity=".7"/>')
    b.append('<text x="96" y="94" font-size="10" fill="#fff" font-weight="700" font-family="Helvetica Neue,Arial">EQUATOR</text>')
    # thermometer
    b.append('<rect x="76" y="26" width="16" height="110" rx="8" fill="#fff" stroke="%s" stroke-width="1.5"/>'
             '<rect x="80" y="44" width="8" height="92" fill="#d7191c"/><circle cx="84" cy="146" r="15" fill="#d7191c" stroke="%s" stroke-width="1.5"/>' % (INK, INK))
    b.append('<text x="250" y="76" font-size="20" font-weight="800" text-anchor="middle" fill="#fff" font-family="Georgia">EL NIÑO</text>')
    return svg("".join(b))


def europa_clipper():
    b = ['<rect width="400" height="200" fill="#070b1e"/>']
    for i in range(40):
        b.append('<circle cx="%d" cy="%d" r="%.1f" fill="#fff" opacity=".8"/>' % ((i * 97) % 400, (i * 53) % 200, 0.6 + (i % 3) * .4))
    b.append('<circle cx="70" cy="210" r="120" fill="#2b6cb0"/>')
    b.append('<path d="M-20 160 Q30 120 80 150 T170 140 L190 200 L-20 200 Z" fill="#4f9a5a" opacity=".85"/>')
    b.append('<circle cx="70" cy="210" r="122" fill="none" stroke="#9fd0ff" stroke-width="4" opacity=".5"/>')
    b.append('<path d="M120 190 Q200 60 400 40" stroke="#9fb3d9" stroke-width="1.6" stroke-dasharray="6 5" fill="none"/>')
    # spacecraft: body, high-gain dish, two long solar wings
    b.append('<g transform="translate(250 72) rotate(-14)">'
             '<rect x="-88" y="-7" width="70" height="14" fill="#2c4f8f" stroke="#a9c4f0" stroke-width="1"/>'
             '<rect x="18" y="-7" width="70" height="14" fill="#2c4f8f" stroke="#a9c4f0" stroke-width="1"/>'
             '<line x1="-88" y1="0" x2="88" y2="0" stroke="#a9c4f0" stroke-width=".8"/>'
             '<rect x="-12" y="-14" width="24" height="30" fill="#d8d8d8" stroke="#888" stroke-width="1"/>'
             '<ellipse cx="0" cy="-16" rx="20" ry="7" fill="#f0f0f0" stroke="#999" stroke-width="1"/></g>')
    b.append('<circle cx="372" cy="36" r="13" fill="#d9a066"/><path d="M359 32 Q372 30 385 32 M360 40 Q372 38 384 40" stroke="#a86e3e" stroke-width="2" fill="none"/>')
    b.append('<text x="356" y="66" font-size="11" fill="#e0c9a6" font-weight="700" font-family="Helvetica Neue,Arial">JUPITER</text>')
    return svg("".join(b))


def nvidia_senate():
    b = ['<rect width="400" height="200" fill="#e8e2d6"/>']
    b.append('<rect x="0" y="0" width="400" height="70" fill="#5a3d2b"/>')
    b.append('<rect x="20" y="40" width="360" height="40" fill="#7a5235" stroke="%s" stroke-width="1.2"/>' % INK)
    for x in (70, 140, 260, 330):
        b.append('<circle cx="%d" cy="30" r="11" fill="#e0b48c"/><rect x="%d" y="40" width="26" height="12" fill="#2f3542"/>' % (x, x - 13))
    b.append('<rect x="150" y="128" width="100" height="18" fill="#6b4a2e" stroke="%s" stroke-width="1"/>' % INK)
    b.append('<circle cx="200" cy="108" r="13" fill="#e0b48c"/><path d="M180 128 Q200 112 220 128 Z" fill="#1d1d1d"/>')
    b.append('<rect x="186" y="96" width="28" height="6" fill="#bbb"/>')
    # a chip with a flag of China beside: the question of where chips went
    b.append('<rect x="290" y="120" width="50" height="50" rx="4" fill="#1f2a24" stroke="#76b900" stroke-width="3"/>')
    for k in range(5):
        b.append('<line x1="%d" y1="114" x2="%d" y2="120" stroke="#9aa" stroke-width="2"/><line x1="%d" y1="170" x2="%d" y2="176" stroke="#9aa" stroke-width="2"/>'
                 % (296 + k * 9, 296 + k * 9, 296 + k * 9, 296 + k * 9))
    b.append('<rect x="40" y="124" width="54" height="36" fill="#de2910"/><path d="M52 132 l2 5 l5 0 l-4 3 l2 5 l-5 -3 l-5 3 l2 -5 l-4 -3 l5 0 z" fill="#ffde00"/>')
    b.append('<path d="M100 142 L140 142" stroke="%s" stroke-width="2" stroke-dasharray="4 3"/>' % INK)
    return svg("".join(b))


def germany_embassy():
    b = [sky("#9fb2c2", "#dfe6ea", "de")]
    b.append('<rect x="70" y="70" width="200" height="100" fill="#ece5d6" stroke="%s" stroke-width="1.5"/>' % INK)
    for i in range(6):
        for j in range(3):
            b.append('<rect x="%d" y="%d" width="18" height="18" fill="#a7c3d4" stroke="#6b8797" stroke-width=".8"/>' % (86 + i * 30, 80 + j * 28))
    b.append('<path d="M206 108 l8 -6 l8 8 l6 -2 l2 10 l-10 6 l-12 -4 z" fill="#2b2622"/>')
    b.append(flag_pole(290, 40, ["#000000", "#dd0000", "#ffce00"], h=27, w=42))
    b.append('<rect x="0" y="170" width="400" height="30" fill="#8d8a82"/>')
    b.append('<path d="M40 30 L64 26 L66 22 L70 26 L84 28 L70 31 L66 35 L64 31 Z" fill="#3b3f44"/>')
    b.append('<line x1="86" y1="30" x2="200" y2="100" stroke="#fff" stroke-width="2" stroke-dasharray="5 4"/>')
    return svg("".join(b))


def mexico_mayors():
    b = ['<rect width="400" height="200" fill="#efe7d7"/>']
    b.append('<rect x="80" y="70" width="240" height="100" fill="#f2d6a8" stroke="%s" stroke-width="1.5"/>' % INK)
    for i in range(5):
        b.append('<path d="M%d 170 L%d 120 Q%d 104 %d 120 L%d 170 Z" fill="#c98c4b" stroke="%s" stroke-width="1"/>' % (100 + i * 44, 100 + i * 44, 112 + i * 44, 124 + i * 44, 124 + i * 44, INK))
    b.append('<path d="M70 70 L200 30 L330 70 Z" fill="#b34a2b" stroke="%s" stroke-width="1.5"/>' % INK)
    b.append(flag_pole(194, 0, ["#006847", "#ffffff", "#ce1126"], h=20, w=36, vertical=True))
    # handcuffs
    b.append('<circle cx="330" cy="150" r="18" fill="none" stroke="#6b6f75" stroke-width="7"/><circle cx="376" cy="150" r="18" fill="none" stroke="#6b6f75" stroke-width="7"/>'
             '<line x1="348" y1="150" x2="358" y2="150" stroke="#6b6f75" stroke-width="5"/>')
    b.append('<rect x="0" y="170" width="400" height="30" fill="#b9a98a"/>')
    return svg("".join(b))


def haiti_france():
    import math
    b = ['<rect width="400" height="200" fill="#f0ece2"/>']
    for k in range(4):
        rad = 40 + k * 14
        n = 10 + k * 4
        for j in range(n):
            a = math.pi * (j + .5) / n
            b.append('<circle cx="%.1f" cy="%.1f" r="3.6" fill="#2f4f9f"/>' % (130 - rad * math.cos(a), 170 - rad * math.sin(a)))
    b.append('<text x="130" y="190" font-size="15" font-weight="800" text-anchor="middle" fill="%s" font-family="Georgia">134–0</text>' % INK)
    b.append(flag_pole(250, 40, ["#00209f", "#d21034"], h=34, w=56))
    b.append('<text x="280" y="34" font-size="13" font-weight="800" text-anchor="middle" fill="%s" font-family="Georgia">1825</text>' % INK)
    for k in range(4):
        b.append('<ellipse cx="%d" cy="%d" rx="15" ry="5" fill="#d9a520" stroke="#8a6410" stroke-width="1"/>' % (340, 170 - k * 7))
    return svg("".join(b))


def sydney_heat():
    b = [sky("#f2a65a", "#fbe3b0", "sy")]
    b.append('<circle cx="320" cy="50" r="30" fill="#ffd34d"/><circle cx="320" cy="50" r="42" fill="#ffd34d" opacity=".3"/>')
    # Opera House shells and harbour bridge
    b.append('<path d="M40 150 L120 150 L112 110 Z M80 150 L150 150 L138 100 Z M120 150 L180 150 L170 116 Z" fill="#f7f4ec" stroke="%s" stroke-width="1.2"/>' % INK)
    b.append('<path d="M200 150 Q290 70 380 150" stroke="#5a5a5a" stroke-width="6" fill="none"/><line x1="200" y1="150" x2="380" y2="150" stroke="#5a5a5a" stroke-width="5"/>')
    b.append('<rect x="0" y="150" width="400" height="50" fill="#2f6f9c"/>')
    b.append('<rect x="30" y="20" width="16" height="96" rx="8" fill="#fff" stroke="%s" stroke-width="1.5"/><rect x="34" y="34" width="8" height="82" fill="#d7191c"/>'
             '<circle cx="38" cy="122" r="13" fill="#d7191c" stroke="%s" stroke-width="1.5"/>' % (INK, INK))
    b.append('<text x="96" y="58" font-size="26" font-weight="800" fill="#a3191b" font-family="Georgia">41°C</text>')
    return svg("".join(b))


def kim_train():
    b = [sky("#b8c8d6", "#e8eef2", "kt")]
    b.append('<rect x="0" y="150" width="400" height="50" fill="#8a8a7a"/>')
    b.append('<line x1="0" y1="166" x2="400" y2="166" stroke="%s" stroke-width="3"/>' % INK)
    for i in range(4):
        x = 20 + i * 96
        b.append('<rect x="%d" y="110" width="90" height="46" rx="4" fill="#2f5a3c" stroke="%s" stroke-width="1.5"/>'
                 '<rect x="%d" y="128" width="90" height="5" fill="#d9b15a"/>' % (x, INK, x))
        for j in range(4):
            b.append('<rect x="%d" y="116" width="14" height="9" fill="#c9d6c9"/>' % (x + 8 + j * 20))
        b.append('<circle cx="%d" cy="160" r="6" fill="%s"/><circle cx="%d" cy="160" r="6" fill="%s"/>' % (x + 18, INK, x + 72, INK))
    b.append(flag_pole(40, 30, ["#024fa2", "#ed1c27", "#024fa2"], h=24, w=40))
    b.append('<circle cx="54" cy="42" r="5" fill="#fff"/>')
    return svg("".join(b))


SCENES = {
    "kyiv_mall": kyiv_mall, "riyadh_missile": riyadh_missile, "india_seats": india_seats,
    "ethiopia_vote": ethiopia_vote, "denmark_france": denmark_france, "nepal_dead": nepal_dead,
    "korea_court": korea_court, "papua_unrest": papua_unrest, "gaza_storm": gaza_storm,
    "venezuela_return": venezuela_return, "jobless_chart": jobless_chart, "el_nino": el_nino,
    "europa_clipper": europa_clipper, "nvidia_senate": nvidia_senate, "germany_embassy": germany_embassy,
    "mexico_mayors": mexico_mayors, "haiti_france": haiti_france, "sydney_heat": sydney_heat,
    "kim_train": kim_train, "bitcoin_crash": bitcoin_crash,
}


def draw(name):
    return SCENES[name]()
