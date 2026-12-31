# 图片替换说明（assets/img）

本站所有配图都是普通 `<img>` 标签，直接指向本目录下的固定文件名。**后期换图只需要用同名文件覆盖即可**，不用改 HTML / CSS。LOGO 是 `logo-mark.svg`，同样覆盖即可。

## 一、最快换图方式（同名覆盖）

1. 准备新图，按下方「建议尺寸」裁剪成相同宽高比。
2. 用新图覆盖 `assets/img/` 里对应的 `.jpg` 文件（保持文件名不变）。
3. 浏览器强制刷新（Ctrl+F5）即可看到新图。若部署了 CDN，记得刷新缓存。
4. 同步修改 `images.json` 里的说明文字（可选，但有利于维护），并记得把 HTML 中该图的 `alt` 改成与新图内容一致——这对 SEO / GEO 很重要。

> 建议格式：JPG，sRGB，质量 78–82，单张控制在 350 KB 以内；宽度不要小于表中建议尺寸，否则会被放大发虚。

## 二、图片清单

| 文件名 | 建议尺寸(px) | 出现位置 | 当前 alt 文本（换图后请同步改写） |
|---|---|---|---|
| `hero-port-cranes.jpg` | 1600×900 | 首页 Hero 拼图主图 | Container ship and yellow gantry cranes at a busy export port in China |
| `about-port.jpg` | 1200×800 | About 页故事区底部、Incoterms 文章封面 | Aerial view of a container terminal with rows of colourful export containers |
| `cat-electronics.jpg` | 1200×900 | Products 页滚动图带、产品切换器、Products 品类卡 01 | Black wireless earbuds in an open charging case on a white background |
| `cat-home.jpg` | 1200×900 | Products 页滚动图带、产品切换器、Products 品类卡 02 | Wooden kitchen utensils and spoons arranged on a natural wooden table |
| `cat-apparel.jpg` | 1200×900 | Products 页滚动图带、产品切换器、Products 品类卡 03 | Neatly folded stacks of colourful T-shirts and polo shirts on a shelf |
| `cat-beauty.jpg` | 1200×900 | Products 页滚动图带、产品切换器、Products 品类卡 04 | Unlabelled white and black serum bottles arranged on dark fabric |
| `cat-lifestyle.jpg` | 1200×900 | Products 页滚动图带、产品切换器、Products 品类卡 05 | A baby’s hands playing with colourful wooden blocks on a cream rug |
| `cat-hardware.jpg` | 1200×900 | Products 页滚动图带、产品切换器、Products 品类卡 06 | Hand tools including a hammer, wrenches and a saw laid out on a wooden workbench |
| `cat-custom.jpg` | 1200×900 | 首页产品切换器（Custom 面板）+ Products OEM 区 + OEM 文章 | Designer holding a tablet showing a 3D model beside a 3D printer in a prototyping studio |
| `cat-furniture.jpg` | 1200×900 | Products 页滚动图带、Products 品类卡 07 | Bright modern living room with a large sectional sofa and warm lighting |
| `cat-auto.jpg` | 1200×900 | Products 页滚动图带、Products 品类卡 08 | View from inside a car looking down an open road on a road trip |
| `process-brief.jpg` | 900×675 | Process 第 1 步、付款文章封面 | Minimal desk with an open laptop, notebook and stationery used for a sourcing brief |
| `process-factory.jpg` | 900×675 | 首页 Hero 拼图小图、Process 第 3 步、供应商验证与交易公司文章 | Production floor of a textile factory with rows of looms and workers |
| `process-qc.jpg` | 900×675 | 首页 Hero 拼图小图、Services 采购区、Process 第 5 步、质检文章封面 | Two warehouse staff reviewing a checklist on a clipboard during a quality inspection |
| `process-shipping.jpg` | 900×675 | 首页服务卡（进出口）、Services 进出口咨询区、Process 第 6 步、进口文章封面 | Long warehouse aisle with pallet racking and a forklift moving goods |
| `case-drinkware.jpg` | 900×675 | 首页 Client feedback 评价配图、Services Project scenarios 案例 01 | Plain white stainless-steel insulated bottle standing on a textured surface |
| `case-bags.jpg` | 900×675 | 首页 Client feedback 评价配图、Services Project scenarios 案例 02、低 MOQ 文章封面 | A hand holding a natural canvas tote bag with blue handles against a white wall |
| `case-packaging.jpg` | 900×675 | 首页 Client feedback 评价配图、Services Project scenarios 案例 03、费用文章封面 | Unbranded white cosmetic pump bottles and jars on pedestals against a pastel background |
| `client-1.jpg` | 480×480 | 首页 Client feedback 评价 1 头像（示例） | Portrait of Hannah M., founder of an outdoor drinkware brand |
| `client-2.jpg` | 480×480 | 首页 Client feedback 评价 2 头像（示例） | Portrait of Daniel K., a buyer at an independent retail group |
| `client-3.jpg` | 480×480 | 首页 Client feedback 评价 3 头像（示例） | Portrait of Sofia R., founder of a skincare brand |
| `process-search.jpg` | 900×675 | 首页服务卡（采购）、Process 第 2 步、供应商验证文章封面 | Fanned-out colour swatch fan beside fabric samples used to compare product materials |
| `process-sample.jpg` | 900×675 | Process 第 4 步 + OEM/ODM 文章内图 | Two colleagues reviewing a prototype at a workbench with tools on a pegboard behind them |
| `consulting.jpg` | 900×675 | 首页咨询卡、Consulting 页、Pricing 咨询区、Process 第 3 步、交易公司文章内图 | Team reviewing documents and a laptop around a meeting table in a bright office |
| `about-team.jpg` | 1200×800 | About 页零回扣承诺区 | Factory workers in hairnets sorting folded garments on a production line |
| `about-bridge.jpg` | 1200×800 | About 页故事区顶部 | Cable-stayed bridge over a river at golden hour with a city skyline behind |
| `pricing-desk.jpg` | 1200×800 | Pricing 页横幅 + 费用文章内图 | Calculator resting on printed spreadsheets and financial charts |
| `contact-desk.jpg` | 1200×800 | Contact 页横幅 | Open laptop on a wooden desk surrounded by plants and sticky notes |

