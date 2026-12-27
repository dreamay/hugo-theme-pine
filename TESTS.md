# Pine Hugo 1.3.4 — Verification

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

## Hexo 1.3.4 parity checks

- Archive pinned entry and year anchors; tag totals and active category navigation; previous/next across post sections; friend and contact icons; H1–H6 TOC.
- Rechecked all three locales and Chromium at 1440px, 375px and 320px.
