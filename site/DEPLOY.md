# 部署记录 — aisec.viviai.com

站点是 `checklists/core-100.md` 的投影。清单是真源，站点是产物：改内容改清单，不要手改 `dist/`。

## 构成

| 项 | 值 |
|---|---|
| 生成器 | `site/build.py`（Python 标准库，无第三方依赖） |
| 产物 | `site/dist/`（不进制，`.gitignore` 已排除） |
| 托管 | Cloudflare Pages 项目 `viviai-aisec`（production branch = `main`） |
| 自定义域 | `aisec.viviai.com` → CNAME `viviai-aisec.pages.dev`，proxied |
| zone | `viviai.com` = `3d025594953f96bc2de518bc699e3175` |
| 凭据 | Pages 用 `~/.config/cloudflare-pafq/credentials.env`；**DNS 用 `~/.doubao/agent_mode/workspace/secrets/cloudflare_learn_viviai.env`**（前者的 token 无 DNS 权限） |

## 发布

```bash
cd site
python3 build.py                     # 解析不到 100 项 / 9 域会直接非零退出
set -a; . ~/.config/cloudflare-pafq/credentials.env; set +a
export CLOUDFLARE_API_TOKEN CLOUDFLARE_ACCOUNT_ID
wrangler pages deploy dist --project-name=viviai-aisec --branch=main --commit-dirty=true
```

`--branch=main` 是必须的：不带它 wrangler 会发 preview deployment，自定义域仍指向旧版。

## 门禁（发布前必跑）

1. **构建自检** — `build.py` 内建断言：100 项、9 域，否则退出码非零。
2. **对比度** — 明暗双主题各 15 组前景/背景，全部 ≥4.5:1。当前最低 5.13:1（light `--muted` on `--paper`）。
3. **零内联样式** — CSP 是 `style-src 'self'`，任何 `style="..."` 都会被浏览器拦掉。`grep -c 'style="' dist/*.html dist/*/*.html` 必须为 0。`gate.js` 只用 CSSOM（`el.style.width`），那是允许的。
4. **实站冒烟** — Playwright 逐页打开，控制台 0 错误，再验一次移动端 390px + `prefers-color-scheme: dark` 下点几项看判定与进度条。

## SEO 部件

- `sitemap.xml`（5 条 `<loc>`，`lastmod` 跟随 `build.py` 里的 `TODAY`）
- `robots.txt` — Allow all + Sitemap 指向
- `llms.txt` — 给 AI 检索器的结构化摘要
- JSON-LD — 首页 `WebSite`、`/gate/` `SoftwareApplication`、`/checklist/` 与 `/method/` 文章类
- canonical + OG 全套；`/checklist/` 每行编号锚到 `/gate/#c-x-y`（内链锚点）

## 已踩的坑

- **Pages 项目必须先建**：`wrangler pages deploy` 不会自动建项目，报 `The Pages project "x" does not exist`，先 `wrangler pages project create <name> --production-branch=main`。
- **自定义域要双向**：只加 DNS 记录不够，还要 `POST /accounts/<id>/pages/projects/viviai-aisec/domains {"name":"aisec.viviai.com"}`；状态 `initializing → active` 约 1 分钟，期间本地解析可能 NXDOMAIN 并进负缓存。
- **`/404.html` 会被 Pages 308 到 `/`**：这是正常的，Pages 用 `404.html` 作为 not-found 文档而不是可访问路径。
- **`file://` 预览会丢样式**：页面用绝对路径 `/static/style.css`，本地预览必须起个 http server，否则看到的是裸 HTML（会误判成样式没写对）。