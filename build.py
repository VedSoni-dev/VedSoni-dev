#!/usr/bin/env python3
"""Builds the Notes-style README. Edit the lists below, then run: python3 build.py

GitHub can't run CSS in a README and links inside an SVG don't work, so the
note is cut into stacked slices and each one is an image with its own link.
"""
import pathlib
from html import escape

EXPERIENCE = [
    "Co-founder & CTO @ Neocast",
    "AI Engineer @ Texas A&M",
    "CTO @ Cognition",
    "Founder @ EDEN",
    "Research Lead @ ART Lab & DIGIT Lab",
]
PROJECTS = [  # name, one line (about 46 characters max), link
    ("Teachy", "An AI buddy that lives next to your Mac cursor", "https://github.com/VedSoni-dev/teachy"),
    ("OmniWork", "Desktop coding agent with free AI models", "https://github.com/VedSoni-dev/omniwork"),
    ("Oatmeal", "Records meetings, transcribes on your laptop", "https://github.com/VedSoni-dev/oatmeal"),
    ("Openfield", "Open-source Higgsfield. Bring your own keys", "https://github.com/VedSoni-dev/openfield"),
    ("Salon", "Group chats with anyone in history", "https://github.com/VedSoni-dev/salon"),
    ("Backlit", "Your screen glows in the song's colors", "https://github.com/VedSoni-dev/backlit"),
    ("Remold", "Redesign any website just by describing it", "https://github.com/VedSoni-dev/remold"),
]
LINKS = [
    ("vedantsoni.com", "https://www.vedantsoni.com"),
    ("All my builds", "https://builds.vedantsoni.com"),
    ("LinkedIn", "https://www.linkedin.com/in/vedantsonimech"),
    ("X", "https://x.com/VedantRobot"),
]
SITE = "https://www.vedantsoni.com"

W, B, L, T = 440, 9, 36, 70  # width, bezel, left margin, checklist text x
THEMES = {
    "light": dict(bg="#ffffff", ink="#1c1c1e", dim="#7c7c81", gold="#b87a00", tick="#e5a900", ring="#c4c4c7", bezel="#1c1c1e", edge="#8e8e93"),
    "dark": dict(bg="#1c1c1e", ink="#f5f5f7", dim="#98989f", gold="#ffd426", tick="#ffd426", ring="#6c6c70", bezel="#000000", edge="#4a4a4d"),
}
FONT = "-apple-system,BlinkMacSystemFont,'SF Pro Text','Inter','Segoe UI',Roboto,Helvetica,Arial,sans-serif"


