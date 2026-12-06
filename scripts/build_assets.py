"""Build the profile README images: the banner and one tile per product, each in a
light and a dark version.

Usage: python scripts/build_assets.py

Edit BANNER or TILES below, run the script, and commit the regenerated files in assets/.
Every image is a plain SVG with system fonts, so nothing is fetched when the profile loads.
Fonts differ per system (Segoe UI, SF, DejaVu), so keep every line short enough to leave
about a fifth of its space free.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.dont_write_bytecode = True

ASSETS = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SOFT = "cubic-bezier(.2,.7,.2,1)"  # a quick start and a long, soft landing
EASE = "cubic-bezier(.4,0,.2,1)"   # an even glide
FALL = "cubic-bezier(.5,0,.8,.4)"  # a slow start that speeds up, like a drop

THEMES = {
    "dark": dict(bg0="#161b22", bg1="#0d1117", border="#30363d", dot="#3d444d",
                 accent="#3fb950", fg="#f0f6fc", muted="#9198a1", node="#11161d", check="#0d1117",
                 chip="#21262d", chip_fg="#c9d1d9", rule="#21262d", lit="#d1d7e0"),
    "light": dict(bg0="#ffffff", bg1="#f6f8fa", border="#d1d9e0", dot="#c8d1da",
                  accent="#1a7f37", fg="#1f2328", muted="#59636e", node="#fafbfc", check="#ffffff",
                  chip="#eaeef2", chip_fg="#424a53", rule="#e4e8ec", lit="#32383f"),
}

BANNER = dict(
    eyebrow="SENIOR FULL STACK ENGINEER · ISTANBUL",
    name="Furkan Reha Tutas",
    tagline="From agent demo to a product people pay for.",
    steps=["demo", "evals", "gates", "billing", "product"],
)

# slug, name, tagline, the figures that take turns (each a number and its caption), three facts, stack,
# links out. The first figure is the one a reader with reduced motion sees. A figure never repeats a fact
# below it, and a caption stays short enough to clear the tagline on its left.
TILES = [
    ("43", "43", "AI prediction platform",
     [("13", "CODE GATES"), ("2,180", "WEB TESTS"), ("24", "PANEL AGENTS")],
     ["Agents publish their forecasts in public",
      "Gates sit between the LLM judge and the database",
      "Built end to end, with a backtesting harness"],
     ["Next.js", "TypeScript", "PostgreSQL", "Python"], False),
    ("license-sale", "Agent License Sale", "10,000+ NFT licenses sold on Sui",
     [("$10M+", "ON-CHAIN SALE"), ("5", "SALE PHASES"), ("3", "PRIZE POOLS")],
     ["Built the draw engine for the live prize draws",
      "Signed, nonce-bound reward-claim flow",
      "Nine-screen Telegram console with kill switches"],
     ["Python", "FastAPI", "PostgreSQL", "Redis"], False),
    ("eclipse-fm", "Eclipse FM", "AI music platform, launches soon",
     [("4", "INSTRUMENT AGENTS"), ("72", "DATABASE TABLES"), ("11", "SERVICES")],
     ["People live-code music while AI agents compose",
      "A manager agent orchestrates the four specialists",
      "Credit and subscription billing, built end to end"],
     ["React", "Express", "Python", "pgvector"], True),
    ("sweep", "SWEEP", "Agent-native project tool",
     [("100%", "TEST-COVERAGE GATE"), ("1,400", "TESTS"), ("22", "MCP TOOLS")],
     ["Meeting notes become GitHub-linked tasks",
      "Merges need a critic score of 8+ and green CI",
      "Built end to end, with MCP tools for agents"],
     ["Next.js", "Bun", "PostgreSQL", "MCP"], False),
    ("swarm-skills", "swarm-skills", "Review and audit skills for AI agents",
     [("7", "SKILLS"), ("9/10", "DEFAULT GATE"), ("3", "EVAL SUITES")],
     ["A fresh critic scores every change out of 10",
      "Built as sole author, with an eval harness",
      "Two audits merged into GitHub's awesome-copilot"],
     ["Agent skills", "Evals", "npx installer"], True),
    ("vault-sdk", "Vault SDK", "Secrets manager for AI agents on Sui",
     [("0", "SERVERS SEE A KEY"), ("1", "SIGNATURE TO UNLOCK"), ("65", "PAGES OF DOCS")],
     ["Credentials encrypted on-chain, per recipient",
      "I built its developer experience",
      "Documentation site and the 2.0.1 npm release"],
     ["Sui", "npm", "Documentation"], True),
    ("4fans", "4Fans", "Football fan community, live at 4fans.club",
     [("3,200+", "TESTS"), ("238", "CLUBS"), ("18", "FEATURE MODULES")],
     ["Live scores for 125 competitions",
      "160+ API endpoints, 86 reversible migrations",
      "Built solo over 14 months, and I run it"],
     ["FastAPI", "PostgreSQL", "Playwright", "Railway"], True),
    ("subtitle-it", "subtitle-it", "Open-source Claude Code plugin",
     [("6,536", "SUBTITLE DOWNLOADS"), ("1,233", "TESTS"), ("13", "PIPELINE STEPS")],
     ["Turkish subtitles that sound like people talking",
      "35 films on 6 subtitle sites, by 5 Dec 2026",
      "Learns from the lines you fix"],
     ["Claude Code", "Python", "ffmpeg", "Whisper"], True),
]


def banner(t):
    """Text on top, the five steps across the bottom. The name and tagline stay readable on a phone.

    A dot runs the line again and again, and each step answers in its own way: the demo sketch spins,
    the eval bars rise, the gate turns, the billing card takes a payment, the product gets its check.
    After each run the picture rests a moment with every step done, which is also what reduced motion shows.
    The first run starts a quarter second in, past the fade back to the start, so the page never opens on
    the finished picture and then resets.
    """
    w, h = 1280, 440
    xs, y = [132, 386, 640, 894, 1148], 326
    x0, x1, x2, x3, x4 = xs
    gap, run = x1 - x0, x4 - x0
    labels = "\n".join(
        '<text x="%d" y="%d" class="mono step lb %s">%s</text>' % (x, y + 70, c, escape(s))
        for x, c, s in zip(xs, ["a", "b", "c", "d", "pr fb e"], BANNER["steps"]))
    on, off = "stroke: var(--s1); fill: var(--f1);", "stroke: var(--s0); fill: var(--f0);"
    # per step: its keyframes, the last moment it is still grey, the moment it is lit (% of one run)
    lights = "\n".join(
        f"    @keyframes {k} {{ 0% {{ {on} }} 3%, {a}% {{ {off} }} {b}%, 100% {{ {on} }} }}"
        for k, a, b in [("kA", 4, 7), ("kB", 19, 22), ("kC", 40, 45), ("kD", 56, 58.5), ("kE", 72, 74)])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">
<title id="t">{escape(BANNER["name"])}</title>
<desc id="d">Senior Full Stack Engineer in Istanbul. {escape(BANNER["tagline"])} A line of five steps: demo, evals, gates, billing, product.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['bg0']}"/>
    <stop offset="1" stop-color="{t['bg1']}"/>
  </linearGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="12" cy="12" r="1.5" fill="{t['dot']}"/>
  </pattern>
  <linearGradient id="fade" x1="0" y1="1" x2="1" y2="0">
    <stop offset="0.5" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity="0.9"/>
  </linearGradient>
  <mask id="m"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
  <linearGradient id="line" gradientUnits="userSpaceOnUse" x1="{xs[0]}" y1="0" x2="{xs[4]}" y2="0">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="0.35"/>
    <stop offset="1" stop-color="{t['accent']}"/>
  </linearGradient>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .eyebrow {{ font-size: 31px; font-weight: 600; letter-spacing: 3px; fill: {t['accent']}; }}
    .name {{ font-size: 88px; font-weight: 700; letter-spacing: -2px; fill: {t['fg']}; }}
    .tag {{ font-size: 40px; font-weight: 400; fill: {t['muted']}; }}
    .step {{ font-size: 31px; text-anchor: middle; }}
    .flow * {{ animation: 8s ease-in-out -.25s infinite both; }}
    .nd {{ --s0: {t['muted']}; --s1: {t['accent']}; --f0: {t['node']}; --f1: {t['node']}; stroke: {t['accent']}; fill: {t['node']}; stroke-width: 4; }}
    .lb {{ --s0: none; --s1: none; --f0: {t['muted']}; --f1: {t['lit']}; fill: {t['lit']}; }}
    .pr {{ --f1: {t['accent']}; fill: {t['accent']}; }}
    .lb.pr {{ font-weight: 600; }}
    .fb {{ transform-box: fill-box; transform-origin: center; }}
    .ic {{ fill: {t['accent']}; }}
    .a {{ animation-name: kA; }}
    .b {{ animation-name: kB; }}
    .c {{ animation-name: kC; }}
    .d {{ animation-name: kD; }}
    .e {{ animation-name: kE, pop; }}
    .run {{ opacity: 0; animation-name: run; }}
    .fill {{ transform-origin: {x0}px {y}px; animation-name: fill; }}
    .dspin {{ transform-origin: {x0}px {y}px; animation-name: dSpin; }}
    .play {{ animation-name: dPlay; }}
    .bar {{ transform-box: fill-box; transform-origin: 50% 100%; }}
    .b1 {{ animation-name: bar1; }}
    .b2 {{ animation-name: bar2; }}
    .b3 {{ animation-name: bar3; }}
    .gspin {{ transform-origin: {x2}px {y}px; animation-name: gSpin; }}
    .core {{ animation-name: gCore; }}
    .card {{ transform-origin: {x3}px {y}px; animation-name: tap; }}
    .wipe {{ transform-box: fill-box; transform-origin: 0 50%; }}
    .stripe {{ animation-name: stripe; }}
    .num {{ animation-name: num; }}
    .plus {{ font-size: 24px; font-weight: 600; text-anchor: middle; opacity: 0; animation-name: plus; }}
    .chk {{ stroke-dasharray: 37; animation-name: chk; }}
    .ring, .burst {{ transform-origin: {x4}px {y}px; opacity: 0; }}
    .ring {{ animation-name: ring; }}
    .burst {{ animation-name: burst; }}
    @keyframes run {{
      0%, 3% {{ transform: translateX(0); opacity: 0; }}
      5%, 9% {{ transform: translateX(0); opacity: 1; }}
      19%, 26% {{ transform: translateX({gap}px); }}
      36%, 45% {{ transform: translateX({2 * gap}px); }}
      55%, 62% {{ transform: translateX({3 * gap}px); }}
      72% {{ transform: translateX({run}px); opacity: 1; }}
      75%, 100% {{ transform: translateX({run}px); opacity: 0; }}
    }}
    @keyframes fill {{
      0% {{ transform: scaleX(1); opacity: 1; }}
      3% {{ transform: scaleX(1); opacity: 0; }}
      3.1% {{ transform: scaleX(0); opacity: 0; }}
      5%, 9% {{ transform: scaleX(0); opacity: 1; }}
      19%, 26% {{ transform: scaleX(.25); }}
      36%, 45% {{ transform: scaleX(.5); }}
      55%, 62% {{ transform: scaleX(.75); }}
      72%, 100% {{ transform: scaleX(1); opacity: 1; }}
    }}
{lights}
    @keyframes pop {{ 0%, 72% {{ transform: scale(1); }} 74% {{ transform: scale(1.14); }} 78%, 100% {{ transform: scale(1); }} }}
    @keyframes dSpin {{ 0%, 3% {{ transform: rotate(0); }} 9%, 100% {{ transform: rotate(108deg); }} }}
    @keyframes dPlay {{ 0% {{ opacity: 1; transform: scale(1); }} 3%, 5% {{ opacity: 0; transform: scale(.3); }} 8%, 100% {{ opacity: 1; transform: scale(1); }} }}
    @keyframes bar1 {{ 0% {{ transform: scaleY(1); opacity: 1; }} 3% {{ transform: scaleY(1); opacity: 0; }} 3.1%, 19% {{ transform: scaleY(0); opacity: 1; }} 22%, 100% {{ transform: scaleY(1); opacity: 1; }} }}
    @keyframes bar2 {{ 0% {{ transform: scaleY(1); opacity: 1; }} 3% {{ transform: scaleY(1); opacity: 0; }} 3.1%, 21% {{ transform: scaleY(0); opacity: 1; }} 24%, 100% {{ transform: scaleY(1); opacity: 1; }} }}
    @keyframes bar3 {{ 0% {{ transform: scaleY(1); opacity: 1; }} 3% {{ transform: scaleY(1); opacity: 0; }} 3.1%, 23% {{ transform: scaleY(0); opacity: 1; }} 26%, 100% {{ transform: scaleY(1); opacity: 1; }} }}
    @keyframes gSpin {{ 0%, 37% {{ transform: rotate(0); }} 45%, 100% {{ transform: rotate(90deg); }} }}
    @keyframes gCore {{ 0% {{ opacity: 1; transform: scale(1); }} 3%, 41% {{ opacity: 0; transform: scale(0); }} 45%, 100% {{ opacity: 1; transform: scale(1); }} }}
    @keyframes tap {{ 0%, 55% {{ transform: translateY(0) rotate(0); }} 57.5% {{ transform: translateY(-5px) rotate(-9deg); }} 61%, 100% {{ transform: translateY(0) rotate(0); }} }}
    @keyframes stripe {{ 0% {{ transform: scaleX(1); opacity: 1; }} 3% {{ transform: scaleX(1); opacity: 0; }} 3.1%, 56.5% {{ transform: scaleX(0); opacity: 1; }} 59.5%, 100% {{ transform: scaleX(1); opacity: 1; }} }}
    @keyframes num {{ 0% {{ transform: scaleX(1); opacity: 1; }} 3% {{ transform: scaleX(1); opacity: 0; }} 3.1%, 59% {{ transform: scaleX(0); opacity: 1; }} 61.5%, 100% {{ transform: scaleX(1); opacity: 1; }} }}
    @keyframes plus {{ 0%, 59.5% {{ transform: translateY(8px); opacity: 0; }} 62%, 66% {{ opacity: 1; }} 70%, 100% {{ transform: translateY(-14px); opacity: 0; }} }}
    @keyframes chk {{ 0% {{ stroke-dashoffset: 0; opacity: 1; }} 3% {{ stroke-dashoffset: 0; opacity: 0; }} 3.1%, 72.9% {{ stroke-dashoffset: 37; opacity: 0; }} 73% {{ stroke-dashoffset: 37; opacity: 1; }} 79%, 100% {{ stroke-dashoffset: 0; opacity: 1; }} }}
    @keyframes ring {{ 0%, 73% {{ transform: scale(1); opacity: 0; }} 75% {{ transform: scale(1); opacity: .5; }} 92%, 100% {{ transform: scale(1.9); opacity: 0; }} }}
    @keyframes burst {{ 0%, 73% {{ transform: scale(.6); opacity: 0; }} 76% {{ opacity: 1; }} 84%, 100% {{ transform: scale(1.25); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .flow * {{ animation: none !important; }} }}
  </style>
</defs>

<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#bg)" stroke="{t['border']}" stroke-width="2"/>
<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="17" fill="url(#dots)" mask="url(#m)"/>

<text x="74" y="94" class="mono eyebrow">{escape(BANNER["eyebrow"])}</text>
<text x="70" y="186" class="sans name">{escape(BANNER["name"])}</text>
<text x="73" y="248" class="sans tag">{escape(BANNER["tagline"])}</text>

<g class="flow">
<rect x="{x0}" y="{y - 2}" width="{run}" height="4" fill="{t['dot']}"/>
<rect class="fill" x="{x0}" y="{y - 2}" width="{run}" height="4" fill="url(#line)"/>
<circle class="run" cx="{x0}" cy="{y}" r="8" fill="{t['accent']}"/>
<circle class="ring" cx="{x4}" cy="{y}" r="25" fill="none" stroke="{t['accent']}" stroke-width="4"/>
<path class="burst" d="M{x4 + 33} {y}h8M{x4 + 23} {y + 23}l6 6M{x4} {y + 33}v8M{x4 - 23} {y + 23}l-6 6M{x4 - 23} {y - 23}l-6 -6M{x4} {y - 33}v-8M{x4 + 23} {y - 23}l6 -6" fill="none" stroke="{t['accent']}" stroke-width="4" stroke-linecap="round"/>

<g class="dspin"><circle class="nd a" cx="{x0}" cy="{y}" r="22" stroke-dasharray="8 5.8"/></g>
<path class="ic fb play" d="M{x0 - 6} {y - 10.5} L{x0 + 12} {y} L{x0 - 6} {y + 10.5} Z"/>

<rect class="nd b" x="{x1 - 21}" y="{y - 21}" width="42" height="42" rx="10"/>
<rect class="ic bar b1" x="{x1 - 12}" y="{y + 2}" width="6" height="10" rx="1.5"/>
<rect class="ic bar b2" x="{x1 - 3}" y="{y - 4}" width="6" height="16" rx="1.5"/>
<rect class="ic bar b3" x="{x1 + 6}" y="{y - 10}" width="6" height="22" rx="1.5"/>

<g class="gspin">
<rect class="nd c" x="{x2 - 19}" y="{y - 19}" width="38" height="38" rx="4.5" transform="rotate(45 {x2} {y})"/>
<path class="ic fb core" d="M{x2} {y - 10} L{x2 + 10} {y} L{x2} {y + 10} L{x2 - 10} {y} Z"/>
</g>

<text class="mono ic plus" x="{x3}" y="{y - 30}">+$</text>
<g class="card">
<rect class="nd d" x="{x3 - 26}" y="{y - 18}" width="52" height="36" rx="7"/>
<rect class="ic wipe stripe" x="{x3 - 24}" y="{y - 10}" width="48" height="6"/>
<rect class="ic wipe num" x="{x3 - 17}" y="{y + 4}" width="20" height="5" rx="2.5"/>
</g>

<circle class="nd pr fb e" cx="{x4}" cy="{y}" r="25"/>
<path class="chk" d="M{x4 - 11.5} {y + 0.5} l8.5 8.5 l15 -17.5" fill="none" stroke="{t['check']}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>

{labels}
</g>
</svg>
"""


