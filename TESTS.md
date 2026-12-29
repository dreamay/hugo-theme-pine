# Pine Hugo 1.3.10 — Verification

Tested with the official **Hugo 0.173.1 Linux/amd64 standard edition**.

## Reproduce the default build

From a checkout named `hugo-theme-pine`:

```bash
cd exampleSite
hugo --themesDir ../.. --destination public
```

Expected: the original demo contains 3 posts, 2 categories, 5 tags; the public output at `public/` includes `index.html`, `blog/index.html`, three article pages, tags/categories, projects, links, archive, about, 404, `pine-search.json`, sitemap and robots.txt. No npm dependency required.

## Verified in development

- Clean Hugo build (32 pages/outputs, 5 static assets).
- Simplified Chinese, Traditional Chinese, English UI builds.
- Path-prefixed baseURL (e.g. https://example.org/demo/) preserves generated navigation, canonical, asset and search-index paths.
- Synthetic fixtures confirm draft/search:false text is excluded from full-text index, even when building drafts for local testing.
- Feature-disabled build removes the appearance switch, back-to-top button and full-text index.
- Optional integrations generate independent Giscus guestbook and per-post discussion keys, pageview markup and native MathML. Mermaid script is provided only on pages containing an enabled Mermaid code block.
- Actual Chromium browser at 1440px desktop and 375px / 320px phone widths: home hero and cards, category accordion, code and Chinese search results with highlighting, article navigation, TOC, copy-code click with a controlled test clipboard, appearance switching/persistence, back-to-top, mobile directory/search and escape close. No runtime errors or external network requests in the default demo.

Third-party comment sign-in/posting, live pageview counting and live CDN Mermaid rendering are not performed in the default demo. These require users' own valid integrations and network access; optional configuration and fallback markup were tested. The original Hexo theme and existing user blog are untouched.

## v1.3.6 optional site-wide pageview regression

The counters default to disabled. Test all four combinations of the two options
in Simplified Chinese, Traditional Chinese and English, including regular
pages, article pages, archives, category/tag pages, 404 and redirect aliases:

    python3 tests/verify-pageview.py

This development check requires Hugo and Python 3 only; the theme and Hugo
build itself add no dependency. It does not call the counter provider.
The 12 local fixture builds cover 264 rendered HTML files. All non-redirect pages retain the complete footer, including overview, tag/category lists and archive, even with the site counter disabled.

Additional development verification with Chromium at 1440, 1024, 768, 375
and 320px confirmed desktop copyright/site counter grouping and right theme
credits, mobile wrapping, footer boundaries, dark mode, and no horizontal
overflow. All counting responses were isolated test fixtures (no live provider
request): both counters share one POST; zero is a valid display value; a POST
failure or missing field may make one GET fallback; valid fields are not
overwritten by the fallback; invalid or unavailable results show the locale's
unavailable message. Disabled counters, 404 and redirect documents send no
counting request. The request key is the current origin plus path.


## v1.3.6 desktop directory visibility

The fixture test above also checks a single, localized, initially hidden desktop
control referencing the directory on every non-landing page (none on landing
pages or aliases). Browser development checks at 1440, 1280, 1151, 1024, 768
and 731 px exercise blog overview, article, archives, tags, categories and
ordinary pages; sidebar hides and releases grid space, existing right TOC and
content maximum widths are preserved, and Enter/Space work without overflow.
Tests at 730, 375 and 320 px exercise the existing mobile drawer, search and
Escape/focus behavior. The preference is independent of color mode and persists
across pages and open tabs, with focus returned to the desktop toggle before
a storage event hides the focused directory. Invalid or blocked localStorage
falls back to expanded, and without JavaScript the directory stays expanded
with no inactive button.


## v1.3.6 optional project introductions

Run `python3 tests/verify-project-intro.py` to verify 25 configurations in
three locales at root and path-prefixed base URLs (150 cards total). Safe internal
and HTTP(S) URLs generate two independent project action links; absent, empty or
invalid settings preserve the original linked card. The fixture also verifies
that a normal Markdown introduction at `/projects/my-project/` is rendered, but
not listed in the blog, archive, homepage article feeds or search index.
Chromium tests at 1440, 1024, 768, 375 and 320 px confirm action placement and
width, independent keyboard access, light/dark colors, no horizontal overflow,
and actual local navigation through the intro link under a prefixed base URL.

## v1.3.7 directory-heading control placement

The desktop toggle now appears beside the category expand/collapse button in
the sidebar heading, rather than the site header. On collapse, the same
accessible control moves into a 42px sticky restoration rail without covering
the document or TOC. Actual Chromium tests at 1440, 1280, 1151, 1024, 768
and 731px across blog, article, archive, tags and categories verify positioning,
keyboard focus, original category toggle state, and unchanged footer HTML.
Three languages and long directory headings fit without overlapping either
control. Mobile at 730, 375 and 320px retains its original drawer, search and
Escape behavior. Cross-page and cross-tab persistence, dark mode, blocked
storage and no-JavaScript fallbacks remain intact.

Run `python3 tests/verify-labels.py` for the three locale default homepage,
blog overview and tag index labels, explicit custom title preservation, and
deterministic count-descending / exact UTF-8 label-ascending tag ordering.

## v1.3.8 complete responsive list-page footer

Blog overview, tag and category lists and archive reuse the complete site footer whether counters are enabled or disabled. Development browser checks exercised desktop directory expanded, collapsed and restored layouts and mobile drawers across 320–1920px; the footer follows the available content width, wraps credits on narrow content columns, and exposes exactly one optional site counter.

## v1.3.9 navigation, search and reading refinements

Local builds and responsive Chromium checks (320, 390, 731, 1024, 1440 and 1920 px) exercised global search, asynchronous loading, mobile menu and independent article TOC with dismissal/focus, desktop directory collapse, dark TOC highlight, horizontal code scrolling and full footer RSS. Root RSS includes public blog posts only; optional counting remains truthful and no provider request is made in development tests. The reading estimate is derived from raw Markdown, and only explicit changed dates are shown. Category names follow locale order while article dates descend unless custom priorities are specified.

## v1.3.10 tag and footer refinements

Verify name-sorted tag counts and post tags, separated article metadata, responsive RSS footer placement and spacing, scoped metadata CSS, fresh stylesheet URL, and normal code highlighting on desktop and mobile in light/dark mode.
