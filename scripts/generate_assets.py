from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"

LIGHT = {
    "bg": "#F2EBDD",
    "panel": "#FBF6EA",
    "ink": "#18151F",
    "muted": "#6D6578",
    "soft": "#D8CFBE",
    "coral": "#FF5B4D",
    "cyan": "#41D3E8",
    "yellow": "#FFD34E",
    "lilac": "#A38CFF",
    "lime": "#B8E35A",
    "blue": "#7DA7FF",
    "cassette": "#18151F",
    "cassette_text": "#FBF6EA",
}
DARK = {
    "bg": "#11101A",
    "panel": "#1B1926",
    "ink": "#F7F0E3",
    "muted": "#A69EB7",
    "soft": "#383345",
    "coral": "#FF7669",
    "cyan": "#63E6F2",
    "yellow": "#FFD86B",
    "lilac": "#B5A3FF",
    "lime": "#C7F06A",
    "blue": "#8FB2FF",
    "cassette": "#0A0910",
    "cassette_text": "#F7F0E3",
}

FONT_DISPLAY = "'Arial Black', 'Segoe UI Black', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
FONT_BODY = "'Segoe UI', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
FONT_MONO = "'Cascadia Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"


def txt(x, y, value, *, size=24, fill=None, font="body", weight=400, anchor="start", extra=""):
    fill = fill or "CURRENT"
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT_BODY if font == "body" else FONT_DISPLAY if font == "display" else FONT_MONO}" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(value)}</text>'
    )


def mono(x, y, value, *, size=18, fill=None, weight=500, anchor="start", extra=""):
    return txt(x, y, value, size=size, fill=fill, font="mono", weight=weight, anchor=anchor, extra=extra)


def display(x, y, value, *, size=80, fill=None, weight=900, anchor="start", extra=""):
    return txt(x, y, value, size=size, fill=fill, font="display", weight=weight, anchor=anchor, extra=extra)


def barcode(x, y, w, h, color, opacity=1.0):
    widths = [4, 2, 7, 3, 2, 5, 2, 8, 3, 2, 4, 6, 2, 3, 7, 2, 5, 3, 2, 6, 4, 2, 8, 3]
    parts = []
    cx = x
    i = 0
    while cx < x + w:
        bw = widths[i % len(widths)]
        if i % 2 == 0:
            parts.append(f'<rect x="{cx}" y="{y}" width="{bw}" height="{h}" fill="{color}" opacity="{opacity}"/>')
        cx += bw + 4
        i += 1
    return "".join(parts)


def stars(p, positions):
    out = []
    for x, y, r, color in positions:
        out.append(f'<path d="M {x} {y-r} L {x+r*.22} {y-r*.22} L {x+r} {y} L {x+r*.22} {y+r*.22} L {x} {y+r} L {x-r*.22} {y+r*.22} L {x-r} {y} L {x-r*.22} {y-r*.22} Z" fill="{p[color]}"/>')
    return "".join(out)


def defs(p, prefix="a", dots_color=None, grid=True):
    dots_color = dots_color or p["ink"]
    out = []
    if grid:
        out.append(f'<pattern id="{prefix}grid" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M 44 0 L 0 0 0 44" fill="none" stroke="{p["ink"]}" stroke-width="1" opacity=".075"/></pattern>')
    out.append(f'<pattern id="{prefix}dots" width="15" height="15" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.2" fill="{dots_color}" opacity=".50"/></pattern>')
    return "<defs>" + "".join(out) + "</defs>"


