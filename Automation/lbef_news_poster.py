#!/usr/bin/env python3
"""
LBEF News Poster
================
Takes news links (e.g. pasted straight from a WhatsApp chat), scrapes each
article's title / source / date / summary / image, and adds it to the LBEF CMS
(the same thing as "Add News" -> "Submit & Continue" -> image upload).

Backend (from College-CMS/src/pages/news):
    POST /auth/login           {username, password}
    GET  /news?page=1&limit=N  existing news (used to skip duplicates)
    POST /news                 {title, content, link, source, publishedOn, publishedOnBS}
    PUT  /news/upload/{id}     multipart field "image"

Usage:
    export LBEF_USERNAME=...  LBEF_PASSWORD=...
    python lbef_news_poster.py URL [URL ...]
    python lbef_news_poster.py -f chat.txt          # WhatsApp paste in a file
    pbpaste / wl-paste | python lbef_news_poster.py # links from stdin
Options:
    --dry-run   scrape and show what would be posted, send nothing
    -y/--yes    don't ask for confirmation per item
"""

from __future__ import annotations

import argparse
import getpass
import json
import os
import re
import sys
from dataclasses import dataclass, asdict
from datetime import date, datetime
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

API_BASE = os.environ.get("LBEF_API_BASE", "https://lbef-server.lbef.org/api")
UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/130.0 Safari/537.36"
)
URL_RE = re.compile(r"https?://[^\s<>\"']+")
VIDEO_HOSTS = ("youtube.com", "youtu.be", "tiktok.com", "facebook.com", "fb.watch")
MAX_CONTENT_CHARS = 1500

# Friendly names for sites whose og:site_name is missing or ugly.
SOURCE_NAMES = {
    "businesspana.com": "Businesspana",
    "madhyanhadaily.com": "Madhyanha Daily",
    "ajakoartha.com": "Aajako Artha",
    "bizpati.com": "Bizpati",
    "edusanjal.com": "Edusanjal",
    "khabareducation.com": "Khabar Education",
    "noblekhabar.com": "Noble Khabar",
    "nepalnews.com": "Nepal News",
    "kathmandupost.com": "The Kathmandu Post",
    "onlinekhabar.com": "Onlinekhabar",
    "setopati.com": "Setopati",
    "ekantipur.com": "Kantipur",
    "risingnepaldaily.com": "The Rising Nepal",
    "myrepublica.nagariknetwork.com": "Republica",
    "youtube.com": "YouTube",
    "youtu.be": "YouTube",
    "tiktok.com": "TikTok",
}


@dataclass
class News:
    title: str
    content: str
    link: str
    source: str
    publishedOn: str  # YYYY-MM-DD
    publishedOnBS: str = ""
    image_url: str | None = None

    def payload(self) -> dict:
        d = asdict(self)
        d.pop("image_url")
        return d


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def extract_urls(text: str) -> list[str]:
    seen, out = set(), []
    for u in URL_RE.findall(text):
        u = u.rstrip(".,);]")
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def host_of(url: str) -> str:
    h = urlparse(url).netloc.lower()
    return h[4:] if h.startswith("www.") else h


def ad_to_bs(ad: str) -> str:
    """AD 'YYYY-MM-DD' -> BS 'YYYY-MM-DD'. Needs `pip install nepali-datetime`;
    returns '' if unavailable (the CMS form also leaves it blank)."""
    try:
        import nepali_datetime  # type: ignore

        y, m, d = map(int, ad.split("-"))
        bs = nepali_datetime.date.from_datetime_date(date(y, m, d))
        return f"{bs.year}-{bs.month:02d}-{bs.day:02d}"
    except Exception:
        return ""


def parse_date(value: str | None) -> str | None:
    if not value:
        return None
    value = value.strip()
    for fmt in ("%Y%m%d",):  # yt-dlp upload_date
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", value)
    if m:
        return "-".join(m.groups())
    m = re.search(r"/(20\d{2})/(\d{1,2})/(\d{1,2})(?=/)", value)  # /YYYY/MM/DD/ in URL path
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    return None


