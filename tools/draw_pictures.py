"""The pictures of the profile page: python tools/draw_pictures.py [name ...]

Without a name it draws all of them into .github/assets/, each as <name>-wide.svg and <name>-narrow.svg (for phones), and
a PNG of each into tools/look/ to check it by. A button has one version, <name>.svg. The colours, the shapes, the rules and what the script needs stand in kit.py.

The README has a header, three pictures, a title for each part, a tile for each project and a button for each link. A tile is
larger than the kit's card: two stand in a row. It has the red arrow only when it leads somewhere.
"""
from __future__ import annotations

from pathlib import Path

from kit import (LIGHT_GREY, PAGE, RED, SOFT_WHITE, TITLE, WHITE, Icon, PICTURES, Picture, button, go, mix, panel,
                 picture, run, section)

HERE = Path(__file__).resolve().parent
Pair = tuple[Picture, Picture]


# The header and the diagrams

@picture
def header() -> Pair:
    title, desc = "Furkan Reha", "Furkan Reha, Senior Full Stack Engineer in Istanbul. AI products, from MVP to production."

    wide = Picture(900, 236, title, desc)
    wide.fox_in_coat(640, 14, 221.25)
    wide.text(40, 106, title, 62, weight=700, font=TITLE)
    wide.text(40, 152, "AI products, from MVP to production", 24, weight=500)
    wide.text(40, 186, "Senior Full Stack Engineer in Istanbul", 17.5, LIGHT_GREY)

    narrow = Picture(376, 200, title, desc)
    narrow.fox(24, 24, 44)
    narrow.text(24, 112, title, 44, weight=700, font=TITLE)
    narrow.text(24, 145, "AI products, from MVP to production", 17.5, weight=500)
    narrow.text(24, 171, "Senior Full Stack Engineer in Istanbul", 16, LIGHT_GREY)
    return wide, narrow


# A number, the words under it, and the shorter ones for a phone.
PROOF = (("$10M+", "license sale whose prize", "draws run on my engine", "license sale, draws run by my engine"),
         ("4,900+", "automated tests on 4Fans,", "which I built alone", "tests on 4Fans, which I built alone"),
         ("17,000+", "downloads of subtitles made", "with my open-source plugin", "downloads of my plugin\u2019s subtitles"),
         ("11,000+", "beta users on AgentXYZ,", "whose backend I built", "beta users on a backend I built"),
         ("20+", "client launches where I led", "the software architecture", "launches where I led architecture"),
         ("#1", "in Computer Science at", "Sabanc\u0131, with a 3.99 GPA", "in Computer Science, with a 3.99 GPA"))


