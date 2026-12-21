# 量化播客研究目录 · 2026-12-21

已完成六份原创研究笔记及验收。新三期已下载并以 research-archive.json 单独归档，提供中文摘要，未制作全文译稿，未标记标准 finish 完成。历史三期只补笔记，未重下载、重译或修改原稿。

搜索窗口：2026-10-23 至 2026-12-21；四个订阅频道及关键词搜索，共75条扫描记录。本次筛选是可见候选中的研究优先级，不代表穷尽全网。数据位于其他服务器，不要求本机提供。

## 六份研究笔记

- [Simranjeet Singh：订单流推动的价格变化何时延续，何时反转？](quant-podcasts/yt-0tkTutfc_gQ/RESEARCH.md)
- [Michael Watson：更好的点时上下文能否提升研究质量和预测增量？](quant-podcasts/yt-ebYPcpQfxmU/RESEARCH.md)
- [Richard Falk-Wallace：仓位判断是否比简单等权更有价值？](quant-podcasts/yt-mfut6-Ak_o4/RESEARCH.md)
- [Chris Carrano：稀疏因子选择能否改善组合风险预测？](PodcastKit/library/2025-09-02-fwm-chris-carrano-practical-factor-models/RESEARCH.md)
- [Omer Cedar：极端一致预期继续强化时，是否出现反转？](PodcastKit/library/2026-07-02-ooo-omer-cedar-signal-aggregation/RESEARCH.md)
- [Ben Wellington：新文本信号究竟带来增量信息，还是重述盈利意外？](PodcastKit/library/2026-07-06-fwm-ben-wellington-feature-engineering/RESEARCH.md)

## 下一步实证顺序

1. 仓位反事实：固定选股，比较实际、等权及风险匹配权重，先检验净效用与成本。
2. 新闻增量信息：控制盈利意外后检验残差文本信号，优先采用冻结模型后的前瞻记录。
3. LV2 状态交互：检验订单流延续与反转，远端数据可用即可启动；预测能力与库存约束下可交易性分开验收。
4. 稀疏风险模型作为配套基础实验，比较岭回归与选因子后 OLS 的风险校准。
5. 极端观点强化与 AI 上下文组织继续作为代理数据、流程质量研究；不能预设能转化为超额收益。

全部未回测。每份笔记包含原文时间锚点、自主设计的公式、可用时点、对照与否决条件。自动检查通过不等于观点正确或收益可实现。

## 安装与保存

新技能路径：`/Users/friday/.codex/skills/quant-podcast`。已使用 `install_codex.py --upgrade`；此前只有旧名称 podcast-to-zh，因此新名称首次安装，旧技能已完整备份，随后按用户要求从本机安装目录删除。
旧技能备份：`/Users/friday/.codex/skill-backups/podcast-to-zh-20261221-105638`。
原始包内 468 个文件 SHA256 核对均未变化。上传包中相同的 83 期已核对合并；额外一期保存在 PodcastLibrary/archive，原始本地资料未覆盖。
依赖检查及三集实际下载通过；六份 research-check 通过；错误时间链接负向测试按预期失败。
本机适配：Node/FFmpeg 路径与缓存目录、FFmpeg JPEG 像素格式；研究入口允许明确命名的 SUMMARY.zh.md，不放宽全文翻译归档要求。npm 证书失败后使用已有相同锁文件依赖缓存离线安装，未关闭证书校验。
未安装或依赖 AE，未调用第三方翻译 API。

[详细验收记录](verification/verification.json)
[筛选依据](verification/SELECTION.md)