def clean_title(title: str, source: str) -> str:
    title = re.sub(r"\s+", " ", title).strip()
    # Strip " - Sitename" / " | Sitename" suffixes
    for sep in (" - ", " | ", " – ", " — "):
        if sep in title:
            head, tail = title.rsplit(sep, 1)
            if len(tail) <= 40 and (
                source.lower().replace(" ", "") in tail.lower().replace(" ", "")
                or len(tail.split()) <= 3
            ):
                title = head.strip()
    return title


# --------------------------------------------------------------------------- #
# Scrapers
# --------------------------------------------------------------------------- #
def scrape_video(url: str) -> News:
    import yt_dlp  # lazy: only needed for video links

    opts = {"quiet": True, "skip_download": True, "no_warnings": True,
            "logger": type("L", (), {"debug": lambda *a: None, "warning": lambda *a: None,
                                     "error": lambda *a: None})()}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    h = host_of(info.get("webpage_url") or url)
    source = SOURCE_NAMES.get(h, h)
    channel = info.get("channel") or info.get("uploader")
    if channel:
        source = f"{channel} ({source})" if source in ("YouTube", "TikTok") else source
    published = parse_date(info.get("upload_date")) or date.today().isoformat()
    desc = (info.get("description") or "").strip()
    title = (info.get("title") or "").strip() or desc.split("\n")[0][:150]
    return News(
        title=title,
        content=desc[:MAX_CONTENT_CHARS],
        link=info.get("webpage_url") or url,
        source=source,
        publishedOn=published,
        publishedOnBS=ad_to_bs(published),
        image_url=info.get("thumbnail"),
    )


def _meta(soup: BeautifulSoup, *keys: str) -> str | None:
    for k in keys:
        tag = soup.find("meta", attrs={"property": k}) or soup.find("meta", attrs={"name": k})
        if tag and tag.get("content"):
            return tag["content"].strip()
    return None


def _jsonld_date(soup: BeautifulSoup) -> str | None:
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(s.string or "")
        except (json.JSONDecodeError, TypeError):
            continue
        stack = data if isinstance(data, list) else [data]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                if node.get("datePublished"):
                    return node["datePublished"]
                stack.extend(node.get("@graph", []) if isinstance(node.get("@graph"), list) else [])
    return None


def _body_text(soup: BeautifulSoup) -> str:
    for bad in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
        bad.decompose()
    selectors = (".entry-content", ".post-content", ".news-content", ".single-content", ".news_p",
                 ".news-detail", ".detail-content", ".story-content", "article", ".content", "body")
    container = None
    for sel in selectors:  # first selector whose element actually holds article-length text
        el = soup.select_one(sel)
        if el and len(el.get_text(" ", strip=True)) > 200:
            container = el
            break
    if not container:
        return ""
    paras = [p.get_text(" ", strip=True) for p in container.find_all("p") if not p.find("p")]
    paras = [p for p in paras if len(p) > 60]
    if not paras:  # body text not wrapped in <p> (e.g. <br>-separated)
        paras = [t for t in container.get_text("\n", strip=True).split("\n") if len(t) > 60]
    text = ""
    for p in paras:
        if len(text) + len(p) > MAX_CONTENT_CHARS:
            if not text:
                text = p[:MAX_CONTENT_CHARS] + "…"
            break
        text += p + "\n\n"
    return text.strip()