def text(x, y, s, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>'


def body(h, c, inner):
    return (f'<rect width="{W}" height="{h}" fill="{c["edge"]}"/><rect x="1.5" width="{W-3}" height="{h}" fill="{c["bezel"]}"/>'
            f'<rect x="{B}" width="{W-2*B}" height="{h}" fill="{c["bg"]}"/>' + inner)


def cap(h, c, top, inner):
    """Rounded end of the phone. The shapes run past the slice so only one end is round."""
    def r(i, rad, fill):
        return f'<rect x="{i}" y="{i if top else -100}" width="{W-2*i}" height="{h+100-i}" rx="{rad}" fill="{fill}"/>'
    return r(0, 58, c["edge"]) + r(1.5, 56.5, c["bezel"]) + r(B, 49, c["bg"]) + inner


def header(c):
    g, k = c["gold"], c["ink"]
    line = f'fill="none" stroke="{g}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    s = '<rect x="160" y="21" width="120" height="34" rx="17" fill="#000"/>'
    s += text(52, 45, "9:41", 16, k, 600)
    s += "".join(f'<rect x="{340+i*5}" y="{41-i*2.5}" width="3.4" height="{4+i*2.5}" rx="1" fill="{k}"/>' for i in range(4))
    s += f'<g fill="none" stroke="{k}" stroke-width="2.2" stroke-linecap="round"><path d="M366 36.5a9 9 0 0 1 12 0"/><path d="M369 40a5 5 0 0 1 6 0"/></g><circle cx="372" cy="43.2" r="1.5" fill="{k}"/>'
    s += f'<rect x="384" y="33.5" width="22" height="11.5" rx="3.6" fill="none" stroke="{k}" stroke-opacity=".45"/><rect x="386" y="35.5" width="18" height="7.5" rx="2" fill="{k}"/><path d="M408 37.5v3.6" stroke="{k}" stroke-opacity=".5" stroke-width="1.6" stroke-linecap="round"/>'
    s += f'<path d="M38 85l-9 9 9 9" {line} style="stroke-width:2.6"/>' + text(46, 100, "Notes", 17, g)
    s += f'<g {line}><path d="M345 91h-4v14h18v-14h-4M350 98V82M345.500 86.500l4.500-4.500 4.500 4.500"/><circle cx="396" cy="94" r="10"/></g>'
    s += "".join(f'<circle cx="{x}" cy="94" r="1.5" fill="{g}"/>' for x in (391.5, 396, 400.5))
    s += text(L, 158, "Vedant Soni", 30, k, 700, 'letter-spacing="-.4"')
    return s + text(L, 194, "I like building cool things", 17, k)


def heading(s, y=36):
    return lambda c: text(L, y, s, 21, c["ink"], 700, 'letter-spacing="-.2"')


def experience(c):
    return heading("Experience")(c) + "".join(
        f'<circle cx="{L+11}" cy="{66+i*38}" r="10.5" fill="none" stroke="{c["ring"]}" stroke-width="1.4"/>'
        + text(T, 72 + i * 38, s, 17, c["ink"]) for i, s in enumerate(EXPERIENCE))


def project(name, line):
    def draw(c):
        return (f'<circle cx="{L+11}" cy="21" r="11" fill="{c["tick"]}"/>'
                f'<path d="M{L+6} 21.500l3.600 3.700 6.600-7.800" fill="none" stroke="{c["bg"]}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>'
                + text(T, 27, name, 17, c["gold"], 500, 'text-decoration="underline"') + text(T, 48, line, 14.5, c["dim"]))
    return draw


def link(name):
    return lambda c: text(L, 23, name, 17, c["gold"], 400, 'text-decoration="underline"')


def footer(c):
    g = c["gold"]
    s = f'<g fill="none" stroke="{g}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    s += '<circle cx="54" cy="44" r="4"/><circle cx="54" cy="58" r="4"/><path d="M64 44h13M64 58h13"/>'
    s += '<path d="M171 50l-9 9a5.500 5.500 0 0 1-8-8l11-11a3.700 3.700 0 0 1 5.500 5.500l-10 10"/>'
    s += '<circle cx="277" cy="51" r="11"/><path d="M273 57l4-13 4 13"/>'
    s += '<path d="M389 42h-9a3 3 0 0 0-3 3v14a3 3 0 0 0 3 3h14a3 3 0 0 0 3-3v-9M386 53l1-4 12-12 3 3-12 12z"/></g>'
    return s + f'<rect x="152" y="96" width="136" height="5" rx="2.500" fill="{c["ink"]}"/>'


slices = [("top", 212, header, "Vedant Soni. I like building cool things.", SITE),
          ("experience", 258, experience, "Experience: " + ", ".join(EXPERIENCE), SITE),
          ("open-source", 50, heading("Open source"), "Open source", "https://github.com/VedSoni-dev?tab=repositories")]
slices += [(n.lower(), 60, project(n, d), f"{n}: {d}", u) for n, d, u in PROJECTS]
slices += [("find-me", 72, heading("Find me", 50), "Find me", SITE)]
slices += [("link-" + n.lower().replace(" ", "-").replace(".", "-"), 36, link(n), n, u) for n, u in LINKS]
slices += [("bottom", 116, footer, "", SITE)]

root = pathlib.Path(__file__).parent
(root / "notes").mkdir(exist_ok=True)
html = []
for name, h, draw, alt, url in slices:
    for theme, c in THEMES.items():
        inner = draw(c)
        art = cap(h, c, name == "top", inner) if name in ("top", "bottom") else body(h, c, inner)
        (root / "notes" / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" font-family="{FONT}">{art}</svg>\n')
    html.append(f'<a href="{url}"><picture><source media="(prefers-color-scheme: dark)" srcset="notes/{name}-dark.svg">'
                f'<img src="notes/{name}-light.svg" width="{W}" align="top" alt="{escape(alt)}"></picture></a>')
(root / "README.md").write_text('<p align="center">\n' + "<br>\n".join(html) + "\n</p>\n")
