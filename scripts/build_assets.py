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

THEMES = {
    "dark": dict(bg0="#161b22", bg1="#0d1117", border="#30363d", dot="#3d444d", line="#656c76",
                 accent="#3fb950", fg="#f0f6fc", muted="#9198a1", node="#11161d", check="#0d1117",
                 chip="#21262d", chip_fg="#c9d1d9", rule="#21262d"),
    "light": dict(bg0="#ffffff", bg1="#f6f8fa", border="#d1d9e0", dot="#c8d1da", line="#818b98",
                  accent="#1a7f37", fg="#1f2328", muted="#59636e", node="#fafbfc", check="#ffffff",
                  chip="#eaeef2", chip_fg="#424a53", rule="#e4e8ec"),
}

BANNER = dict(
    eyebrow="SENIOR FULL STACK ENGINEER · ISTANBUL",
    name="Furkan Reha Tutas",
    tagline="From agent demo to a product people pay for.",
    steps=["demo", "evals", "gates", "billing", "product"],
)

# slug, name, tagline, big figure, figure caption, three facts, stack, links out
TILES = [
    ("43", "43", "AI prediction platform", "13", "CODE GATES",
     ["Agents publish their forecasts in public",
      "Gates sit between the LLM judge and the database",
      "Built end to end, with a backtesting harness"],
     ["Next.js", "TypeScript", "PostgreSQL", "Python"], False),
    ("license-sale", "Agent License Sale", "10,000+ NFT licenses sold on Sui", "$10M+", "ON-CHAIN SALE",
     ["Built the draw engine for the live prize draws",
      "Signed, nonce-bound reward-claim flow",
      "Nine-screen Telegram console with kill switches"],
     ["Python", "FastAPI", "PostgreSQL", "Redis"], False),
    ("eclipse-fm", "Eclipse FM", "AI music platform, launches soon", "4", "INSTRUMENT AGENTS",
     ["People live-code music while AI agents compose",
      "A manager agent orchestrates the four specialists",
      "Credit and subscription billing, built end to end"],
     ["React", "Express", "Python", "pgvector"], True),
    ("sweep", "SWEEP", "Agent-native project tool", "100%", "TEST-COVERAGE GATE",
     ["Meeting notes become GitHub-linked tasks",
      "Merges need a critic score of 8+ and green CI",
      "Built end to end, with MCP tools for agents"],
     ["Next.js", "Bun", "PostgreSQL", "MCP"], False),
    ("swarm-skills", "swarm-skills", "Review and audit skills for AI agents", "7", "SKILLS",
     ["A fresh critic scores every change out of 10",
      "Built as sole author, with an eval harness",
      "Two audits merged into GitHub's awesome-copilot"],
     ["Agent skills", "Evals", "npx installer"], True),
    ("vault-sdk", "Vault SDK", "Secrets manager for AI agents on Sui", "65", "PAGES OF DOCS",
     ["Credentials encrypted on-chain, per recipient",
      "I built its developer experience",
      "Documentation site and the 2.0.1 npm release"],
     ["Sui", "npm", "Documentation"], True),
    ("4fans", "4Fans", "Football fan community, live at 4fans.club", "3,200+", "TESTS",
     ["Live scores for 125 competitions",
      "160+ API endpoints, 86 reversible migrations",
      "Built solo over 14 months, and I run it"],
     ["FastAPI", "PostgreSQL", "Playwright", "Railway"], True),
    ("subtitle-it", "subtitle-it", "Open-source Claude Code plugin", "6,536", "SUBTITLE DOWNLOADS",
     ["Turkish subtitles that sound like people talking",
      "35 films on 6 subtitle sites, by 5 Dec 2026",
      "Learns from the lines you fix"],
     ["Claude Code", "Python", "ffmpeg", "Whisper"], True),
]