def scrape_article(url: str) -> News:
    r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
    r.raise_for_status()
    r.encoding = r.apparent_encoding if not r.encoding or r.encoding.lower() == "iso-8859-1" else r.encoding
    soup = BeautifulSoup(r.text, "html.parser")

    og_url = _meta(soup, "og:url")
    final_url = urljoin(r.url, og_url) if og_url else r.url
    h = host_of(r.url)
    source = SOURCE_NAMES.get(h) or (_meta(soup, "og:site_name") or "").strip(" -|–—") or h

    raw_title = _meta(soup, "og:title", "twitter:title") or (soup.title.string if soup.title else "") or ""
    h1 = soup.find("h1")
    title = clean_title(raw_title, source) or (h1.get_text(strip=True) if h1 else "")

    published = (
        parse_date(_meta(soup, "article:published_time", "og:article:published_time",
                         "datePublished", "pubdate", "publish-date"))
        or parse_date(_jsonld_date(soup))
        or parse_date(url)
        or date.today().isoformat()
    )

    desc = _meta(soup, "og:description", "description") or ""
    desc = re.sub(r"\s*\[(&hellip;|…)\]\s*$", "…", desc)
    body = _body_text(soup)
    content = body if len(body) > len(desc) else desc

    return News(
        title=title,
        content=content,
        link=final_url,
        source=source,
        publishedOn=published,
        publishedOnBS=ad_to_bs(published),
        image_url=_meta(soup, "og:image", "twitter:image"),
    )


def scrape(url: str) -> News:
    if any(v in host_of(url) for v in VIDEO_HOSTS):
        return scrape_video(url)
    return scrape_article(url)


# --------------------------------------------------------------------------- #
# CMS client
# --------------------------------------------------------------------------- #
class CMS:
    def __init__(self, base: str = API_BASE):
        self.base = base.rstrip("/")
        self.s = requests.Session()
        self.s.headers.update({"Accept": "application/json", "User-Agent": UA})

    def _check(self, r: requests.Response) -> dict:
        try:
            body = r.json()
        except ValueError:
            body = {"message": r.text[:300]}
        if not r.ok or body.get("success") is False:
            errs = body.get("errors") or []
            msg = errs[0].get("message") if errs and isinstance(errs[0], dict) else body.get("message")
            raise RuntimeError(f"{r.request.method} {r.url} -> {r.status_code}: {msg}")
        return body

    def login(self, username: str, password: str) -> None:
        body = self._check(self.s.post(f"{self.base}/auth/login",
                                       json={"username": username, "password": password}, timeout=30))
        token = (body.get("data") or {}).get("token")
        if token:  # backend may use a cookie, a bearer token, or both
            self.s.headers["Authorization"] = f"Bearer {token}"

    def existing_links(self) -> set[str]:
        """All links already in the CMS. The API allows limit 1-100, so walk every page."""
        links: set[str] = set()
        page = 1
        while True:
            body = self._check(self.s.get(f"{self.base}/news",
                                          params={"page": page, "limit": 100}, timeout=30))
            links |= {norm(n["link"]) for n in body.get("data") or [] if n.get("link")}
            pg = body.get("pagination") or {}
            if not pg.get("hasNextPage") or page >= (pg.get("totalPages") or page):
                return links
            page += 1

    def create(self, news: News) -> int:
        body = self._check(self.s.post(f"{self.base}/news", json=news.payload(), timeout=30))
        news_id = (body.get("data") or {}).get("id")
        if not news_id:
            raise RuntimeError("News created but no id returned")
        return news_id

    def upload_image(self, news_id: int, image_url: str) -> None:
        img = requests.get(image_url, headers={"User-Agent": UA}, timeout=30)
        img.raise_for_status()
        # Sites often serve odd formats (.jfif, .webp) or wrong Content-Type headers,
        # so decode whatever we got and re-encode as a plain JPEG (max 1600px wide).
        import io
        from PIL import Image

        try:
            im = Image.open(io.BytesIO(img.content))
            im.load()
        except Exception as e:
            raise RuntimeError(f"not a usable image ({img.headers.get('Content-Type')}): {e}")
        im = im.convert("RGB")
        im.thumbnail((1600, 1600))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=85, optimize=True)
        files = {"image": (f"news-{news_id}.jpg", buf.getvalue(), "image/jpeg")}
        self._check(self.s.put(f"{self.base}/news/upload/{news_id}", files=files, timeout=60))


