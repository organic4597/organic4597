"""Refresh public-only GitHub statistics and latest published RSS posts."""
from html import unescape
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit, quote
import json
import os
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

def render_fetch(repos):
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    forks = sum(r.get("forks_count", 0) for r in repos)
    info = [
        "organic4597@github",
        "-----------------------------",
        "focus     AI security",
        "          Local inference",
        "          Network systems",
        "",
        "lang      Rust, Python, C/C++",
        "          Swift, TypeScript",
        "systems   Linux, Docker, K8s",
        "security  DLP, Falco, OPA",
        "",
        "[ selected work ]",
        "privacy   AI DLP Proxy",
        "stream    StrokeSpan",
        "voice     Local Meeting",
        "collab    SynaLogue",
        "",
        "[ public git ]",
        f"repos {len(repos)}  /  stars {stars}  /  forks {forks}",
        "",
    ]
    portrait = (ROOT / "assets" / "portrait.txt").read_text(encoding="utf-8").splitlines()
    if len(portrait) != len(info) or max(map(len, portrait)) > 25:
        raise ValueError("Portrait and fetch layout do not match")
    rows = [art.ljust(25) + "   " + line if line else art for art, line in zip(portrait, info)]
    return "\n".join(["```text", "$ profile-fetch", "", *rows, "```"])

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
    summary = render_fetch(repos)
    blog = render_blog(fetch(BLOG))
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- BLOG:START -->", "<!-- BLOG:END -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError("Blog markers missing or ambiguous")
    new = text[:text.index(start)+len(start)] + "\n" + blog + "\n" + text[text.index(end):]
    start, end = "<!-- FETCH:START -->", "<!-- FETCH:END -->"
    if new.count(start) != 1 or new.count(end) != 1 or new.index(start) >= new.index(end):
        raise ValueError("Fetch markers missing or ambiguous")
    new = new[:new.index(start)+len(start)] + "\n" + summary + "\n" + new[new.index(end):]
    readme.write_text(new, encoding="utf-8", newline="\n")

if __name__ == "__main__":
    main()
