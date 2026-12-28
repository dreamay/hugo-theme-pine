"""Build local demo fixtures and verify Pine's opt-in view-counter markup.

Run from a checkout with Hugo 0.158+ installed:
    python3 tests/verify-pageview.py [--hugo /path/to/hugo]
No network, credentials or third-party packages required.
"""
from __future__ import annotations

import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
LABELS = {"zh-cn": "全站访问量", "zh-tw": "全站瀏覽量", "en": "Site views"}
DIRECTORY_LABELS = {"zh-cn": "收起目录", "zh-tw": "收起目錄", "en": "Collapse directory"}
LOCALES = {"zh-cn": "zh-CN", "zh-tw": "zh-TW", "en": "en"}


class Scan(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = Counter()
        self.classes = set()
        self.footers = 0
        self.text = []
        self.directory_controls = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids[attrs["id"]] += 1
        if tag == "button" and "pine-directory-toggle" in attrs.get("class", "").split():
            self.directory_controls.append(attrs)
        if tag == "footer":
            self.footers += 1
            self.classes.update(attrs.get("class", "").split())

    def handle_data(self, text):
        self.text.append(text)


def once(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)


def check_output(build, page_enabled, site_enabled, lang):
    pages = 0
    article_counters = site_counters = 0
    for file in sorted(build.rglob("*.html")):
        rel = file.relative_to(build).as_posix()
        html = file.read_text()
        scan = Scan(html)
        excluded = rel in {"404.html", "legacy-git/index.html", "old-help/index.html"}
        landing = rel in {"index.html", "projects/index.html", "links/index.html", "about/index.html"}
        alias = rel in {"legacy-git/index.html", "old-help/index.html"}
        assert len(scan.directory_controls) == int(not landing and not alias), rel
        if scan.directory_controls:
            control = scan.directory_controls[0]
            assert control["aria-controls"] == "pine-directory" and scan.ids["pine-directory"] == 1, rel
            assert control["aria-expanded"] == "true" and control["aria-label"] == DIRECTORY_LABELS[lang], rel
            assert control["title"] == control["aria-label"] and "hidden" in control, rel
        post = rel.startswith("blog/") and rel != "blog/index.html"
        expected_page = int(page_enabled and post)
        expected_site = int(site_enabled and not excluded)
        assert scan.ids["busuanzi_value_page_pv"] == expected_page, rel
        assert scan.ids["busuanzi_value_site_pv"] == expected_site, rel
        if expected_site:
            assert LABELS[lang] in "".join(scan.text), rel
            assert "pine-sitefooter-with-pv" in scan.classes, rel
            assert "pine-footer-copyright" in html and "pine-footer-credit" in html, rel
        else:
            assert LABELS[lang] not in "".join(scan.text), rel
        # Every rendered page has the full footer even when PV is disabled;
        # redirect aliases do not acquire a footer or count a visit.
        assert scan.footers == int(not alias), rel
        if not alias:
            assert "sitefooter" in scan.classes and "footer-mark" in html, rel
            assert "https://gohugo.io/" in html and "https://github.com/dreamay/hugo-theme-pine" in html, rel
            assert "pine-site-pv-only" not in scan.classes, rel
        pages += 1
        article_counters += expected_page
        site_counters += expected_site
    assert pages == 22
    assert article_counters == (3 if page_enabled else 0)
    assert site_counters == (19 if site_enabled else 0)
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hugo", default="hugo")
    args = parser.parse_args()
    checked = 0
    with TemporaryDirectory(prefix="pine-pv-test-") as tmp:
        stage = Path(tmp)
        for lang in LABELS:
            for page_enabled, site_enabled in [(False, False), (True, False), (False, True), (True, True)]:
                folder = stage / f"{lang}-{int(page_enabled)}-{int(site_enabled)}"
                source = folder / "source"
                shutil.copytree(ROOT / "exampleSite", source, ignore=shutil.ignore_patterns("public", "resources", ".hugo_build.lock"))
                p = source / "hugo.yaml"
                s = p.read_text()
                s = once(s, "defaultContentLanguage: zh-cn", "defaultContentLanguage: " + lang)
                s = once(s, "locale: zh-CN", "locale: " + LOCALES[lang])
                # The all-disabled test intentionally inherits the default theme
                # options, verifying that a new installation sends no requests.
                if page_enabled or site_enabled:
                    settings = (
                        'params:\n  pageview:\n'
                        f'    enable: {str(page_enabled).lower()}\n'
                        f'    site_enable: {str(site_enabled).lower()}\n'
                    )
                    s = once(s, "params:\n", settings)
                p.write_text(s)
                p = source / "content/blog/git-notes.md"
                p.write_text(once(p.read_text(), 'slug: "git-notes"', 'slug: "git-notes"\naliases: ["/legacy-git/"]'))
                (source / "content/help.md").write_text('---\ntitle: Help\naliases: ["/old-help/"]\n---\n\nOrdinary page.\n')
                out = folder / "public"
                subprocess.run([args.hugo, "--source", str(source), "--themesDir", str(ROOT.parent),
                                "--theme", ROOT.name, "--baseURL", "https://example.org/",
                                "--minify", "--cleanDestinationDir", "--noBuildLock", "--destination", str(out)],
                               check=True, stdout=subprocess.DEVNULL)
                pages = check_output(out, page_enabled, site_enabled, lang)
                checked += pages
                print(f"{lang}: page={page_enabled}, site={site_enabled}: {pages} HTML pages validated")
    print(f"Verified {checked} HTML pages across 12 isolated builds.")


if __name__ == "__main__":
    main()