def norm(url: str) -> str:
    p = urlparse(url.strip())
    return (host_of(url) + p.path.rstrip("/") + ("?" + p.query if p.query else "")).lower()


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def show(n: News) -> None:
    print(f"  Title      : {n.title}")
    print(f"  Source     : {n.source}")
    print(f"  Published  : {n.publishedOn}  (BS: {n.publishedOnBS or '-'})")
    print(f"  Link       : {n.link}")
    print(f"  Image      : {n.image_url or '-'}")
    preview = n.content.replace("\n", " ")
    print(f"  Content    : {preview[:160]}{'…' if len(preview) > 160 else ''}")


def edit_interactively(n: News) -> News:
    for field in ("title", "source", "publishedOn"):
        new = input(f"    {field} [{getattr(n, field)}]: ").strip()
        if new:
            setattr(n, field, new)
    n.publishedOnBS = ad_to_bs(n.publishedOn)
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description="Post news links to the LBEF CMS.")
    ap.add_argument("urls", nargs="*", help="news URLs")
    ap.add_argument("-f", "--file", help="text file containing links (e.g. WhatsApp chat export)")
    ap.add_argument("--dry-run", action="store_true", help="scrape only, don't post")
    ap.add_argument("-y", "--yes", action="store_true", help="post without asking")
    args = ap.parse_args()

    text = " ".join(args.urls)
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text += "\n" + fh.read()
    if not text.strip() and not sys.stdin.isatty():
        text = sys.stdin.read()
    if not text.strip() and sys.stdin.isatty():
        print("Paste links / WhatsApp messages, then press Ctrl-D:")
        text = sys.stdin.read()
    urls = extract_urls(text)
    if not urls:
        print("No links found.")
        return 1

    cms = CMS()
    existing: set[str] = set()
    if not args.dry_run:
        user = os.environ.get("LBEF_USERNAME") or input("CMS username: ")
        pw = os.environ.get("LBEF_PASSWORD") or getpass.getpass("CMS password: ")
        cms.login(user, pw)
        print("✓ logged in")
    try:
        existing = cms.existing_links()
        print(f"✓ {len(existing)} links already in CMS (duplicate check)")
    except Exception as e:
        print(f"! could not fetch existing news for duplicate check: {e}")

    # Interactive prompts must read from the terminal even if links came via a pipe.
    if not args.yes and not args.dry_run and not sys.stdin.isatty():
        try:
            sys.stdin = open("/dev/tty")
        except OSError:
            pass

    ok, skipped, failed = 0, 0, 0
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] {url}")
        try:
            n = scrape(url)
        except Exception as e:
            print(f"  ✗ scrape failed: {str(e).splitlines()[0][:200]}")
            if args.yes or args.dry_run:
                failed += 1
                continue
            if input("  Enter details manually? [y/N] ").strip().lower() != "y":
                failed += 1
                continue
            today = date.today().isoformat()
            h = host_of(url)
            n = edit_interactively(News(title="", content="", link=url,
                                        source=SOURCE_NAMES.get(h, h), publishedOn=today))
            if not n.title:
                failed += 1
                continue
        show(n)

        if norm(n.link) in existing or norm(url) in existing:
            print("  ↷ already in CMS, skipping")
            skipped += 1
            continue
        if args.dry_run:
            continue
        if not args.yes:
            ans = input("  Post this? [Y/n/e(dit)] ").strip().lower()
            if ans == "e":
                n = edit_interactively(n)
            elif ans == "n":
                skipped += 1
                continue

        try:
            news_id = cms.create(n)
            print(f"  ✓ created news #{news_id}")
            existing.add(norm(n.link))
        except Exception as e:
            print(f"  ✗ create failed: {e}")
            failed += 1
            continue
        if n.image_url:
            try:
                cms.upload_image(news_id, n.image_url)
                print("  ✓ image uploaded")
            except Exception as e:
                print(f"  ! image upload failed (news still created): {e}")
        ok += 1

    print(f"\nDone: {ok} posted, {skipped} skipped, {failed} failed.")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
