# Pine for Hugo 🌲

**演示与文档：** [Hugo 官方演示](https://hugo.mxsong.com/) · [Hexo 官方演示](https://hexo.mxsong.com/) · [Pine 官方文档（Hugo）](https://pine-docs.mxsong.com/hugo/)

<img src="https://raw.githubusercontent.com/dreamay/hugo-theme-pine/main/static/pine.svg" alt="Pine logo" width="72">

**Hugo 原生主题 · 1.3.10**

Pine 的 Hugo 版本由 **MXSONG** 开发。它延续 [Hexo 版 Pine](https://github.com/dreamay/hexo-theme-pine) 的松林主视觉、清晰的博客目录及专注文档阅读布局，使用 Hugo 原生 Go 模板、Goldmark、Chroma 和静态资源重新实现生成层。不是 Hexo 主题的兼容插件，也不需要 Node.js、npm 或后端服务来构建与托管博客。

[English README](README.en.md) · [主题源码](https://github.com/dreamay/hugo-theme-pine) · [Hugo 官网](https://gohugo.io/)

> 这是与 Hexo Pine 1.3.10 对齐的独立 Hugo 版本。示例站点为原创演示内容，不包含作者原有博客文章、真实评论配置或凭据。

![Pine for Hugo homepage](https://raw.githubusercontent.com/dreamay/hugo-theme-pine/main/images/screenshot.png)

### 1.3.10 细节修复

分类与标签按名称排序（中文按站点语言排序）；文章元信息与标签分行，RSS 链接在页脚技术信息旁独立留出间距；限定元信息样式作用范围，修复代码语法高亮冲突，并刷新样式缓存。无新增依赖。

### 1.3.9 阅读与导航体验

顶栏提供全局搜索入口，复用已有全文索引；加载中不误报空结果。手机端主导航进入带关闭按钮和遮罩的抽屉，文章页可打开独立本文目录。最近更新包含最新置顶文章；卡片优先使用 description，无则自动截取。页脚 RSS 链接指向站点的原生文章摘要订阅（Hugo 首页 RSS 可按站点输出配置关闭）。阅读时长为估算；更新时间仅在明确的 updated 或 lastmod 晚于发布日期时显示。

## 功能

- 松林主视觉、个人简介、置顶文章、技术专题、最近更新。
- 博客概览、可展开/折叠的分类目录（桌面目录标题旁按钮可整栏收起、记住偏好，移动端保持目录抽屉）、文章章节目录、标签汇总与详情、归档。
- 本地全文搜索（标题、正文、代码；中英文、多关键词、摘要高亮）；索引加载失败回退标题搜索。搜索数据来自公开渲染文本。
- 浅色 / 深色模式（首次访问默认浅色、记住选择）；顶栏最右端独立切换，移动端目录，回到顶部。
- Hugo Markdown、表格、任务列表、脚注、Chroma 代码高亮、代码复制；可选原生 MathML 公式和 Mermaid 图表。
- 项目、友链、关于；可选 Giscus 文章评论与独立留言板、第三方文章阅读量与全站访问量。
- 简体中文、繁體中文、English 界面；内容按原文呈现。
- 原生 Hugo 的 HTML、RSS、Sitemap、robots.txt 与文章 slug；canonical、描述和 favicon。
- 静态资源独立；不带任何真实账户、个人文章或私有配置。

## 1. 先运行示例站

建议 Hugo **0.158.0 或更高**；本主题使用官方 Hugo 0.173.1 标准版在 Linux 验证。安装 Hugo 请参考 [官方安装说明](https://gohugo.io/installation/)。

```bash
git clone https://github.com/dreamay/hugo-theme-pine.git
cd hugo-theme-pine/exampleSite
hugo server --themesDir ../..
```

打开终端提示的地址（通常为 http://localhost:1313/）。示例中包含三篇原创 Markdown 文章、项目和友链。

## 2. 安装到自己的 Hugo 网站

```bash
hugo new site my-blog --format yaml
cd my-blog
git init
git submodule add https://github.com/dreamay/hugo-theme-pine.git themes/hugo-theme-pine
```

把示例站文件复制到新站点（新站点中没有旧文章时）：

```bash
cp themes/hugo-theme-pine/exampleSite/hugo.yaml hugo.yaml
cp -R themes/hugo-theme-pine/exampleSite/content/. content/
```

在站点根目录的 `hugo.yaml` 修改：

```yaml
baseURL: https://your-domain.example/
title: 我的博客
theme: hugo-theme-pine
defaultContentLanguage: zh-cn
locale: zh-CN
enableRobotsTXT: true

taxonomies:
  category: categories
  tag: tags
```

`defaultContentLanguage` 用 `zh-cn`（简体）、`zh-tw`（繁体）或 `en`（英文）；`locale` 相应为 `zh-CN`、`zh-TW` 或 `en-US`。主题 UI 文案位于 `i18n/`；文章标题、正文、分类、项目和个人信息不自动翻译。

如果已有 Hugo 网站，请在自己的配置中合并上面的主题配置，勿覆盖已有内容。主题默认将 `content/blog/`、`content/posts/` 下的普通页面视为文章；建议统一使用 `content/blog/`。复制或创建示例中的 `content/blog/_index.md`、`archive.md`、`projects.md`、`links.md`、`about.md`，保留它们的 layout 字段，以便导航对应页面实际存在。若使用 `posts/` 作为博客入口，将 `params.blog_path` 改为 `posts`。

```bash
hugo server
hugo --minify
```

## 3. 写文章

文章放在 `content/blog/`，使用 Hugo 的 Markdown Front matter。例如：

```yaml
---
title: "第一篇笔记"
slug: "first-note"
date: 2025-01-15T09:00:00+08:00
categories: ["开发笔记"]
tags: ["Hugo", "Markdown"]
pin: 100
draft: false
---
```

分类用于左侧目录，第一项作为 Pine 的目录分组；Hugo 自身仍支持多个分类。标签可以跨分类。推荐使用稳定的 slug，发布后不要随意修改路径。默认分类按站点语言的名称顺序排列（简体中文按拼音，未分类置后），分类内文章按发布时间倒序，并支持主题参数 `group_order`、`article_order`、`pinned_articles`、`pinned_limit` 和 `recent_limit`。置顶既可用 `pin: true`，也可用正整数（优先级高者在前）。

Markdown 由 Hugo Goldmark 原生渲染，支持标准 Markdown、代码块、表格、任务列表、图片、链接、脚注。图片可放在 `static/images/` 或 Hugo Page Bundle 中。Hugo 的原生链接、bundle、aliases 和 permalinks 规则可独立配置；不自动迁移旧 Hexo 路由或评论历史。原始 Markdown 不需要部署。

## 4. 主题参数

在站点根目录的 `hugo.yaml` 下维护 `params`；完整默认值见主题根目录 `hugo.yaml`。

```yaml
params:
  profile:
    enable: true
    name: Your Name
    bio: 技术笔记与生活记录
    tagline: 技术与生活
    logo: ""
    avatar: /pine.svg
    hero_image: ""
    hero_title: "记录技术，也记录生活。"
    contacts:
      - name: GitHub
        url: https://github.com/yourname
  footer_brand: "Your Name · 我的博客"
  footer_copyright: ""
  footer_copyright_url: ""
  main_sections: [blog, posts]
  blog_path: blog
  group_order: [Hugo, 开发笔记]
  article_order: [first-note]
  featured_categories: [Hugo]
  pinned_articles: [first-note]
  pinned_limit: 6
  recent_limit: 6
  color_mode: true
  back_to_top: true
  search_full_text: true
  article_tags: true
  tag_nav: true
  tag_pages: true
  tag_exclude: []
  projects_title: 项目
  projects_intro: 开源作品与项目
  projects:
    - name: 示例项目
      description: 一个开源项目
      url: https://example.org/
      intro_url: /projects/my-project/  # 可选
      tags: [Hugo, Go]
  friends:
    - name: 朋友的博客
      description: 技术与生活
      url: https://example.org/
      icon: ""
  resources:
    - name: Hugo
      url: https://gohugo.io/
```

`profile.logo`、`favicon`、`avatar`、`hero_image` 可指向本地静态资源或 HTTPS 图片；默认使用 Pine 自带 SVG。项目和友链内容由站点自行配置，不包含主题作者的个人项目。顶部 Pine 与底部 Theme Pine 链接到 Hugo 主题仓库，Powered by Hugo 链接到官网。

项目卡片可选 `intro_url`（站内路径或完整 HTTP(S) URL）：填写后会显示独立的「项目简介」链接，与「查看项目」并列；未填或无效则保留原卡片。站内介绍页可创建 `content/project-my-project.md`，在 front matter 中填写 `title`、`url: /projects/my-project/`；正文使用 Markdown，不设置 `layout: projects`。该普通页面不属于默认博客文章目录，也不会进入博客搜索索引。

`color_mode: false` 固定浅色；`back_to_top: false` 关闭回到顶部；`search_full_text: false` 仅搜索标题，不生成全文索引。全文索引按需加载、同源访问且仅包含公开文章的标题、分类、链接与渲染文本；`search: false`、`noindex: true`、`hidden: true` 的文章及草稿不进入全文索引（文章目录标题在实际公开页面仍可能显示）。不要把隐藏 HTML 当作私密内容。

`tag_nav: false` 隐藏顶部标签菜单，`tag_pages: false` 关闭主题标签浏览入口，`article_tags: false` 隐藏文章标签。Hugo 自身的 taxonomy 路由需要通过 Hugo taxonomies/disableKinds 配置控制；`tag_exclude` 仅影响主题显示，不更改文章 metadata。Sitemap 由 Hugo 生成；不希望某页进入 sitemap 时使用 Hugo front matter `sitemap: {disable: true}`，同时可设 `noindex: true`。

## 5. 可选数学公式与 Mermaid

Hugo 的数学渲染使用内置 KaTeX 转换函数构建 MathML，无需浏览器 CDN。启用以下内容，使用 `\(…\)`、`\[…\]` 或 `$$…$$`：

```yaml
markup:
  goldmark:
    extensions:
      passthrough:
        enable: true
        delimiters:
          block: [['\[', '\]'], ['$$', '$$']]
          inline: [['\(', '\)']]
params:
  markdown:
    math: true
    mermaid: false
```

Mermaid ：`params.markdown.mermaid: true` 时，文章的 Mermaid 代码块在浏览器按需使用固定版本的 Mermaid ESM（jsDelivr CDN）渲染；资源加载失败仍保留图表源码。默认关闭外部图表模块。MathML 的最终显示取决于浏览器支持。Hugo 默认不渲染原始 HTML，只有信任内容且明确需要时才开启 `markup.goldmark.renderer.unsafe`。

## 6. 评论、留言板与阅读量

默认关闭第三方服务。要使用 Giscus，请自行创建公开评论仓库、启用 Discussions，按 [Giscus 官方配置](https://giscus.app/) 获取对应 ID：

```yaml
params:
  comments:
    enable: true
    repo: yourname/blog-comments
    repo_id: YOUR_REPOSITORY_ID
    category: Announcements
    category_id: YOUR_CATEGORY_ID
  guestbook:
    enable: true
  pageview:
    enable: false
    site_enable: false
```

留言板与文章评论使用不同讨论标识：关于页为固定 `pine-guestbook:about`，文章为 `pine:` 加 Hugo 内容路径。修改内容路径时应考虑讨论迁移。评论者需要 GitHub 登录，评论内容在自己的 Discussions 仓库中。不要把 GitHub Token 或密码写到站点配置。

阅读量与全站访问量均默认关闭，可独立配置。`pageview.enable: true` 在文章底部显示文章阅读量，`pageview.site_enable: true` 在页脚版权信息旁显示全站访问量（没有原页脚的概览、归档、分类或标签页会显示简洁的统计底行）。使用兼容不蒜子的第三方接口 `https://bsz.iirose.cn/api`，按当前访问域名和页面路径统计 PV，并非独立读者数；不同域名之间不合并。两项同时开启时只报告一次 POST 并分别显示返回值，必要时用 GET 查询缺失数据；0 正常显示为 0，服务失败显示暂不可用。两项关闭不发起统计请求，404 和跳转别名页不计入访问量。

## 7. 部署和维护

```bash
hugo --minify
```

只将生成后的 `public/` 部署到 GitHub Pages、Vercel、Netlify 或其他静态托管；不要公开配置密钥、原始文章（如果希望保持源码私有）或生成缓存。Hugo 可直接运行于 CI，不需要 npm。自定义域名和部署依赖各托管平台设置。设置正确的 `baseURL`（含子目录和尾部斜杠），避免链接及 canonical 错误。

更新主题时先阅读发布说明，在站点中升级主题子模块或 Git checkout 到目标版本；本地预览验证后再部署。Hugo 版独立维护版本；不改变 Hexo 版 Pine 和任何已经使用 Hexo 的博客。

## 开源

MIT License，Copyright (c) 2026 [MXSONG](https://mxsong.com/)。继承 Pine 原主题的 MIT 设计、SVG、CSS 和浏览器交互代码，以 Hugo Go 模板重新实现生成层。作者原博客内容不属于主题许可证授权范围。


**可选页脚版权：** 在站点配置 `params.footer_copyright` 填写自己的版权文本，可选 `params.footer_copyright_url`（HTTP(S) 链接）。两者默认关闭；链接为空或无效时仅显示文本。
