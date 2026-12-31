# assets/files — 可下载文件目录（PDF 目录、规格书、公司简介等）

- 把要公开下载的 PDF / 图片 / 表格放在这个目录，页面里用相对链接引用，例如：
  `<a href="assets/files/cbs-company-profile.pdf" target="_blank" rel="noopener">Company profile (PDF)</a>`
- 文件名用英文小写 + 连字符（如 `cbs-sourcing-checklist.pdf`），不要用中文或空格。
- 单个文件不超过 25 MB（Cloudflare Pages 免费版单文件上限）；更大的文件放到 Cloudflare R2 或外部网盘。
- 不要放含客户隐私、供应商报价、合同原件的文件；这个目录上线后是公开可访问的。
- 本说明文件本身不会被页面引用，可保留。
