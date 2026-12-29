# Pine for Hugo 🌲

**Demos and documentation:** [Hugo demo](https://hugo.mxsong.com/) · [Hexo demo](https://hexo.mxsong.com/) · [Pine documentation (Hugo)](https://pine-docs.mxsong.com/en/hugo/)

<img src="https://raw.githubusercontent.com/dreamay/hugo-theme-pine/main/static/pine.svg" alt="Pine logo" width="72">

**Hugo-native theme · 1.3.10**

Pine for Hugo is a separate native Hugo edition of [Pine for Hexo](https://github.com/dreamay/hexo-theme-pine), developed by **MXSONG**. It preserves the original forest hero, compact personal home page, organized article directory and focused reading layout while rebuilding the generation layer with Hugo Go templates, Goldmark and Chroma. No Node.js, npm or backend service is needed to build or host the theme.

[简体中文说明](README.md) · [Theme repository](https://github.com/dreamay/hugo-theme-pine) · [Hugo](https://gohugo.io/)

![Pine for Hugo homepage](https://raw.githubusercontent.com/dreamay/hugo-theme-pine/main/images/screenshot.png)

### 1.3.10 layout fixes

Tags are sorted by name using the site locale. Article metadata and tags use separate rows, RSS sits next to the footer credits with clear spacing, metadata styles are scoped to avoid syntax highlighting collisions, and the stylesheet cache is refreshed. No additional dependencies.

### 1.3.9 reading and navigation refinements

Header search reuses the local index and distinguishes loading from empty results. Mobile navigation uses a dismissible drawer, with a separate article outline. Recent posts include newly pinned articles; cards prefer an explicit description. The footer links to the native blog-only summary RSS feed (Hugo respects the home RSS output configuration). Reading time is an estimate; an update date appears only if explicit updated or lastmod is later than publication.

## Features

Home profile, pinned and recent posts, topics, expandable category directory (desktop directory-heading toggle hides the whole sidebar and remembers the preference; mobile keeps its directory drawer), article TOC, tags, archives, client-side full-text search, light/dark appearance, responsive reading layout, back-to-top, code highlighting/copy, Projects, Links and About pages, optional Giscus comments/guestbook and third-party article and site-wide view counters, plus Simplified Chinese, Traditional Chinese and English interface catalogs. Native Hugo Markdown supports tables, task lists, footnotes, links and page bundles; optional native MathML and Mermaid are configurable.

## Preview the independent example site

Use Hugo **0.158.0+**. Tested with the official Hugo 0.173.1 standard Linux binary. See the [Hugo installation instructions](https://gohugo.io/installation/).

```bash
git clone https://github.com/dreamay/hugo-theme-pine.git
cd hugo-theme-pine/exampleSite
hugo server --themesDir ../..
```

The example includes only original sample posts and placeholder projects; no private posts or integration credentials.

## Install

```bash
hugo new site my-blog --format yaml
cd my-blog
git init
git submodule add https://github.com/dreamay/hugo-theme-pine.git themes/hugo-theme-pine
cp themes/hugo-theme-pine/exampleSite/hugo.yaml hugo.yaml
cp -R themes/hugo-theme-pine/exampleSite/content/. content/
```

Edit your own `hugo.yaml`:

```yaml
baseURL: https://your-domain.example/
title: My blog
theme: hugo-theme-pine
defaultContentLanguage: en
locale: en-US
enableRobotsTXT: true
taxonomies:
  category: categories
  tag: tags
```

For an existing site, merge the settings instead of replacing your content. Copy or create the page scaffolds in `exampleSite/content/`, preserving the layout fields for Projects, Links, Archive and About. The default article directories are `content/blog/` and `content/posts/`; set `params.blog_path: posts` to use the latter as the directory entry.

```bash
hugo server
hugo --minify
```

## Writing and configuration

```yaml
---
title: "A new note"
slug: "new-note"
date: 2025-01-15T09:00:00+08:00
categories: ["Development"]
tags: ["Hugo", "Markdown"]
pin: 10
draft: false
---
```

The first category is the Pine directory group. Tags cross category boundaries. Categories default to locale-aware name order (pinyin in Simplified Chinese, uncategorized last); posts within each category are newest first. Both `pin: true` and positive numeric priority are supported; ordered post and group preferences are available. Use stable slugs and Hugo aliases/permalinks for migrations.

All custom settings live in the site's `params:` map; see the theme's `hugo.yaml` for the complete default parameters.

```yaml
params:
  profile:
    enable: true
    name: Your Name
    bio: Notes on technology and life
    tagline: Technology and life
    hero_title: Write, organize and share.
    contacts:
      - name: GitHub
        url: https://github.com/yourname
  footer_brand: Your Name
  footer_copyright: ""
  footer_copyright_url: ""
  color_mode: true
  back_to_top: true
  search_full_text: true
  article_tags: true
  tag_nav: true
  tag_pages: true
  tag_exclude: []
  featured_categories: [Development]
  pinned_limit: 6
  recent_limit: 6
  projects:
    - name: My project
      description: An open-source project
      url: https://example.org/
      intro_url: /projects/my-project/  # Optional
      tags: [Hugo, Go]
  friends: []
  resources:
    - name: Hugo
      url: https://gohugo.io/
```

An optional project `intro_url` (site-relative path or absolute HTTP(S) URL) adds a separate “Project overview” link beside “View projects”; if omitted or invalid, the original card is unchanged. For a local Markdown introduction, create `content/project-my-project.md` with `title` and `url: /projects/my-project/` in front matter, leaving `layout: projects` unset. This ordinary page stays outside the default blog sections and their search index.

Select `defaultContentLanguage: zh-cn`, `zh-tw` or `en` (and matching locale). Interface strings are localized; article content and custom values remain as written. Light is the initial appearance, with local browser preference saved per origin. Set `color_mode: false` to force light and `back_to_top: false` to hide the back-to-top button.

The text search index is generated from rendered public posts and fetched only when searching. Queries run locally in the browser. `search_full_text: false` limits search to titles; `search: false`, `noindex: true`, `hidden: true` and drafts are excluded from full-text indexing. Directory titles of intentionally published posts may still be visible. Tag controls affect theme UI; Hugo taxonomies and sitemap settings remain native Hugo configuration.

### Math and diagrams

Enable Goldmark passthrough and `params.markdown.math: true` for the native Hugo MathML render hook; see the [Chinese README](README.md#5-可选数学公式与-mermaid) for exact YAML. Enable `params.markdown.mermaid: true` for optional pinned-version Mermaid ESM from jsDelivr; unavailable modules leave the code visible. No external diagram module is fetched by default.

### Optional integrations

```yaml
params:
  comments:
    enable: false
    repo: ""
    repo_id: ""
    category: Announcements
    category_id: ""
  guestbook:
    enable: false
  pageview:
    enable: false
    site_enable: false
```

Configure your own Giscus repository and IDs from [giscus.app](https://giscus.app/) to enable GitHub Discussion comments. The About guestbook uses the independent term `pine-guestbook:about`; article terms use `pine:` plus the Hugo content path. Never put GitHub secrets or passwords in configuration.

Both view counters are disabled by default and can be enabled independently. Set `pageview.enable: true` for article reads and `pageview.site_enable: true` for site-wide views beside the footer copyright. The third-party Busuanzi-compatible endpoint `https://bsz.iirose.cn/api` counts PV for the current origin and path, not unique visitors; different domains are not combined. With both options enabled, a single POST supplies both fields, with a GET fallback only when needed. Zero is shown as zero, and failed fields display “Unavailable”. When both options are off, no counting request is sent. The 404 and redirect alias pages do not count.

## Deploy

Run `hugo --minify` and publish only `public/` to GitHub Pages or your preferred static hosting provider. Configure your actual `baseURL`, including any path prefix and trailing slash. The Hugo project, Markdown source and credentials are not required in the published site.

This edition is aligned with Pine for Hexo 1.3.10. Releases are maintained independently. The Hexo theme and any existing Hexo sites remain independent.

MIT License · Copyright (c) 2026 [MXSONG](https://mxsong.com/). The original Pine design, SVGs, CSS and browser logic are reused under the MIT license and the Hugo generator is implemented independently. The author's blog content is not included.


**Optional footer copyright:** Set `params.footer_copyright` to your own text and optionally `params.footer_copyright_url` to an HTTP(S) link. Both default to empty; without a valid URL the copyright is plain text.
