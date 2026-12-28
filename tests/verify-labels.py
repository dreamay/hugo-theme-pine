"""Verify localized default index labels, custom titles, and deterministic tag ties."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import re
import html
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LOCALES = {
    "zh-cn": ("zh-CN", "主页", "博客", "博客概览", "标签", "文章标签"),
    "zh-tw": ("zh-TW", "首頁", "部落格", "部落格總覽", "標籤", "文章標籤"),
    "en": ("en", "Home", "Blog", "Blog overview", "Tags", "Article tags"),
}


def text(raw):
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).strip()


def check_file(output, path, title, crumb, heading=None):
    raw = (output / path).read_text()
    assert text(re.search(r"<title>(.*?)</title>", raw).group(1)).startswith(title), path
    assert text(re.search(r"<div class=crumb>(.*?)</div>", raw).group(1)).endswith(" / " + crumb), path
    if heading:
        assert text(re.search(r"<h1 class=title>(.*?)</h1>", raw).group(1)) == heading, path
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hugo", default="hugo")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="pine-labels-") as temp:
        work = Path(temp)
        for lang, (locale, home, blog, blog_overview, tags, article_tags) in LOCALES.items():
            src = work / lang / "source"
            out = work / lang / "public"
            shutil.copytree(ROOT / "exampleSite", src, ignore=shutil.ignore_patterns("public", "resources", ".hugo_build.lock"))
            config = src / "hugo.yaml"
            config.write_text(config.read_text().replace("defaultContentLanguage: zh-cn", "defaultContentLanguage: " + lang).replace("locale: zh-CN", "locale: " + locale))
            def build():
                subprocess.run([args.hugo, "--source", str(src), "--themesDir", str(ROOT.parent), "--theme", ROOT.name,
                                "--baseURL", "https://example.org/", "--minify", "--cleanDestinationDir", "--noBuildLock", "--destination", str(out)],
                               check=True, stdout=subprocess.DEVNULL)
            build()
            check_file(out, "index.html", "Pine", home)
            check_file(out, "blog/index.html", blog_overview, blog, blog_overview)
            raw = check_file(out, "tags/index.html", article_tags, tags, article_tags)
            rows = [(html.unescape(name), int(count)) for name, count in re.findall(r"<span># ([^<]+)</span><small>(\d+)</small>", raw)]
            assert len(rows) == 5 and rows == sorted(rows, key=lambda row: (-row[1], row[0].encode("utf-8"))), rows
            # A user's explicit non-default titles retain their native labels throughout.
            (src / "content/blog/_index.md").write_text("---\ntitle: Custom blog name\n---\n")
            (src / "content/tags").mkdir(exist_ok=True)
            (src / "content/tags/_index.md").write_text("---\ntitle: Custom tag name\n---\n")
            build()
            check_file(out, "blog/index.html", "Custom blog name", "Custom blog name", "Custom blog name")
            check_file(out, "tags/index.html", "Custom tag name", "Custom tag name", "Custom tag name")
            print(f"PASS {lang}: labels, custom title preservation, tag order")
    print("All localized index title and ordering tests passed.")


if __name__ == "__main__":
    main()