def svg(w, h, body, extra_style=""):
    style = f'''<style>
      text {{
        font-kerning: normal;
        text-rendering: geometricPrecision;
      }}
      {extra_style}
    </style>'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{style}{body}</svg>'


def cassette(p, x, y, scale=1.0, rotate=-5):
    # Cassette drawn around a 540x330 frame, then translated/scaled.
    s = scale
    cx, cy = x + 270*s, y + 165*s
    body = []
    body.append(f'<g transform="translate({x} {y}) scale({s}) rotate({rotate} 270 165)">')
    body.append(f'<rect x="10" y="12" width="540" height="330" fill="{p["coral"]}"/>')
    body.append(f'<rect x="0" y="0" width="540" height="330" fill="{p["cassette"]}" stroke="{p["ink"]}" stroke-width="4"/>')
    body.append(f'<rect x="30" y="34" width="480" height="190" fill="{p["cassette_text"]}" stroke="{p["ink"]}" stroke-width="3"/>')
    body.append(mono(50, 66, "JXY162 FM", size=20, fill=p["ink"], weight=700))
    body.append(mono(490, 66, "SIDE A / 162", size=16, fill=p["ink"], weight=600, anchor="end"))
    # Tape window and reels
    body.append(f'<rect x="62" y="92" width="416" height="104" fill="{p["cassette"]}" stroke="{p["ink"]}" stroke-width="3"/>')
    for rx in (168, 372):
        body.append(f'<circle cx="{rx}" cy="144" r="42" fill="{p["cassette_text"]}" stroke="{p["ink"]}" stroke-width="3"/>')
        body.append(f'<circle cx="{rx}" cy="144" r="18" fill="{p["cassette"]}" stroke="{p["coral"]}" stroke-width="4"/>')
        for ang in (0, 60, 120, 180, 240, 300):
            body.append(f'<line x1="{rx}" y1="144" x2="{rx}" y2="108" stroke="{p["cassette"]}" stroke-width="4" transform="rotate({ang} {rx} 144)"/>')
    body.append(f'<path d="M 150 196 Q 270 160 390 196" fill="none" stroke="{p["cassette_text"]}" stroke-width="3" opacity=".8"/>')
    body.append(mono(50, 254, "CODE / MOTION / MUSIC", size=17, fill=p["cassette_text"], weight=600))
    body.append(barcode(356, 238, 126, 24, p["cassette_text"], .85))
    body.append(f'<path d="M 28 286 L 512 286 L 478 314 L 62 314 Z" fill="{p["coral"]}" stroke="{p["ink"]}" stroke-width="3"/>')
    body.append(mono(270, 306, "HIGH-BIAS / TYPE II / 162 BPM", size=13, fill=p["ink"], weight=700, anchor="middle"))
    body.append('</g>')
    # Cat sticker overlapping the cassette corner.
    body.append(f'<g transform="translate({x+500*s} {y+228*s}) rotate(7)">')
    body.append(f'<circle cx="0" cy="0" r="49" fill="{p["yellow"]}" stroke="{p["ink"]}" stroke-width="4"/>')
    body.append(f'<path d="M -34 -25 L -25 -58 L -4 -38 Q 0 -40 4 -38 L 25 -58 L 34 -25 Q 43 -6 35 18 Q 20 43 0 42 Q -20 43 -35 18 Q -43 -6 -34 -25 Z" fill="{p["cassette"]}" stroke="{p["ink"]}" stroke-width="3"/>')
    body.append(f'<circle cx="-15" cy="-3" r="5" fill="{p["cyan"]}"/><circle cx="15" cy="-3" r="5" fill="{p["cyan"]}"/>')
    body.append(f'<path d="M -8 16 Q 0 22 8 16" fill="none" stroke="{p["cassette_text"]}" stroke-width="3" stroke-linecap="round"/>')
    body.append('</g>')
    return "".join(body)


def hero(p, dark=False):
    prefix = "d" if dark else "l"
    body = [defs(p, prefix)]
    body.append(f'<rect width="1600" height="760" fill="{p["bg"]}"/>')
    body.append(f'<rect width="1600" height="760" fill="url(#{prefix}grid)" opacity=".75"/>')
    body.append(f'<rect x="70" y="52" width="1460" height="2" fill="{p["ink"]}" opacity=".28"/>')
    body.append(mono(70, 92, "JXY162 FM", size=22, fill=p["ink"], weight=800))
    body.append(mono(260, 92, "PERSONAL BROADCAST / 个人频道", size=17, fill=p["muted"], weight=500))
    body.append(mono(1530, 92, "NANJING · 32.06 N / 118.79 E", size=16, fill=p["muted"], weight=500, anchor="end"))
    body.append(f'<rect x="70" y="172" width="12" height="122" fill="{p["coral"]}"/>')
    body.append(mono(104, 202, "HELLO, WORLD. 你好。", size=20, fill=p["coral"], weight=700))
    body.append(display(104, 350, "JXY162", size=184, fill=p["coral"], weight=900, extra='opacity=".95"'))
    body.append(display(94, 340, "JXY162", size=184, fill=p["ink"], weight=900))
    body.append(display(94, 438, "把代码、动效和音乐，", size=47, fill=p["ink"], weight=800))
    body.append(display(94, 495, "调成同一个频率。", size=47, fill=p["ink"], weight=800))
    body.append(txt(94, 555, "コードと、音楽と、少しの夢。", size=27, fill=p["muted"], weight=500))
    body.append(f'<line x1="94" y1="594" x2="760" y2="594" stroke="{p["ink"]}" stroke-width="2" opacity=".28"/>')
    body.append(txt(94, 634, "I build useful tools, tiny worlds, and a little bit of noise.", size=22, fill=p["ink"], weight=500))
    # Tags
    tag_data = [("AI TOOLS", 70, 122, p["coral"]), ("MOTION", 208, 104, p["cyan"]), ("WEB", 328, 82, p["yellow"]), ("MINECRAFT", 426, 132, p["lilac"])]
    for label, x, w, color in tag_data:
        body.append(f'<rect x="{x}" y="662" width="{w}" height="36" fill="none" stroke="{p["ink"]}" stroke-width="2"/>')
        body.append(f'<rect x="{x}" y="662" width="8" height="36" fill="{color}"/>')
        body.append(mono(x+18, 686, label, size=14, fill=p["ink"], weight=700))
    # Decorative right side
    body.append(f'<circle cx="1240" cy="320" r="258" fill="url(#{prefix}dots)" opacity=".58"/>')
    body.append(f'<circle cx="1240" cy="320" r="246" fill="none" stroke="{p["ink"]}" stroke-width="2" opacity=".18"/>')
    body.append(f'<circle cx="1240" cy="320" r="278" fill="none" stroke="{p["ink"]}" stroke-width="1" opacity=".12" stroke-dasharray="4 12"/>')
    body.append(f'<path d="M 1488 124 L 1516 86 L 1544 124 L 1582 152 L 1544 180 L 1516 218 L 1488 180 L 1450 152 Z" fill="{p["cyan"]}" opacity=".92"/>')
    body.append(cassette(p, 958, 178, 1.0, -5))
    body.append(stars(p, [(922, 210, 10, "coral"), (1510, 262, 8, "yellow"), (910, 520, 7, "cyan"), (1480, 570, 11, "lilac")]))
    body.append(mono(1518, 638, "ON AIR", size=15, fill=p["coral"], weight=800, anchor="end"))
    body.append(f'<circle cx="1434" cy="633" r="6" fill="{p["coral"]}"/>')
    body.append(f'<line x1="70" y1="720" x2="1530" y2="720" stroke="{p["ink"]}" stroke-width="1" opacity=".2"/>')
    body.append(mono(70, 744, "SCROLL FOR TRACKLIST", size=13, fill=p["muted"], weight=600))
    body.append(mono(1530, 744, "EST. 2023 / STILL TUNING", size=13, fill=p["muted"], weight=600, anchor="end"))
    return svg(1600, 760, "".join(body))


def music_card(p, dark=False):
    prefix = "dm" if dark else "lm"
    panel = "#17141F" if not dark else "#1D1A29"
    body = [defs(p, prefix, dots_color=p["coral"])]
    body.append(f'<rect width="1600" height="420" fill="{p["bg"]}"/>')
    body.append(f'<rect x="10" y="10" width="1580" height="400" fill="{p["coral"]}" opacity=".9"/>')
    body.append(f'<rect x="0" y="0" width="1580" height="400" fill="{panel}" stroke="{p["ink"]}" stroke-width="3"/>')
    body.append(f'<rect width="1580" height="400" fill="url(#{prefix}grid)" opacity=".3"/>')
    body.append(f'<rect x="42" y="42" width="138" height="34" fill="{p["coral"]}"/>')
    body.append(mono(56, 66, "NOW PLAYING", size=17, fill="#18151F", weight=800))
    body.append(mono(200, 66, "脑内循环 / BRAIN BGM", size=15, fill="#F7F0E3", weight=600))
    body.append(display(62, 154, "夜に駆ける", size=68, fill="#F7F0E3", weight=800))
    body.append(txt(64, 198, "YOASOBI", size=26, fill=p["cyan"], weight=700, extra='letter-spacing="2"'))
    body.append(txt(64, 252, "把耳机戴上，再往下看。", size=24, fill="#CFC8D6", weight=500))
    body.append(mono(64, 320, "NETEASE CLOUD MUSIC  /  TRACK 162", size=15, fill="#8F879E", weight=600))
    body.append(mono(64, 354, "OPEN IN MUSIC.163.COM  ->", size=17, fill=p["yellow"], weight=800))
    # waveform
    heights = [24, 42, 68, 36, 88, 52, 110, 74, 46, 96, 58, 132, 80, 52, 100, 66, 38, 86, 54, 118, 72, 44, 92, 60, 30, 76, 48, 104, 64, 40, 90, 56]
    start_x = 770
    for i, h in enumerate(heights):
        color = p["coral"] if i % 5 == 0 else p["cyan"] if i % 3 == 0 else "#F7F0E3"
        body.append(f'<rect x="{start_x + i*16}" y="{210-h/2}" width="8" height="{h}" fill="{color}" opacity=".9"/>')
    # vinyl
    body.append(f'<circle cx="1322" cy="198" r="152" fill="#09080D" stroke="#F7F0E3" stroke-width="3"/>')
    for r in (128, 108, 88, 68):
        body.append(f'<circle cx="1322" cy="198" r="{r}" fill="none" stroke="#F7F0E3" stroke-width="1" opacity=".18"/>')
    body.append(f'<circle cx="1322" cy="198" r="58" fill="{p["coral"]}"/>')
    body.append(f'<circle cx="1322" cy="198" r="9" fill="#09080D"/>')
    body.append(f'<path d="M 1292 204 Q 1306 154 1348 172 Q 1362 179 1358 194 Q 1348 178 1326 186 Q 1308 192 1308 214 Z" fill="#F7F0E3"/>')
    body.append(mono(1518, 342, "CASSETTE / DIGITAL / LOOP", size=12, fill="#8F879E", weight=600, anchor="end"))
    body.append(stars(p, [(742, 94, 8, "yellow"), (1188, 74, 6, "coral"), (1518, 92, 9, "cyan")]))
    return svg(1600, 420, "".join(body))


TRACKS = [
    {
        "code": "A1", "side": "SIDE A", "title": "NovaFlow Studio",
        "desc": "节点式 AI 视频工作台。把 Prompt、模型、剪辑和输出连成一张能跑起来的图。",
        "tags": "NEXT.JS / REACT FLOW / POSTGRES / FFMPEG", "accent": "coral", "motif": "dag",
        "repo": "https://github.com/jxy162/novaflow-studio",
    },
    {
        "code": "A2", "side": "SIDE A", "title": "WebCatcher",
        "desc": "网页动效捕手。把 CSS、WAAPI、GSAP 和 View Transitions 抓进一条时间线。",
        "tags": "CHROME MV3 / WAAPI / CSS / DEVTOOLS", "accent": "cyan", "motif": "motion",
        "repo": "https://github.com/jxy162/webcatcher",
    },
    {
        "code": "A3", "side": "SIDE A", "title": "大屏匠",
        "desc": "Data Screen Builder。25 套大屏模板与一套 Agent skill，把数据变成能交付的屏幕。",
        "tags": "AGENT SKILL / DASHBOARD / DATA VIZ", "accent": "yellow", "motif": "chart",
        "repo": "https://github.com/jxy162/data-screen-skill",
    },
    {
        "code": "B1", "side": "SIDE B", "title": "Token Saver",
        "desc": "Token 节省技能包。先测量，再压缩，让上下文预算有据可查。",
        "tags": "CODEX / CLAUDE CODE / ESM / ZERO-DEP", "accent": "lime", "motif": "token",
        "repo": "https://github.com/jxy162/token-saver",
    },
    {
        "code": "B2", "side": "SIDE B", "title": "晚安的博客",
        "desc": "Node.js + TypeScript + MySQL 的个人博客，一块慢慢写的自留地。",
        "tags": "NODE / TYPESCRIPT / MYSQL / EJS", "accent": "lilac", "motif": "blog",
        "repo": "https://github.com/jxy162/blog4mi",
    },
    {
        "code": "B3", "side": "SIDE B", "title": "ACL",
        "desc": "Clean-room Minecraft Launcher。内核、服务与界面彻底解耦，从零开始设计。",
        "tags": "C# / .NET 10 / AVALONIA / CLEAN-ROOM", "accent": "blue", "motif": "cube",
        "repo": "https://github.com/jxy162/ACL",
    },
]


def motif(p, kind, accent):
    out = []
    # Common signal rings
    out.append(f'<circle cx="1372" cy="132" r="96" fill="none" stroke="{p["soft"]}" stroke-width="2"/>')
    out.append(f'<circle cx="1372" cy="132" r="72" fill="none" stroke="{accent}" stroke-width="2" stroke-dasharray="7 9" opacity=".8"/>')
    if kind == "dag":
        pts = [(1310, 86), (1424, 82), (1456, 146), (1360, 184), (1288, 146)]
        edges = [(0,1),(0,3),(1,2),(2,3),(4,0),(4,3)]
        for a,b in edges:
            out.append(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{accent}" stroke-width="4"/>')
        for i,(x,y) in enumerate(pts):
            out.append(f'<circle cx="{x}" cy="{y}" r="{13 if i==3 else 10}" fill="{p["panel"]}" stroke="{p["ink"]}" stroke-width="3"/>')
            out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{accent}"/>')
    elif kind == "motion":
        out.append(f'<path d="M 1300 132 C 1300 78 1352 56 1398 72 C 1444 88 1460 136 1442 178" fill="none" stroke="{accent}" stroke-width="6"/>')
        out.append(f'<path d="M 1318 132 C 1318 96 1356 82 1388 94 C 1418 106 1424 140 1412 166" fill="none" stroke="{p["ink"]}" stroke-width="3" opacity=".45"/>')
        out.append(f'<path d="M 1368 92 L 1394 138 L 1377 138 L 1385 174 L 1352 124 L 1369 124 Z" fill="{p["ink"]}"/>')
        out.append(f'<rect x="1290" y="72" width="8" height="120" fill="{accent}"/>')
    elif kind == "chart":
        for i,h in enumerate((44, 78, 112, 66, 138)):
            out.append(f'<rect x="{1292+i*32}" y="{190-h}" width="20" height="{h}" fill="{accent if i in (2,4) else p["ink"]}"/>')
        out.append(f'<path d="M 1292 88 L 1324 104 L 1356 82 L 1388 112 L 1420 74 L 1452 96" fill="none" stroke="{p["ink"]}" stroke-width="4"/>')
        out.append(f'<line x1="1280" y1="196" x2="1470" y2="196" stroke="{p["ink"]}" stroke-width="3"/>')
    elif kind == "token":
        for i,(x,y) in enumerate(((1320,104),(1386,92),(1424,142),(1340,164))):
            out.append(f'<circle cx="{x}" cy="{y}" r="28" fill="{p["panel"]}" stroke="{p["ink"]}" stroke-width="3"/>')
            out.append(f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{accent}" stroke-width="4"/>')
            out.append(f'<path d="M {x-10} {y-11} L {x+10} {y-11} M {x} {y-11} L {x} {y+11} M {x-10} {y+11} L {x+10} {y+11}" stroke="{p["ink"]}" stroke-width="3" stroke-linecap="round"/>')
        out.append(f'<path d="M 1290 84 L 1470 190" stroke="{accent}" stroke-width="2" stroke-dasharray="5 8" opacity=".7"/>')
    elif kind == "blog":
        out.append(f'<rect x="1300" y="58" width="150" height="160" fill="{p["panel"]}" stroke="{p["ink"]}" stroke-width="3" transform="rotate(-4 1375 138)"/>')
        for i,w in enumerate((104, 128, 82, 118, 92)):
            out.append(f'<rect x="1320" y="{92+i*21}" width="{w}" height="5" fill="{accent if i==0 else p["ink"]}" opacity="{1 if i==0 else .42}" transform="rotate(-4 1375 138)"/>')
        out.append(f'<path d="M 1444 64 L 1456 88 L 1482 92 L 1462 110 L 1468 136 L 1444 122 L 1420 136 L 1426 110 L 1406 92 L 1432 88 Z" fill="{accent}" stroke="{p["ink"]}" stroke-width="2"/>')
    elif kind == "cube":
        out.append(f'<path d="M 1372 54 L 1456 102 L 1456 188 L 1372 236 L 1288 188 L 1288 102 Z" fill="none" stroke="{p["ink"]}" stroke-width="4"/>')
        out.append(f'<path d="M 1288 102 L 1372 150 L 1456 102 M 1372 150 L 1372 236" fill="none" stroke="{accent}" stroke-width="5"/>')
        out.append(f'<path d="M 1356 122 L 1398 144 L 1356 168 Z" fill="{p["ink"]}"/>')
    return "".join(out)


def track(p, item, dark=False, idx=0):
    prefix = f't{idx}_{"d" if dark else "l"}'
    accent = p[item["accent"]]
    body = [defs(p, prefix, grid=False)]
    body.append(f'<rect width="1600" height="280" fill="{p["bg"]}"/>')
    body.append(f'<rect x="8" y="8" width="1584" height="264" fill="{accent}" opacity=".88"/>')
    body.append(f'<rect width="1580" height="264" fill="{p["panel"]}" stroke="{p["ink"]}" stroke-width="3"/>')
    body.append(f'<rect width="150" height="264" fill="{accent}" stroke="{p["ink"]}" stroke-width="3"/>')
    body.append(display(44, 130, item["code"], size=64, fill="#18151F", weight=900))
    body.append(mono(46, 174, item["side"], size=14, fill="#18151F", weight=800, extra='letter-spacing="2"'))
    body.append(f'<rect x="44" y="196" width="64" height="5" fill="#18151F"/>')
    body.append(mono(192, 48, "REPOSITORY / " + item["code"], size=13, fill=p["muted"], weight=700, extra='letter-spacing="2"'))
    body.append(mono(1532, 48, "OPEN REPO  ->", size=13, fill=accent, weight=800, anchor="end", extra='letter-spacing="1"'))
    body.append(display(192, 113, item["title"], size=58, fill=p["ink"], weight=850))
    body.append(txt(192, 160, item["desc"], size=25, fill=p["muted"], weight=500))
    body.append(mono(192, 222, item["tags"], size=16, fill=p["ink"], weight=650, extra='letter-spacing="1"'))
    body.append(motif(p, item["motif"], accent))
    body.append(f'<line x1="192" y1="238" x2="1530" y2="238" stroke="{p["ink"]}" stroke-width="1" opacity=".18"/>')
    body.append(f'<rect x="192" y="238" width="{140 + idx*28}" height="3" fill="{accent}"/>')
    return svg(1600, 280, "".join(body))


def footer(p, dark=False):
    prefix = "df" if dark else "lf"
    body = [defs(p, prefix)]
    body.append(f'<rect width="1600" height="260" fill="{p["bg"]}"/>')
    body.append(f'<rect width="1600" height="260" fill="url(#{prefix}grid)" opacity=".6"/>')
    body.append(f'<line x1="70" y1="46" x2="1530" y2="46" stroke="{p["ink"]}" stroke-width="1" opacity=".22"/>')
    body.append(display(70, 146, "晚安。", size=92, fill=p["ink"], weight=900))
    body.append(txt(72, 194, "下次 commit 见。", size=28, fill=p["muted"], weight=500))
    body.append(mono(1530, 132, "GOOD NIGHT / SEE YOU IN THE NEXT COMMIT", size=14, fill=p["muted"], weight=600, anchor="end"))
    for i,h in enumerate((18, 38, 66, 30, 84, 48, 92, 56, 28, 72, 44, 100, 60, 34, 78, 46)):
        body.append(f'<rect x="{1084+i*22}" y="{168-h/2}" width="7" height="{h}" fill="{p["coral"] if i%4==0 else p["cyan"] if i%3==0 else p["ink"]}" opacity=".9"/>')
    body.append(stars(p, [(1476, 78, 9, "yellow"), (1542, 210, 7, "lilac")]))
    body.append(mono(70, 232, "JXY162 / 88.162 FM", size=12, fill=p["muted"], weight=600))
    return svg(1600, 260, "".join(body))


def write(name, content):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(path.relative_to(ROOT), len(content))


for palette, suffix, dark in ((LIGHT, "light", False), (DARK, "dark", True)):
    write(f"brand/hero-{suffix}.svg", hero(palette, dark=dark))
    write(f"brand/music-{suffix}.svg", music_card(palette, dark=dark))
    write(f"brand/footer-{suffix}.svg", footer(palette, dark=dark))
    for i, item in enumerate(TRACKS, 1):
        write(f"tracks/{item['code'].lower()}-{suffix}.svg", track(palette, item, dark=dark, idx=i))
