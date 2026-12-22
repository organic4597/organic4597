"""Build the wide and compact views of the same public terminal, without external assets."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AWARDS = (
    "제2회 전라남도 웹취약점 경진대회 최우수상",
    "2022 KOSPO 웹서비스 정보보안 경진대회 우수상",
)
FOCUS = (
    ("runtime", "Linux / eBPF / Falco"),
    ("policy", "Kubernetes / OPA / Zero Trust"),
    ("privacy", "DLP / on-device inference"),
)
PROJECTS = (
    ("ai-dlp-proxy", "LLM data protection"),
    ("strokespan", "iPad-PC streaming"),
    ("local-meeting", "on-device Korean speech"),
    ("synalogue", "self-hosted workspace"),
)


def transcripts(totals):
    return "\n".join([
        "organic4597@obsecurity:~$ whoami", "pyochangwoo / Information Security",
        "defensive security engineering", "", "$ cat lab/focus",
        *(f"{k:12}{v}" for k, v in FOCUS), "", "$ ls lab/projects",
        *(f"{k:16}{v}" for k, v in PROJECTS), "", "$ cat honors",
        *(f"{i:02}  {v}" for i, v in enumerate(AWARDS, 1)), "", "$ cat public.stats",
        f"projects {totals[0]} / stars {totals[1]} / forks {totals[2]}", "",
    ])


def art_group():
    # The seed is a repository-owned local SVG. Only its original 84x54 ASCII glyphs
    # are reused, never an externally supplied SVG or embedded bitmap.
    seed = (ROOT / "assets" / "portrait.svg").read_text(encoding="utf-8")
    start = '<g id="art" xml:space="preserve">'
    if seed.count(start) != 1:
        raise ValueError("Missing or ambiguous portrait group")
    art = start + seed.split(start, 1)[1].split("</g>", 1)[0] + "</g>"
    if art.count("<text ") != 54:
        raise ValueError("Expected the original 54 rows of portrait characters")
    return art


def render_terminal(totals, *, compact=False):
    width, height = (400, 860) if compact else (980, 610)
    draw = []

    def txt(x, y, value, cls):
        draw.append(f'<text x="{x}" y="{y}" class="{cls}">{escape(str(value))}</text>')

    def rule(x1, x2, y):
        draw.append(f'<path d="M{x1} {y}H{x2}" stroke="#324843" stroke-width="1"/>')

    def heading(x, y, cmd):
        txt(x, y, "$", "prompt"); txt(x + 17, y, cmd, "section")

    def kv(x, y, gap, label, value):
        txt(x, y, label, "label"); txt(x + gap, y, value, "value")

    svg_art = art_group()
    # Header, portrait, telemetry and footer live on one continuous phosphor surface.
    draw.append('<circle cx="23" cy="25" r="4" fill="#8bdbc1"/>')
    txt(37, 30, "organic4597@obsecurity:~", "host")
    txt(width - (91 if compact else 118), 29, "PUBLIC  /  01", "tiny")
    rule(17, width - 17, 48)
    if compact:
        draw.append('<use xlink:href="#art" transform="translate(8 70) scale(.465)"/>')
        heading(207, 105, "whoami")
        txt(207, 144, "pyochangwoo", "name")
        txt(207, 177, "Information", "intro")
        txt(207, 198, "Security major", "intro")
        txt(207, 237, "Defensive security", "small")
        txt(207, 256, "engineering", "small")
        rule(19, 381, 322)
        x, gap = 24, 99
        head_focus, head_projects, head_awards = 352, 485, 654
        first_focus, first_project, first_award = 382, 515, 685
        footer_y = 781
    else:
        draw.append('<use xlink:href="#art" transform="translate(20 68) scale(.895)"/>')
        x, gap = 410, 120
        heading(x, 83, "whoami")
        txt(x, 124, "pyochangwoo", "name")
        txt(x, 151, "Information Security major / Defensive engineering", "intro")
        head_focus, head_projects, head_awards = 191, 315, 466
        first_focus, first_project, first_award = 219, 344, 496
        footer_y = 555
    heading(x, head_focus, "cat lab/focus")
    for i, (label, value) in enumerate(FOCUS):
        kv(x, first_focus + i * 25, gap, label, value)
    heading(x, head_projects, "ls lab/projects")
    for i, (label, value) in enumerate(PROJECTS):
        kv(x, first_project + i * 25, 132 if compact else 157, label, value)
    heading(x, head_awards, "cat honors")
    for i, award in enumerate(AWARDS):
        y = first_award + i * (34 if compact else 28)
        txt(x, y, f"0{i+1}", "number")
        txt(x + (23 if compact else 32), y, award, "award")
    rule(17, width - 17, footer_y)
    if compact:
        txt(24, footer_y + 25, "PUBLIC GIT", "tiny")
        for i, (label, n) in enumerate(zip(("PROJECTS","STARS","FORKS"), totals)):
            txt(24+i*127, footer_y+57, n, "stat")
            txt(54+i*127, footer_y+55, label, "tiny")
    else:
        txt(32, footer_y + 32, "PUBLIC GIT", "tiny")
        for i, (label, n) in enumerate(zip(("PROJECTS","STARS","FORKS"), totals)):
            x = 410 + i * 171
            txt(x, footer_y+34, n, "stat")
            txt(x+38, footer_y+31, label, "tiny")
    desc = escape(transcripts(totals).strip().replace("\n", " · "))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">organic4597 / public security terminal</title><desc id="desc">{desc}</desc>
<style>
text {{font-family:ui-monospace,"SFMono-Regular",Consolas,"Liberation Mono",monospace;}}
#art text {{font:8.25px ui-monospace,Consolas,"Liberation Mono",monospace;font-variant-ligatures:none;white-space:pre}}
.w {{fill:#daf0dd}} .g {{fill:#7ca8a1}} .b {{fill:#57d8ff}} .p {{fill:#9abaa9}}
.h {{fill:#557772}} .t {{fill:#547876}} .d {{fill:#172328}}
.host {{font-size:{14 if compact else 16}px;fill:#ccdfd6;font-weight:600}}
.tiny {{font-size:{9 if compact else 11}px;letter-spacing:.8px;fill:#91b5aa}}
.prompt {{font-size:14px;fill:#71dbb8;font-weight:700}} .section {{font-size:{14 if compact else 16}px;fill:#8ee5c1;font-weight:700}}
.name {{font-size:{22 if compact else 32}px;fill:#eef6ee;font-weight:700}}
.intro {{font-size:{13 if compact else 14}px;fill:#b4c8bf}} .small {{font-size:12px;fill:#9db7ac}}
.label {{font-size:{13 if compact else 15}px;fill:#9ab6aa}}
.value {{font-size:{13 if compact else 15}px;fill:#d3e4dc}}
.number {{font-size:12px;fill:#77b9ac}} .award {{font:600 {13 if compact else 16}px "Malgun Gothic","Apple SD Gothic Neo","Noto Sans CJK KR","Noto Sans KR",sans-serif;fill:#d9e8db}}
.stat {{font-size:20px;fill:#b8efd9;font-weight:700}}
.sweep {{animation:sweep 7s ease-in-out infinite}}
@keyframes sweep {{0%,15%{{transform:translateX(-300px)}}85%,100%{{transform:translateX({width+280}px)}}}}
@media (prefers-reduced-motion:reduce) {{.sweep{{display:none;animation:none}}}}
</style>
<defs>{svg_art}
<g id="readout">{"".join(draw)}</g>
<linearGradient id="beam"><stop stop-color="#6adab4" stop-opacity="0"/><stop offset=".46" stop-color="#8ceacd" stop-opacity=".40"/><stop offset=".56" stop-color="#c6fff0" stop-opacity=".59"/><stop offset="1" stop-color="#6adab4" stop-opacity="0"/></linearGradient>
<mask id="phosphor" maskUnits="userSpaceOnUse" x="0" y="0" width="{width}" height="{height}" style="mask-type:alpha"><use xlink:href="#readout"/></mask>
</defs>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="12" fill="#10191e" stroke="#2c423f"/>
<use xlink:href="#readout"/><g mask="url(#phosphor)"><g class="sweep"><path fill="url(#beam)" d="M-100 0H34L208 {height}H74Z"/></g></g>
</svg>\n'''


def build_outputs(repos):
    totals = (len(repos), sum(r.get("stargazers_count", 0) for r in repos),
              sum(r.get("forks_count", 0) for r in repos))
    return {"terminal.svg": render_terminal(totals), "terminal-compact.svg": render_terminal(totals, compact=True),
            "terminal.txt": transcripts(totals)}


def readme_terminal():
    # GitHub resolves image URLs inside picture; use public raw URLs for profile embedding.
    base = "https://raw.githubusercontent.com/organic4597/organic4597/main/assets/"
    return (f'<picture>\n  <source media="(max-width: 640px)" srcset="{base}terminal-compact.svg">\n'
            f'  <img src="{base}terminal.svg" width="100%" alt="organic4597의 공개 터미널: '
            'ASCII 초상화, 정보보안 전공, 프로젝트, 경진대회 수상 및 공개 GitHub 통계">\n</picture>')
