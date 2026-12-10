#!/usr/bin/env python3
"""Verify every href/src across the built MkDocs static HTML site under its configured site_url path."""

from html.parser import HTMLParser
import pathlib
import sys
import urllib.parse
import yaml


class LinkExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag in ("a", "link") and attr_map.get("href"):
            self.refs.append((tag, "href", attr_map["href"] or ""))
        elif tag in ("img", "script") and attr_map.get("src"):
            self.refs.append((tag, "src", attr_map["src"] or ""))


def main() -> int:
    repo = pathlib.Path(__file__).resolve().parents[1]
    site = repo / "site"
    cfg = yaml.safe_load((repo / "mkdocs.yml").read_text(encoding="utf-8").replace("!!python/name:", "tag:"))
    site_url = cfg.get("site_url") or ""
    base_path = urllib.parse.urlsplit(site_url).path if site_url else "/"
    if not base_path.endswith("/"):
        base_path += "/"

    def check_url(html_file: pathlib.Path, raw_url: str) -> str | None:
        if not raw_url or raw_url.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
            return None
        path = urllib.parse.unquote(urllib.parse.urlsplit(raw_url).path)
        if not path:
            return None
        if path.startswith("/"):
            if not path.startswith(base_path):
                return f"root-absolute URL escapes {base_path}: {raw_url}"
            candidate = site / path[len(base_path):]
        else:
            candidate = (html_file.parent / path).resolve()
            try:
                candidate.relative_to(site.resolve())
            except ValueError:
                return f"relative URL escapes site/: {raw_url}"
        if candidate.is_file() or (candidate.is_dir() and (candidate / "index.html").is_file()):
            return None
        return f"target missing: {raw_url}"

    html_files = sorted(site.rglob("*.html"))
    broken: list[str] = []
    total_refs = 0
    for html_file in html_files:
        if html_file.name == "preview.html":
            continue
        parser = LinkExtractor()
        parser.feed(html_file.read_text(encoding="utf-8"))
        for tag, attr, url in parser.refs:
            total_refs += 1
            err = check_url(html_file, url)
            if err:
                broken.append(f"{html_file.relative_to(site)} <{tag} {attr}>: {err}")

    # Explicitly assert both root language switchers resolve under base_path
    for page, expected_links in [
        (site / "index.html", [base_path, f"{base_path}zh/"]),
        (site / "zh/index.html", [base_path, f"{base_path}zh/"]),
    ]:
        p = LinkExtractor()
        p.feed(page.read_text(encoding="utf-8"))
        hrefs = {url for tag, attr, url in p.refs if tag == "a" and attr == "href"}
        for exp in expected_links:
            if exp not in hrefs:
                broken.append(f"{page.relative_to(site)}: missing expected language switcher href '{exp}'")

    print(f"Verified {len(html_files)} HTML pages and {total_refs} href/src references under base '{base_path}': {len(broken)} broken.")
    for item in broken[:30]:
        print("  BROKEN:", item)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
