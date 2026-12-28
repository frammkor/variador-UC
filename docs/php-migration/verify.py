"""Compare public HTML from a build directory or a PHP origin with the frozen reference."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import build_opener, HTTPRedirectHandler, Request
import argparse
import hashlib
import json
import sys

REF = Path(__file__).resolve().parent / "reference"
ORIGIN = "https://dandydancers.com"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Page(HTMLParser):
    def __init__(self, route):
        super().__init__()
        self.route = route
        self.tags = {"lang": "", "title": "", "h1": [], "meta": {}, "canonical": [],
                     "alternates": {}, "jsonld": [], "links": {}, "anchors": []}
        self.capture = None
        self.buffer = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.tags["lang"] = a.get("lang")
        if tag in ("title", "h1") or (tag == "script" and a.get("type") == "application/ld+json"):
            self.capture = tag
            self.buffer = []
        if tag == "br":
            self.buffer.append(" ")
        if tag == "meta":
            key = a.get("property") or a.get("name") or a.get("http-equiv", "").lower()
            if key in ("description", "robots", "googlebot", "refresh", "viewport") or key.startswith(("og:", "twitter:")):
                self.tags["meta"][key] = a.get("content")
        if tag == "link" and a.get("rel") == "canonical":
            self.tags["canonical"].append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and "hreflang" in a:
            self.tags["alternates"][a["hreflang"]] = a.get("href")
        if tag == "a" and "href" in a:
            href = urljoin(ORIGIN + self.route, a["href"])
            links = self.tags["links"]
            links[href] = links.get(href, 0) + 1
        if a.get("id") in ("why", "dancers", "testimonials", "about", "faq"):
            self.tags["anchors"].append(a["id"])

    def handle_data(self, data):
        if self.capture:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag != self.capture:
            return
        raw = "".join(self.buffer)
        if tag == "script":
            self.tags["jsonld"].append(json.loads(raw))
        elif tag == "title":
            self.tags["title"] = " ".join(raw.split())
        else:
            self.tags["h1"].append(" ".join(raw.split()))
        self.capture = None


def inspect(route, html):
    page = Page(route)
    page.feed(html.decode("utf-8"))
    page.close()
    return page.tags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="build directory or site origin, without a language path")
    parser.add_argument("--permanent-root", action="store_true",
                        help="expect an HTTP 301 or 308 from / to /en/ instead of the legacy HTML root")
    parser.add_argument("--assets", action="store_true", help="also compare every static file byte-for-byte")
    args = parser.parse_args()
    base = args.target.rstrip("/")
    web = base.startswith(("http://", "https://"))
    if args.permanent_root and not web:
        parser.error("--permanent-root needs an HTTP origin")
    opener = build_opener(NoRedirect)
    errors = []

    def read(path):
        if not web:
            return (Path(base) / path.lstrip("/") / "index.html" if path.endswith("/") else
                    Path(base) / path.lstrip("/")).read_bytes()
        # No cookie jar, auth headers, form submissions or external link following.
        with opener.open(Request(base + path), timeout=15) as response:
            if response.status != 200:
                raise ValueError(f"unexpected status {response.status}")
            if "noindex" in response.headers.get("X-Robots-Tag", "").lower() and path in ("/es/", "/en/"):
                raise ValueError("indexable route has a noindex response header")
            return response.read()

    routes = json.loads((REF / "routes.json").read_text(encoding="utf-8"))
    for route, expected in routes.items():
        try:
            if route == "/" and args.permanent_root:
                from urllib.error import HTTPError
                try:
                    read("/")
                except HTTPError as exc:
                    if exc.code in (301, 308) and urljoin(base + "/", exc.headers.get("Location", "")) == base + "/en/":
                        continue
                    raise
                raise ValueError("expected permanent redirect to /en/")
            actual = inspect(route, read(route))
            for key, value in expected.items():
                if actual[key] != value:
                    errors.append(f"{route} {key} differs from reference/routes.json")
        except Exception as exc:
            errors.append(f"{route} {exc}")

    assets = json.loads((REF / "assets.json").read_text(encoding="utf-8"))
    checked = 0
    for path, info in assets.items():
        if not args.assets and path not in ("/robots.txt", "/sitemap.xml", "/llms.txt", "/llms-full.txt"):
            continue
        checked += 1
        try:
            if hashlib.sha256(read(path)).hexdigest() != info["sha256"]:
                errors.append(f"{path} differs from baseline")
        except Exception as exc:
            errors.append(f"{path} {exc}")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Checked {len(routes)} guest routes and {checked} static files. Differences: {len(errors)}")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
