# 人类咖啡学家手记

[在线阅读](https://sud0x67.github.io/human-coffee-scholar/) · [下载 A5 版 PDF](https://sud0x67.github.io/human-coffee-scholar/book.pdf)

沿着一杯咖啡，读种植、加工、冲煮、品牌与人的故事。2026 年电子版含五部十八章、八页生椰拿铁专题和六份附录。插图为 AI 辅助创作的示意图，产品与门店以文中注明的市场、时点和来源为准。

## 编辑

- 分章稿位于 `manuscript/`，专题见 `coconut.html`。附录 E 的配比图及文字由 `ratios.py` 生成，其他插图与曲线见 `docs/` 和 `plates.py`。
- 修改后运行 `python3 build.py` 生成网页。用浏览器打开 `docs/index.html` 可离线阅读。外部参考文献需要联网。
- 先生成网页，再运行 `node print.cjs` 导出 A5 版 `docs/book.pdf`。需要 Chrome、Node.js 的 Playwright 和 Python 3 的 pypdf。脚本按 PDF 内部链接自动回填目录和末页索引页码，完成后检查分页。
- 根目录的 `index.html` 是旧稿。审阅新版请打开 `docs/index.html` 或 `docs/book.pdf`。
- GitHub Pages 从 `master` 分支的 `docs/` 目录发布。