# Seconds a figure stays, seconds the change takes, and how far it rolls (px). The roll is as long as the
# window in tile() is tall, give or take its 2px of headroom, so a figure that waits its turn is out of sight.
HOLD, SWAP, ROLL = 8, 0.5, 46


def _pct(x):
    return f"{x:.2f}".rstrip("0").rstrip(".") + "%"


def figure_css(count):
    """The rules that let `count` figures take turns in one corner.

    Each figure holds for HOLD seconds. In its last SWAP seconds it rolls up out of a small window while the
    next one rolls in from below, like a counter, so two figures never sit on top of each other. Once out of
    sight a figure jumps back under the window in one step. The loop opens and closes on the first figure, so
    the page loads on it and the join does not show. Every tile uses the same timing, so tiles side by side
    change together.
    """
    if count == 1:
        return ""
    slot, d = 100 / count, 100 * SWAP / (count * HOLD)
    shown = "opacity: 1; transform: translateY(0);"
    below = f"opacity: 1; transform: translateY({ROLL}px);"
    above = f"opacity: 1; transform: translateY(-{ROLL}px);"
    rules = [f"    .fg {{ opacity: 0; animation: {count * HOLD}s {EASE} infinite both; }}",
             "    .f0 { opacity: 1; }"]
    for k in range(count):
        start, end = k * slot, (k + 1) * slot
        if k == 0:
            frames = (f"0%, {_pct(end - d)} {{ {shown} }} {_pct(end)} {{ {above} animation-timing-function: step-end; }} "
                      f"{_pct(100 - d)} {{ {below} }} 100% {{ {shown} }}")
        else:
            gone = "100%" if k == count - 1 else f"{_pct(end)}, 100%"
            frames = (f"0%, {_pct(start - d)} {{ {below} }} {_pct(start)}, {_pct(end - d)} {{ {shown} }} "
                      f"{gone} {{ {above} }}")
        rules.append(f"    .f{k} {{ animation-name: fig{k}; }}")
        rules.append(f"    @keyframes fig{k} {{ {frames} }}")
    rules.append("    @media (prefers-reduced-motion: reduce) { .fg { animation: none !important; } }")
    return "\n".join(rules) + "\n"