## 三、社交分享图（1200×630）

以下图片只用于 `og:image` / `twitter:image`，同名覆盖即可：

- `og-cover.jpg` — Home — China Bridge Sourcing, zero rebate sourcing agent
- `og-services.jpg` — Sourcing services — China sourcing and procurement
- `og-consulting.jpg` — Consulting services — sourcing, import & export process and shipping & transport
- `og-products.jpg` — Products and OEM/ODM — what CBS sources and customizes
- `og-process.jpg` — How it works — six transparent sourcing stages
- `og-pricing.jpg` — Pricing — open-book fees from 5%
- `og-about.jpg` — About CBS — an independent buying office in China
- `og-contact.jpg` — Contact — talk to the CBS sourcing desk at China Bridge Sourcing
- `og-insights.jpg` — Insights — plain guides for buying from China
- `og-fees.jpg` — Guide — what a China sourcing agent really costs
- `og-trading.jpg` — Guide — sourcing agent vs trading company
- `og-oem.jpg` — Guide — OEM vs ODM in China

## 四、LOGO 与站点图标

| 文件 | 用途 |
|---|---|
| `logo-mark.svg` | 导航栏、页脚、移动端菜单中的品牌图形标（玉绿色底 `#1C6B5B` + 米白桥形 + 珊瑚橙圆点） |
| `favicon.svg` | 浏览器标签页图标（位于站点根目录，同款玉绿底） |
| `favicon-32.png` / `favicon-180.png` / `favicon-192.png` / `favicon-512.png` | 浏览器、苹果设备、PWA 图标，覆盖同名文件即可 |

换 LOGO 后建议同时替换上述 favicon 文件，保持品牌一致。

## 五、图片来源与授权

当前配图来自 Pexels（Pexels License：可免费商用、无需署名）。每张图的来源页、摄影师与授权信息记录在 `images.json` 的 `slots` 字段中。若后期换成自有实拍图或客户授权图，直接把对应条目的 `credit` / `source` / `license` 改为实际信息，并同步更新页面 JSON-LD 中的 `creditText` 与 `license`。

