# 人类咖啡学家手记

[在线阅读](https://sud0x67.github.io/human-coffee-scholar/) · [下载 A5 版 PDF](https://sud0x67.github.io/human-coffee-scholar/book.pdf)

从咖啡的历史与文化，读到咖啡树、加工、烘焙、冲煮与品鉴。当前审阅稿收录三部十四章、四份附录。插图为 AI 辅助绘制的示意图。

## 全书结构

- 第一部分　咖啡与人类（第 1–3 章）
- 第二部分　从咖啡树到咖啡豆（第 4–7 章）
- 第三部分　冲煮与品鉴（已收录第 8–14 章）
- 附录 A 咖啡术语中英对照 · B 咖啡参考书目 · C 咖啡配比速查图 · D 主题索引

全书十四章已收录。第十四章《咖啡因与人体》含半衰期示例、网页版咖啡因剩余量计算器和七日饮用记录。

## 文件导航

| 用途 | 位置 |
| --- | --- |
| 阅读与发布 | [网页版](docs/index.html)、[A5 版 PDF](docs/book.pdf)；`docs/` 还含样式、交互脚本和发布用图片 |
| 修改书稿 | [章节与附录](manuscript/)、[封面与序](layout.html)、[附录 C](ratios.py) |
| 写作与审稿 | [编辑约定](AGENTS.md)、[提示词与样本](editorial/README.md) |
| 绘图 | [原始插画](images/原始插画/)、[图表入口](plates.py)、同级绘图模块和 JSON 数据 |
| 历史资料 | [旧版单页、早期策划与品牌案例](archive/)，不参与构建 |
| 本地校样 | `.review/`，含未入库的审阅记录、校样及工具，不随书发布 |

## 编辑

- 分章稿位于 `manuscript/`。附录 C 的配比图及文字由 `ratios.py` 生成，其他插图与曲线见 `docs/` 和 `plates.py`。
- 修改后运行 `python3 build.py` 生成网页。用浏览器打开 `docs/index.html` 可离线阅读。外部参考文献需要联网。
- 先生成网页，再运行 `node print.cjs` 导出 A5 版 `docs/book.pdf`。需要 Chrome、Node.js 的 Playwright 和 Python 3 的 pypdf。脚本按 PDF 内部链接自动回填目录和末页索引页码，完成后检查分页。
- GitHub Pages 从 `master` 分支的 `docs/` 目录发布。