def tile(t, name, tagline, figures, facts, stack, linked):
    """A 410x220 image with a 3px clear margin, so two tiles side by side get an even gutter.

    The figures take turns in the top right corner, seen through a window they roll past; see figure_css.
    """
    w, h, m = 410, 220, 3
    figure_rows = "\n".join(
        f'<g class="fg f{i}"><text x="{w - m - 20}" y="{m + 46}" class="sans fig">{escape(figure)}</text>'
        f'<text x="{w - m - 20}" y="{m + 62}" class="mono cap">{escape(caption)}</text></g>'
        for i, (figure, caption) in enumerate(figures))
    figure_words = ", ".join(f"{figure} {caption.lower()}" for figure, caption in figures)
    fact_rows = "\n".join(
        f'<circle cx="{m + 25}" cy="{m + 100 + i * 23}" r="2.5" fill="{t["accent"]}"/>'
        f'<text x="{m + 37}" y="{m + 104.5 + i * 23}" class="sans fact">{escape(f)}</text>'
        for i, f in enumerate(facts))
    chips, x = [], m + 20
    for s in stack:
        cw = round(len(s) * 6.7 + 18)
        chips.append(f'<rect x="{x}" y="{m + 170}" width="{cw}" height="24" rx="12" fill="{t["chip"]}"/>'
                     f'<text x="{x + cw / 2}" y="{m + 186}" class="mono chip">{escape(s)}</text>')
        x += cw + 7
    arrow = ""
    if linked:
        ax, ay = w - m - 31, m + 177
        arrow = (f'<path d="M{ax} {ay + 10} L{ax + 10} {ay} M{ax + 2.5} {ay} H{ax + 10} V{ay + 7.5}" fill="none" '
                 f'stroke="{t["muted"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')
    alt = f"{name}. {tagline}. {figure_words}. " + ". ".join(facts) + ". Stack: " + ", ".join(stack) + "."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">