def banner(t):
    """Text on top, the five steps across the bottom. The name and tagline stay readable on a phone."""
    w, h = 1280, 440
    xs, y = [132, 386, 640, 894, 1148], 326
    run = xs[4] - xs[0]
    labels = "\n".join(
        '<text x="%d" y="%d" class="mono step%s">%s</text>' % (x, y + 70, " last" if i == 4 else "", escape(s))
        for i, (x, s) in enumerate(zip(xs, BANNER["steps"])))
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
    <stop offset="0" stop-color="{t['line']}"/>
    <stop offset="0.6" stop-color="{t['line']}"/>
    <stop offset="1" stop-color="{t['accent']}"/>
  </linearGradient>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .eyebrow {{ font-size: 31px; font-weight: 600; letter-spacing: 3px; fill: {t['accent']}; }}
    .name {{ font-size: 88px; font-weight: 700; letter-spacing: -2px; fill: {t['fg']}; }}
    .tag {{ font-size: 40px; font-weight: 400; fill: {t['muted']}; }}
    .step {{ font-size: 31px; fill: {t['muted']}; text-anchor: middle; }}
    .last {{ fill: {t['accent']}; font-weight: 600; }}
    .runner {{ animation: run 5s cubic-bezier(.45,0,.55,1) 3; }}
    .ring {{ transform-origin: {xs[4]}px {y}px; animation: ring 5s ease-out 3; }}
    @keyframes run {{
      0% {{ transform: translateX(0); opacity: 0; }}
      8% {{ opacity: 1; }}
      72% {{ transform: translateX({run}px); opacity: 1; }}
      80%, 100% {{ transform: translateX({run}px); opacity: 0; }}
    }}
    @keyframes ring {{
      0%, 70% {{ transform: scale(1); opacity: 0; }}
      74% {{ transform: scale(1); opacity: .55; }}
      100% {{ transform: scale(1.9); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{ .runner, .ring {{ animation: none; opacity: 0; }} }}
  </style>
</defs>

<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#bg)" stroke="{t['border']}" stroke-width="2"/>
<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="17" fill="url(#dots)" mask="url(#m)"/>

<text x="74" y="94" class="mono eyebrow">{escape(BANNER["eyebrow"])}</text>
<text x="70" y="186" class="sans name">{escape(BANNER["name"])}</text>
<text x="73" y="248" class="sans tag">{escape(BANNER["tagline"])}</text>

<line x1="{xs[0]}" y1="{y}" x2="{xs[4]}" y2="{y}" stroke="url(#line)" stroke-width="4"/>
<circle class="ring" cx="{xs[4]}" cy="{y}" r="25" fill="none" stroke="{t['accent']}" stroke-width="4" opacity="0"/>

<circle cx="{xs[0]}" cy="{y}" r="22" fill="{t['node']}" stroke="{t['line']}" stroke-width="4" stroke-dasharray="8 5.8"/>
<circle cx="{xs[1]}" cy="{y}" r="22" fill="{t['node']}" stroke="{t['muted']}" stroke-width="4"/>
<rect x="{xs[2] - 19}" y="{y - 19}" width="38" height="38" rx="4.5" fill="{t['node']}" stroke="{t['muted']}" stroke-width="4" transform="rotate(45 {xs[2]} {y})"/>
<circle cx="{xs[3]}" cy="{y}" r="22" fill="{t['node']}" stroke="{t['muted']}" stroke-width="4"/>
<circle cx="{xs[4]}" cy="{y}" r="25" fill="{t['accent']}"/>
<path d="M{xs[4] - 11.5} {y + 0.5} l8.5 8.5 l15 -17.5" fill="none" stroke="{t['check']}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<circle class="runner" cx="{xs[0]}" cy="{y}" r="8" fill="{t['accent']}" opacity="0"/>

{labels}
</svg>
"""


def tile(t, name, tagline, figure, caption, facts, stack, linked):
    """A 410x220 image with a 3px clear margin, so two tiles side by side get an even gutter."""
    w, h, m = 410, 220, 3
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
    alt = f"{name}. {tagline}. {figure} {caption.lower()}. " + ". ".join(facts) + ". Stack: " + ", ".join(stack) + "."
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
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .name {{ font-size: 19px; font-weight: 600; fill: {t['fg']}; }}
    .tag {{ font-size: 13px; fill: {t['muted']}; }}
    .fig {{ font-size: 29px; font-weight: 700; letter-spacing: -0.5px; fill: {t['accent']}; text-anchor: end; }}
    .cap {{ font-size: 9.5px; font-weight: 600; letter-spacing: 1.2px; fill: {t['muted']}; text-anchor: end; }}
    .fact {{ font-size: 13.5px; fill: {t['fg']}; }}
    .chip {{ font-size: 11px; fill: {t['chip_fg']}; text-anchor: middle; }}
  </style>
</defs>

<rect x="{m + 0.5}" y="{m + 0.5}" width="{w - 2 * m - 1}" height="{h - 2 * m - 1}" rx="10" fill="url(#bg)" stroke="{t['border']}"/>
<rect x="{m + 1}" y="{m + 1}" width="{w - 2 * m - 2}" height="{h - 2 * m - 2}" rx="9.5" fill="url(#dots)" mask="url(#m)"/>

<text x="{m + 20}" y="{m + 41}" class="sans name">{escape(name)}</text>
<text x="{m + 20}" y="{m + 62}" class="sans tag">{escape(tagline)}</text>
<text x="{w - m - 20}" y="{m + 46}" class="sans fig">{escape(figure)}</text>
<text x="{w - m - 20}" y="{m + 62}" class="mono cap">{escape(caption)}</text>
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
