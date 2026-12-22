"""Refresh public-only GitHub statistics and latest published RSS posts."""
from collections import Counter
from html import escape, unescape
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit, quote
import json
import os
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
USER = "organic4597"
BLOG = "https://blog.pyochang.online/rss.xml"

def fetch(url):
    headers = {"User-Agent": "organic4597-profile/1.0"}
    if urlsplit(url).hostname == "api.github.com":
        headers["Accept"] = "application/vnd.github+json"
        if os.environ.get("PROFILE_GITHUB_TOKEN"):
            headers["Authorization"] = "Bearer " + os.environ["PROFILE_GITHUB_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=25) as response:
        return response.read(8 * 1024 * 1024)

def public_repos():
    result = []
    for page in range(1, 11):
        rows = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&page={page}"))
        if not isinstance(rows, list):
            raise ValueError("GitHub returned unexpected data")
        result.extend(r for r in rows if r.get("private") is False and not r.get("fork") and not r.get("archived") and r.get("name") != USER)
        if len(rows) < 100:
            return result
    raise ValueError("Pagination limit reached")

def render_stats(repos):
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    forks = sum(r.get("forks_count", 0) for r in repos)
    langs = Counter(r["language"] for r in repos if r.get("language"))
    metrics = [(len(repos), "PUBLIC PROJECTS"), (stars, "STARS"), (forks, "FORKS"), (len(langs), "LANGUAGES")]
    sections = []
    for i, (n, label) in enumerate(metrics):
        x = 24 + i * 228
        sections.append(f'<rect x="{x}" y="24" width="216" height="89" rx="10" fill="#192846" stroke="#344A70"/><text x="{x+16}" y="51" fill="#A9BCDF" font-size="12" letter-spacing="1">{label}</text><text x="{x+16}" y="96" font-size="36" font-weight="700" fill="#F1F5FF">{n}</text>')
    summary = "  ·  ".join(f"{lang} {count}" for lang, count in langs.most_common(5))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="164" viewBox="0 0 960 164" role="img" aria-label="Public GitHub project statistics">'
            '<rect x=".5" y=".5" width="959" height="163" rx="14" fill="#111D33" stroke="#344A70"/>'
            '<g font-family="Arial,Helvetica,sans-serif">' + "".join(sections)
            + f'<text x="24" y="143" fill="#8CB1FF" font-size="14">PRIMARY LANGUAGES</text><text x="190" y="143" fill="#C8D6F0" font-size="14">{escape(summary or "No language data")}</text></g></svg>\n')

def markdown_title(raw):
    cleaned = " ".join(unescape(raw).split())[:180]
    # HTML entities prevent feed titles from becoming markup in the README.
    return "".join(f"&#{ord(c)};" if c in "&<>[]()!*_`\\|" else c for c in cleaned)

def render_blog(data):
    entries = []
    seen = set()
    for item in ET.fromstring(data).findall("./channel/item"):
        raw = item.findtext("title") or ""
        link = (item.findtext("link") or "").strip()
        parsed = urlsplit(link)
        if parsed.scheme != "https" or parsed.netloc != "blog.pyochang.online" or not parsed.path.startswith("/") or link in seen or not raw.strip():
            continue
        seen.add(link)
        safe_link = quote(link, safe=":/?&=#%+;,@~-._")
        entries.append(f"- [{markdown_title(raw)}]({safe_link})")
        if len(entries) == 5:
            break
    if not entries:
        raise ValueError("RSS feed contained no valid entries")
    entries.append("\n[All posts ↗](https://blog.pyochang.online/)")
    return "\n".join(entries)

def main():
    repos = public_repos()
    stats = render_stats(repos)
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    forks = sum(r.get("forks_count", 0) for r in repos)
    summary = f"**{len(repos)}** public projects · **{stars}** stars · **{forks}** forks"
    blog = render_blog(fetch(BLOG))
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- BLOG:START -->", "<!-- BLOG:END -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError("Blog markers missing or ambiguous")
    new = text[:text.index(start)+len(start)] + "\n" + blog + "\n" + text[text.index(end):]
    start, end = "<!-- STATS:START -->", "<!-- STATS:END -->"
    if new.count(start) != 1 or new.count(end) != 1 or new.index(start) >= new.index(end):
        raise ValueError("Stats markers missing or ambiguous")
    new = new[:new.index(start)+len(start)] + "\n" + summary + "\n" + new[new.index(end):]
    (ROOT / "assets" / "activity.svg").write_text(stats, encoding="utf-8", newline="\n")
    readme.write_text(new, encoding="utf-8", newline="\n")

if __name__ == "__main__":
    main()
