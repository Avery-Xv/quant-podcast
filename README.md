# 量化播客库

## 从这里开始

|入口|用途|
|---|---|
|[候选区](candidates/README.md)|18 期推荐候选，决定下一批收录什么|
|[新增待读](inbox/README.md)|4 期已收录、待阅读的节目|
|[全部播客](library/README.md)|87 期统一存放，不再区分新库和旧库|
|[研究笔记](RESEARCH-CATALOG.md)|7 份现有研究笔记|

候选 → 收录到统一库 → 加入待读 → 标为已读。每期只有一份资料，阅读状态和译稿完成度分别记录。

新增三期目前是“中文摘要＋研究笔记”；补充的 Ori Ben-Akiva 一期已有中文讲稿。旧库 83 期阅读状态未记录，不默认已读。

## 安装与维护

- [独立技能与安装说明](quant-podcast/INSTALL.md)：不依赖 AE，不调用第三方翻译 API。
- 视频和模型由 Git LFS 管理，克隆前安装 Git LFS，克隆后执行 `git lfs pull`。
- [项目维护约定](AGENTS.md)：新增节目、候选更新和阅读状态维护。
- tools/legacy 保留原项目工具；docs/history 与 docs/verification 保存历史目录和验收记录。

节目及字幕权利归原权利人；收录不为第三方内容额外授予开源许可。