<title id="t">{escape(name)}</title>
<desc id="d">{escape(alt)}</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['bg0']}"/>
    <stop offset="1" stop-color="{t['bg1']}"/>
  </linearGradient>
  <pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse">
    <circle cx="6" cy="6" r="0.9" fill="{t['dot']}"/>
  </pattern>
  <linearGradient id="fade" x1="0" y1="1" x2="1" y2="0">
    <stop offset="0.6" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity="0.9"/>
  </linearGradient>
  <mask id="m"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
  <clipPath id="win"><rect x="{w - m - 207}" y="{m + 19}" width="190" height="{ROLL + 2}"/></clipPath>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .name {{ font-size: 19px; font-weight: 600; fill: {t['fg']}; }}
    .tag {{ font-size: 13px; fill: {t['muted']}; }}
    .fig {{ font-size: 29px; font-weight: 700; letter-spacing: -0.5px; fill: {t['accent']}; text-anchor: end; }}
    .cap {{ font-size: 9.5px; font-weight: 600; letter-spacing: 1.2px; fill: {t['muted']}; text-anchor: end; }}
    .fact {{ font-size: 13.5px; fill: {t['fg']}; }}
    .chip {{ font-size: 11px; fill: {t['chip_fg']}; text-anchor: middle; }}
{figure_css(len(figures))}  </style>
</defs>

