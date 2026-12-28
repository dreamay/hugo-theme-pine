"""Build project card fixtures in three locales and with a prefixed base URL.
Requires Hugo and Python only; does not access the network.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from html.parser import HTMLParser
import argparse
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LOCALES = {"zh-cn": ("zh-CN", "项目简介"), "zh-tw": ("zh-TW", "專案簡介"), "en": ("en", "Project overview")}
PROJECT_URL = "https://github.com/example/project"
ITEMS = [
    ("internal", "/projects/my-project/?a=1#overview", "/projects/my-project/?a=1#overview"),
    ("relative", "projects/my-project/", "/projects/my-project/"),
    ("external", "https://example.org/project?q=1#x", "https://example.org/project?q=1#x"),
    ("http", "http://example.org/project", "http://example.org/project"),
    ("intro only", "/projects/my-project/", "/projects/my-project/"),
    ("absent", None, None), ("empty", "", None), ("whitespace", " ", None),
    ("js", "javascript:alert(1)", None), ("data", "data:text/html,hello", None),
    ("protocol relative", "//evil.example/", None), ("no host", "https://", None),
    ("hostless", "https:///oops", None), ("bad port", "https://example.org:abc/", None),
    ("invalid port", "https://example.org:99999/", None),
    ("bad percent", "https://example.org/%gg", None),
    ("credential", "https://a:b@example.org/", None),
    ("escape", "/../outside/", None), ("encoded escape", "/%2e%2e/outside/", None),
    ("backslash", r"/\evil.example", None), ("encoded protocol", "/%2fexample.org", None),
    ("encoded colon", "javascript%3aalert(1)", None), ("flag", True, None),
    ("query only", "?a=1", None), ("fragment only", "#a", None),
]


class Cards(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.cards = []
        self.card = None
        self.stack = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if "projects-grid" in classes:
            self.stack.append(tag)
        elif self.stack:
            assert not (tag == "a" and "a" in self.stack), "nested anchor"
            if "feature-card" in classes:
                self.card = {"tag": tag, "attrs": attrs, "links": [], "text": []}
                self.cards.append(self.card)
            if self.card is not None and tag == "a":
                self.card["links"].append(attrs)
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.stack:
            assert self.stack.pop() == tag, tag
            if len(self.stack) <= 1:
                self.card = None

    def handle_data(self, data):
        if self.card is not None:
            self.card["text"].append(data)


def check(source, prefix, label, out):
    cards = Cards((out / "projects/index.html").read_text()).cards
    assert len(cards) == len(ITEMS)
    for card, (name, raw, expected) in zip(cards, ITEMS):
        content = "".join(card["text"])
        assert name in content and "Test card" in content and "Hugo" in content and "Go" in content
        if expected:
            assert card["tag"] == "div" and label in content
            assert len(card["links"]) == (1 if name == "intro only" else 2)
            assert card["links"][0]["href"] == (prefix + expected if expected.startswith("/") else expected)
            assert "project-intro-link" in card["links"][0]["class"]
            if name != "intro only":
                assert card["links"][1]["href"] == PROJECT_URL
                assert "project-view-link" in card["links"][1]["class"]
        else:
            assert card["tag"] == "a" and label not in content
            assert len(card["links"]) == 1 and card["links"][0]["href"] == PROJECT_URL
    introduction = (out / "projects/my-project/index.html").read_text()
    assert "Unique introduction text." in introduction and "My Project Introduction" in introduction
    assert "Unique introduction text." not in (out / "pine-search.json").read_text()
    for page in ("blog/index.html", "archive/index.html", "index.html", "tags/index.html"):
        assert "My Project Introduction" not in (out / page).read_text()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hugo", default="hugo")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="pine-project-intro-") as tmp:
        folder = Path(tmp)
        for lang, (locale, label) in LOCALES.items():
            source = folder / lang / "source"
            shutil.copytree(ROOT / "exampleSite", source, ignore=shutil.ignore_patterns("public", "resources", ".hugo_build.lock"))
            config = source / "hugo.yaml"
            settings = config.read_text().replace("defaultContentLanguage: zh-cn", "defaultContentLanguage: " + lang).replace("locale: zh-CN", "locale: " + locale)
            a = settings.index("  projects:\n")
            b = settings.index("  friends:", a)
            items = []
            for name, value, _ in ITEMS:
                item = {"name": name, "description": "Test card", "tags": ["Hugo", "Go"]}
                if name != "intro only":
                    item["url"] = PROJECT_URL
                if value is not None:
                    item["intro_url"] = value
                items.append(item)
            settings = settings[:a] + "  projects: " + json.dumps(items, ensure_ascii=False) + "\n" + settings[b:]
            config.write_text(settings)
            (source / "content/project-my-project.md").write_text("---\ntitle: My Project Introduction\nurl: /projects/my-project/\n---\n\n# Overview\n\nUnique introduction text.\n")
            for prefix in ("", "/demo"):
                out = folder / lang / ("prefix" if prefix else "root")
                subprocess.run([args.hugo, "--source", str(source), "--themesDir", str(ROOT.parent), "--theme", ROOT.name,
                                "--baseURL", "https://example.org" + prefix + "/", "--minify", "--cleanDestinationDir",
                                "--noBuildLock", "--destination", str(out)], check=True, stdout=subprocess.DEVNULL)
                check(source, prefix, label, out)
                print(f"PASS {lang} {prefix or '/'}: {len(ITEMS)} cards and independent intro route")
    print("All project introduction fixtures passed.")


if __name__ == "__main__":
    main()