## 六、改文件名 / 换格式

如果不想用同名覆盖，而是新增文件（例如 `hero-port-cranes-v2.jpg`）：

1. 在对应 HTML 中搜索旧文件名并替换为新文件名（同时更新 `width`、`height`、`alt`）。
2. 更新 `images.json` 里对应条目。
3. 更新页面 `<head>` 里的 `og:image`（如该页使用它）以及 JSON-LD 中的 `contentUrl`。

## 七、主题色（改色参考）

全站颜色集中在 `assets/css/styles.css` 顶部的 `:root` 变量里：

- 深色主背景 `--ink: #0b2f28`，次级 `--ink-2: #113c33`、`--ink-3: #16493d`、`--ink-4: #1e5c4c`
- 品牌玉绿 `--jade: #1c6b5b`（$129 咨询卡与零回扣承诺区使用的绿色）
- 强调珊瑚橙 `--coral: #f15a3a`，辅助 `--butter: #f2c56b`
- 暖米纸底色 `--paper: #f4efe5`

改主色时，同时替换 `favicon.svg`、`logo-mark.svg`、`site.webmanifest` 的 `theme_color`、各页 `<meta name="theme-color">`，以及 `og-*.jpg` 分享图。

## 八、给 AI 搜索（GEO）的提醒

- `alt` 要描述画面里真实存在的内容（主体 + 场景 + 用途），不要堆关键词。
- 每张图都保留了 `width` / `height`（防布局抖动）、`loading="lazy"`（首屏大图除外）和 `decoding="async"`。
- 页面 `<figure>` + `<figcaption>` 的文字与 `images.json` 的 `caption` 对应，改图后请一并更新。

## 九、客户评价（Testimonials）怎么换成真实内容

首页的 `Client feedback` 板块是 **示例版**：三张头像（`client-1/2/3.jpg`）和 `case-drinkware / case-bags / case-packaging` 三张项目小图、文案都是示意，页面底部有一行小字注明 "sample content"。

换成真实评价时，在 `index.html` 里搜索 `SAMPLE TESTIMONIALS`（就在该板块上方），替换以下内容，然后删掉底部那行 `About these testimonials.` 的 `.notice` 提示：

| 要替换的内容 | 位置 / 文件名 |
|---|---|
| 头像 | 覆盖 `assets/img/client-1.jpg` ~ `client-3.jpg`（建议 480×480 正方形，已裁成圆形显示），并改写 `alt` |
| 姓名 / 身份 / 国家 | 每张卡片的 `.testi-card__who` |
| 评价原文 | `.testi-card__quote` |
| 项目介绍（品类、数量、服务内容） | `.testi-card__project p` |
| 项目小图 | `.testi-card__thumb img`，可复用现有案例图或换成客户授权的实拍图 |
| 新增第 4 条评价 | 复制一个 `<article class="testi-card">…</article>`，超过 3 条时把 `.testi-grid` 改成两行（CSS 在 `assets/css/widgets.css`） |

拿到真实评价（最好有书面授权）后，还可以在 `index.html` 的 JSON-LD 里补充 `Review` 结构化数据（本版本没有放，避免示例文案被搜索引擎当成真实评价）。

## 十、浮动客服组件与回到顶部

- 结构在每个页面底部：`<!-- Floating chat widget -->`（`aside.chat-widget`）与 `<!-- Back to top -->`（`button.to-top`），样式在 `assets/css/widgets.css`，交互在 `assets/js/widgets.js`。
- 改问候语 / 快捷问题：搜索 `chat-widget__msg` 与 `chat-widget__quick`；三个快捷按钮的 WhatsApp 预填文字在 `href` 的 `text=` 参数里（URL 编码）。
- 改响应速度文案：搜索 `Usually replies in a few hours`（14 个页面各一处）。
- 页脚最底部的 `Back to top` 按钮：搜索 `footer-totop`，链接指向 `#top`（`<body id="top">`）。
