# CBS 博客 / Insights 写作与发布说明

站点已经预留了持续更新文章的空间：`insights.html` 是自动生成的指南列表页，文章源文件放在 `blog/posts/`，每次运行一次脚本即可生成文章页面并更新列表、筛选按钮与结构化数据。

## 一、目录结构

```
blog/
├─ build_blog.py          生成脚本（Python 3，无需安装任何第三方库）
├─ template.html          文章页面模板（含导航、页脚、浮动客服、回到顶部，一般不用改）
├─ README.md              本说明
└─ posts/                 9 篇文章源文件 + 示例模板（下划线开头 = 不会被生成）
   ├─ _example-post.html  新文章示例模板，复制它来写新文章
   ├─ china-sourcing-agent-fees.html
   ├─ sourcing-agent-vs-trading-company.html
   ├─ oem-odm-sourcing-guide.html
   ├─ verify-chinese-supplier-before-you-pay.html
   ├─ how-to-import-from-china.html
   ├─ how-to-pay-chinese-suppliers-safely.html
   ├─ pre-shipment-inspection-checklist.html
   ├─ incoterms-explained-for-buyers.html
   └─ low-moq-sourcing-from-china.html
```

## 二、写一篇新文章（3 步）

1. 把 `blog/posts/_example-post.html` 复制为 `blog/posts/<slug>.html`（文件名用英文小写 + 连字符，例如 `how-to-choose-a-supplier.html`）。
2. 修改文件顶部的 front matter（两个 `---` 之间的字段）和正文 HTML。`slug` 字段决定最终网址：`<slug>.html`。
3. 在站点根目录运行：

   ```bash
   python blog/build_blog.py
   ```

   输出示例：

   ```
   built how-to-choose-a-supplier.html (2026-12-20, Suppliers)
   built china-sourcing-agent-fees.html (2026-12-19, Fees)
   updated insights.html with 4 guide(s)
   ```

脚本会自动完成：

- 在站点根目录生成 `<slug>.html`（套用模板，含完整导航、页脚、浮动客服、回到顶部）
- 自动写入 SEO / GEO 元数据：`title`、`description`、canonical、Open Graph、Twitter Card
- 自动生成 JSON-LD：`BlogPosting`、`BreadcrumbList`、`FAQPage`（填了 `faq` 时）、`ImageObject`（封面 + 正文里用到的图片）
- 重建 `insights.html` 的筛选按钮、文章卡片、`ItemList` 结构化数据与更新日期

## 三、Front matter 字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `title` | 是 | 文章大标题（H1）与卡片标题 |
| `slug` | 否 | 输出文件名（不含 `.html`）；不填则用源文件名 |
| `description` | 建议 | meta description，同时用于 JSON-LD |
| `seo_title` | 否 | `<title>` 文案；不填则用 `标题 \| China Bridge Sourcing` |
| `category` / `category_key` | 建议 | 卡片上的分类名 / 筛选按钮的英文键（如 `Fees` / `fees`）。出现新 `category_key` 会自动多一个筛选按钮 |
| `date` / `updated` | 建议 | 发布日期 / 更新日期，格式 `YYYY-MM-DD`，用于排序、页面显示和 JSON-LD |
| `order` | 否 | 同一天发布时的排序，数字越小越靠前 |
| `read_time` | 否 | 阅读分钟数，默认 5 |
| `lead` | 否 | 标题下方导语 |
| `breadcrumb` | 否 | 面包屑最后一级文字（默认用 `category`） |
| `image` | 是 | 封面图：`assets/img/` 下的文件名（不含 `.jpg`），例如 `process-factory`。没有的图要先把图片放进 `assets/img/` |
| `image_alt` / `image_chip` / `image_width` / `image_height` | 否 | 不填会从 `assets/img/images.json` 读取 alt 与尺寸 |
| `og_image` / `og_image_alt` | 否 | 社交分享图（`assets/img/` 下的 1200×630 图片），默认 `og-cover.jpg` |
| `excerpt` | 否 | Insights 列表卡片上的摘要，不填则用 `description` |
| `toc` | 否 | 目录列表，每项 `文字\|#锚点`。**不填会自动从正文的 `<h2 id="…">` 生成** |
| `toc_cta_url` / `toc_cta_text` | 否 | 目录下方的小链接，默认指向 `pricing.html` |
| `faq` | 否 | 每项 `问题\|答案`，用于生成 `FAQPage` 结构化数据。**请与正文里的 FAQ 小节保持一致** |
| `citation` | 否 | 引用来源 URL 列表，写入 `BlogPosting.citation` |
| `draft` | 否 | 写 `true` 时跳过这篇，不生成页面也不进列表 |

## 四、正文可以用的样式（直接复制现有文章里的写法）

- 摘要框：`<div class="answer-box" id="quick-answer"><span class="answer-box__label">Quick answer</span><p>…</p></div>`（对 GEO 很重要，放能直接回答问题的 2–3 句）
- 小节标题：`<h2 id="market">…</h2>`（`id` 用于目录锚点）
- 正文配图：`<figure class="article-figure">…</figure>`（写法见 `_example-post.html`）
- 表格：`<div class="table-wrap"><table class="data-table">…</table></div>`
- 来源列表：`<div class="sources"><h3>Sources</h3><ol>…</ol></div>`
- 作者说明：`<div class="author-box">…</div>`
- 文末 CTA：`<div class="article-cta">…</div>`
- 提示框：`<div class="notice">…</div>`、`<div class="callout callout--coral">…</div>`

## 五、配图与分享图

- 正文或封面使用的新图，请放进 `assets/img/`，并在 `assets/img/images.json` 里补一条记录（alt、caption、credit、license），这样结构化数据里的图片信息才完整。
- 新文章如果想有自己的社交分享图，做一张 1200×630 的 JPG 放进 `assets/img/`（例如 `og-supplier-guide.jpg`），在 front matter 写 `og_image: og-supplier-guide.jpg`。
- 图片替换规则不变：同名覆盖即可，详见 `assets/img/README.md`。

## 六、脚本不会自动做的事

- `llms.txt` 的 Pages 列表需要手动加一行新文章（可选，但推荐）
- `insights.html` 顶部大标题旁的 "Updated …" 小标签需要手动改日期
- 文章底部页脚里的 `Resources` 链接是固定的三篇，想换可在 `blog/template.html` 里改（一次改，全站文章生效）
- `sitemap.xml`：站点有正式域名后再生成
- 中文 / 其他语言版本：需要另建文章源文件

## 七、常见问题

- **构建报错 "hero image not found"**：`image:` 填的图片名在 `assets/img/` 里不存在，先放图或改正字段。
- **想先写草稿**：front matter 加 `draft: true`，确认后再删掉这行重新运行。
- **改已有文章**：直接改 `blog/posts/` 里对应文件再运行脚本；**不要直接改根目录生成的 `<slug>.html`**，因为下次构建会被覆盖。
- **改了模板想全部重新生成**：再运行一次 `python blog/build_blog.py` 即可。