<rect x="{m + 0.5}" y="{m + 0.5}" width="{w - 2 * m - 1}" height="{h - 2 * m - 1}" rx="10" fill="url(#bg)" stroke="{t['border']}"/>
<rect x="{m + 1}" y="{m + 1}" width="{w - 2 * m - 2}" height="{h - 2 * m - 2}" rx="9.5" fill="url(#dots)" mask="url(#m)"/>

<text x="{m + 20}" y="{m + 41}" class="sans name">{escape(name)}</text>
<text x="{m + 20}" y="{m + 62}" class="sans tag">{escape(tagline)}</text>
<g clip-path="url(#win)">
{figure_rows}
</g>
<line x1="{m + 20}" y1="{m + 79}" x2="{w - m - 20}" y2="{m + 79}" stroke="{t['rule']}"/>

{fact_rows}

{"".join(chips)}
{arrow}
</svg>
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for theme, t in THEMES.items():
        (ASSETS / f"header-{theme}.svg").write_text(banner(t), encoding="utf-8", newline="\n")
        for slug, *rest in TILES:
            (ASSETS / f"tile-{slug}-{theme}.svg").write_text(tile(t, *rest), encoding="utf-8", newline="\n")
    print("wrote", len(list(ASSETS.glob("*.svg"))), "files to", ASSETS)


if __name__ == "__main__":
    main()