@picture
def in_numbers() -> Pair:
    title = "My Work in Numbers"
    desc = f"{title}: " + ". ".join(f"{number} {first} {second}" for number, first, second, _ in PROOF) + "."

    wide = Picture(900, 330, title, desc)
    wide.heading(title)
    narrow = Picture(376, 604, title, desc)
    narrow.heading(title)
    for i, (number, first, second, short) in enumerate(PROOF):
        words = (WHITE, 500) if i == 0 else (LIGHT_GREY, 400)
        x, y = 36 + 280 * (i % 3), 72 + 120 * (i // 3)
        (wide.step if i else wide.main)(x, y, 268, 108)
        wide.text(x + 24, y + 40, number, 30, weight=700, font=TITLE)
        wide.text(x + 24, y + 67, first, 16, *words)
        wide.text(x + 24, y + 89, second, 16, *words)
        y = 72 + 85 * i
        (narrow.step if i else narrow.main)(24, y, 328, 75)
        narrow.text(48, y + 36, number, 28, weight=700, font=TITLE)
        narrow.text(48, y + 60, short, 16, *words)
    return wide, narrow


WORK = (("Evals", "how often it is right"), ("Guardrails", "stop a wrong answer"), ("Data", "sources it can rely on"),
        ("Billing", "a retry charges once"), ("Tests", "run before each merge"), ("Monitoring", "shows what breaks"))


@picture
def demo_to_product() -> Pair:
    title = "From a Demo to a Product"
    desc = ("A demo works once. A product is one that people rely on and pay for. Between the two stand evals, guardrails, "
            "data, billing, tests and monitoring.")

    wide = Picture(900, 310, title, desc)
    wide.heading(title, "the part in between is my work")
    wide.step(36, 144, 132, 60)
    wide.text(60, 170, "Demo", 19, weight=700, font=TITLE)
    wide.text(60, 192, "works once", 16, LIGHT_GREY)
    wide.arrow(174, 174, 204, 174)
    for i, (name, what) in enumerate(WORK):
        x, y = 208 + 226 * (i % 2), 72 + 72 * (i // 2)
        wide.step(x, y, 218, 60)
        wide.text(x + 24, y + 26, name, 19, weight=700, font=TITLE)
        wide.text(x + 24, y + 48, what, 16, LIGHT_GREY)
    wide.arrow(658, 174, 688, 174)
    wide.main(692, 72, 172, 204)
    wide.text(716, 160, "Product", 19, weight=700, font=TITLE)
    wide.text(716, 184, "people rely on it", 16, weight=500)
    wide.text(716, 206, "and pay for it", 16, weight=500)

    narrow = Picture(376, 624, title, desc)
    narrow.heading(title, "the part in between is my work")
    narrow.step(24, 90, 328, 44)
    narrow.text(48, 118.5, "Demo", 19, weight=700, font=TITLE)
    narrow.text(336, 118, "works once", 16, LIGHT_GREY, align="end")
    narrow.arrow(188, 140, 188, 164)
    for i, (name, what) in enumerate(WORK):
        y = 168 + 54 * i
        narrow.step(24, y, 328, 44)
        narrow.text(48, y + 28.5, name, 19, weight=700, font=TITLE)
        narrow.text(336, y + 28, what, 16, LIGHT_GREY, align="end")
    narrow.arrow(188, 488, 188, 512)
    narrow.main(24, 516, 328, 78)
    narrow.text(48, 548, "Product", 19, weight=700, font=TITLE)
    narrow.text(48, 574, "people rely on it and pay for it", 17, weight=500)
    return wide, narrow


def club_news() -> Pair:
    title = "An AI Newsroom That Checks Itself"
    desc = "On 4Fans, AI writes the club news, code and a second AI check it, and it is published every day."
    steps = (("AI writes", "the club news"), ("Code and AI check", "every fact"), ("Published", "every day"))

    wide = Picture(900, 176, title, desc)
    wide.heading(title)
    narrow = Picture(376, 372, title, desc)
    narrow.heading(title)
    for i, (name, what) in enumerate(steps):
        x, y, main = 36 + 288 * i, 72 + 94 * i, i == 2
        for p, left, top, w in ((wide, x, 72, 252), (narrow, 24, y, 328)):
            (p.main if main else p.step)(left, top, w, 66)
            p.text(left + 24, top + 28, name, 19, weight=700, font=TITLE)
            p.text(left + 24, top + 51, what, 17, WHITE if main else LIGHT_GREY, 500 if main else 400)
        if i:
            wide.arrow(x - 30, 105, x - 4, 105)
            narrow.arrow(188, y - 24, 188, y - 4)
    return wide, narrow


@picture
def four_fans() -> Pair:
    return panel("4Fans", club_news(), "Visit 4Fans")


# The icons, all Soft White because the tiles are not groups. An icon is about 56 wide and 46 high.

def box(p: Picture, x: float, y: float, w: float, h: float, share: float = 1, cut: float = 8) -> None:
    p.shape(p.outline(x, y, w, h, cut), mix(SOFT_WHITE, share))


def forecasters_icon(p: Picture, x: float, y: float) -> None:
    """24 of them."""
    for i in range(24):
        p.shape(f"M{x + 9.4 * (i % 6)} {y + 5 + 9.4 * (i // 6)}h7v7h-7Z", SOFT_WHITE)


def music_icon(p: Picture, x: float, y: float) -> None:
    for i, height in enumerate((14, 30, 46, 22, 38, 16)):
        p.shape(f"M{x + 9.6 * i} {y + 23 - height / 2}h6v{height}h-6Z", SOFT_WHITE)


def tasks_icon(p: Picture, x: float, y: float) -> None:
    for i, length in enumerate((32, 32, 20)):
        p.diamond(x + 8, y + 7 + 16 * i, r=7)
        p.shape(f"M{x + 22} {y + 4 + 16 * i}h{length}v6h-{length}Z", SOFT_WHITE)


def ticket_icon(p: Picture, x: float, y: float) -> None:
    p.shape(f"M{x} {y + 6}h54v11l-6 6l6 6v11h-54v-11l6 -6l-6 -6Z", SOFT_WHITE)
    p.diamond(x + 27, y + 23, PAGE, r=9)


def review_icon(p: Picture, x: float, y: float) -> None:
    p.shape(f"M{x} {y}H{x + 44}L{x + 54} {y + 10}V{y + 34}H{x + 24}L{x + 12} {y + 46}V{y + 34}H{x}Z", SOFT_WHITE)
    p.line(f"M{x + 16} {y + 17}L{x + 24} {y + 25}L{x + 39} {y + 10}", PAGE, 5)


def lock_icon(p: Picture, x: float, y: float) -> None:
    p.line(f"M{x + 16} {y + 22}V{y + 11}L{x + 23} {y + 4}H{x + 31}L{x + 38} {y + 11}V{y + 22}", SOFT_WHITE, 6)
    box(p, x + 5, y + 20, 44, 26)
    p.diamond(x + 27, y + 33, PAGE, r=6)


def film_icon(p: Picture, x: float, y: float) -> None:
    box(p, x, y + 2, 54, 42)
    p.shape(f"M{x + 8} {y + 24}h38v5h-38ZM{x + 15} {y + 33}h24v5h-24Z", PAGE)


def skills_icon(p: Picture, x: float, y: float) -> None:
    for i in range(3):
        box(p, x + 8 * i, y + 1 + 9 * i, 38, 26, 1, 7)
        if i < 2:  # a dark edge under the next one
            p.shape(p.outline(x + 8 * i + 5, y + 7 + 9 * i, 44, 32, 7), PAGE)


def hook_icon(p: Picture, x: float, y: float) -> None:
    """A web page with a warning on it."""
    box(p, x, y + 2, 54, 42)
    p.shape(f"M{x} {y + 11}h54v4h-54ZM{x + 24.5} {y + 20}h5v11h-5ZM{x + 24.5} {y + 34}h5v5h-5Z", PAGE)


def graph_icon(p: Picture, x: float, y: float) -> None:
    """The two bright points touch every line."""
    p.line(f"M{x + 6} {y + 6}L{x + 14} {y + 23}L{x + 6} {y + 40}M{x + 14} {y + 23}H{x + 40}"
           f"M{x + 48} {y + 6}L{x + 40} {y + 23}L{x + 48} {y + 40}", mix(SOFT_WHITE, .5))
    for a, b in ((6, 6), (6, 40), (48, 6), (48, 40)):
        p.diamond(x + a, y + b, mix(SOFT_WHITE, .5), r=6)
    for a in (14, 40):
        p.diamond(x + a, y + 23, r=9)


def pitch_icon(p: Picture, x: float, y: float) -> None:
    box(p, x, y + 4, 54, 38)
    p.shape(f"M{x + 25} {y + 4}h4v38h-4ZM{x} {y + 14}h11v18h-11v-4h7v-10h-7ZM{x + 54} {y + 14}h-11v18h11v-4h-7v-10h7Z", PAGE)
    p.diamond(x + 27, y + 23, PAGE, r=8)


def order_icon(p: Picture, x: float, y: float) -> None:
    p.line(f"M{x + 18} {y + 9}H{x + 27}V{y + 23}H{x + 36}M{x + 18} {y + 37}H{x + 27}V{y + 23}")
    box(p, x, y + 1, 20, 16, .55, 5)
    box(p, x, y + 29, 20, 16, .55, 5)
    box(p, x + 34, y + 13, 22, 20, 1, 6)


def signal_icon(p: Picture, x: float, y: float) -> None:
    for i, height in enumerate((14, 24, 34, 44)):
        p.shape(f"M{x + 14 * i} {y + 45 - height}h10v{height}h-10Z", mix(SOFT_WHITE, 1 if i < 2 else .35))


def image_icon(p: Picture, x: float, y: float) -> None:
    box(p, x, y + 2, 54, 42)
    p.shape(f"M{x + 6} {y + 38}L{x + 20} {y + 24}L{x + 27} {y + 31}L{x + 36} {y + 22}L{x + 46} {y + 32}V{y + 38}Z", PAGE)
    p.diamond(x + 15, y + 14, PAGE, r=6)


# The tiles, titles, cards and buttons

def tile(name: str, icon: Icon, kind: str, lines: tuple[str, ...], small: str, leads: bool) -> Pair:
    """The wide one stands two in a row, and the narrow one is a row of its own. The space to the next one is part of the
    wide picture. Two take 822 of the 823 that GitHub's text is wide on a screen of 1280."""
    drawn = []
    for width in (405, 376):
        last = 105 + 23 * (len(lines) - 1) + (32 if small else 0)
        p = Picture(width, last + 24, name, f"{name}, {kind}. {' '.join(lines)}", edge=20)
        icon(p, 24, 24)
        p.text(96, 43, name, 21, weight=700, font=TITLE)
        p.text(96, 67, kind, 16, LIGHT_GREY)
        for i, words in enumerate(lines):
            p.text(24, 105 + 23 * i, words, 17, weight=500)
        if small:
            p.text(24, last, small, 16, LIGHT_GREY)
        if leads:
            go(p, width - 24, last - 5.5)
        drawn.append(p)
    drawn[0].width += 6
    return drawn[0], drawn[1]


TILES = {
    "43": ("43", forecasters_icon, "AI prediction platform",
           ("24 AI forecasters, with evidence for every", "call. From prototype to billable SaaS."),
           "Next.js, TypeScript, PostgreSQL, Python", False),
    "eclipse-fm": ("Eclipse FM", music_icon, "AI music platform",
                   ("Five AI agents compose live with you.", "I built it end to end, billing included."),
                   "React, Express, Python, pgvector", True),
    "sweep": ("SWEEP", tasks_icon, "Runs Swarm\u2019s engineering",
              ("Turns team calls into tasks for people and", "AI agents. 1,800+ tests, 100% coverage."),
              "Next.js, Bun, PostgreSQL, MCP", False),
    "license-sale": ("Agent License Sale", ticket_icon, "10,000+ licenses sold for $10M+",
                     ("My engine picks the winners of its live", "draws, and every draw can be proven."),
                     "Python, FastAPI, PostgreSQL, Redis", False),
    "swarm-skills": ("Swarm Skills", review_icon, "Code reviews for coding agents",
                     ("Two are in GitHub\u2019s own awesome-copilot,", "a collection with 42,000+ stars."),
                     "Agent skills, evals", True),
    "vault-sdk": ("Vault SDK", lock_icon, "Secrets manager for AI agents",
                  ("I own its developer experience: 50+ pages", "of docs, the agent skill, the npm release."),
                  "Documentation, npm, agent skills", True),
    "subtitle-it": ("Subtitle It", film_icon, "Turkish subtitles for any film",
                    ("They sound like people talking.", "17,000+ downloads across 68 films."),
                    "Claude Code, Python, ffmpeg", True),
    "skills": ("Skills", skills_icon, "Agent skills for daily work",
               ("PR Critic has a fresh agent review every", "pull request and score it out of ten."),
               "Claude Code, Codex, Cursor", True),
    # From the university. The names are short ones, and the README links each to its repository.
    "phishing-detection": ("Phishing Detection", hook_icon, "Machine learning, Python",
                           ("Eight classifiers on 11,055 websites",), "", True),
    "vertex-cover": ("Vertex Cover", graph_icon, "Algorithms, C++17", ("Proven within twice the optimum",), "", True),
    "football-visualization": ("Football Visualization", pitch_icon, "Data visualization, Python",
                               ("Shot maps and xG from real matches",), "", True),
    "micro-topic-labelling": ("Micro-Topic Labelling", order_icon, "Active learning, Python",
                              ("Six ways to ask an expert less",), "", True),
    "wsn-game-theory": ("WSN Game Theory", signal_icon, "Wireless security, NumPy",
                        ("When jamming a network pays off",), "", True),
    "interfacegan-blendgan": ("InterFaceGAN \u00d7 BlendGAN", image_icon, "Generative AI, face editing",
                              ("Edits a face, then turns it into art",), "", True),
}
SECTIONS = {"swarm": "At Swarm Network", "own": "On My Own", "before": "Before Swarm", "research": "Research and Algorithms"}
BUTTONS = {"linkedin": ("LinkedIn", 125), "email": ("Email", 104), "swarm-network": ("Swarm Network", 181),
           "read-the-paper": ("Read the Paper", 175)}

for name, parts in TILES.items():
    PICTURES[f"tile-{name}"] = lambda parts=parts: tile(*parts)
for name, words in SECTIONS.items():
    PICTURES[f"section-{name}"] = lambda words=words: section(words)
for name, parts in BUTTONS.items():
    PICTURES[f"button-{name}"] = lambda parts=parts: button(*parts)


if __name__ == "__main__":
    run(HERE.parent / ".github" / "assets", HERE / "look")
