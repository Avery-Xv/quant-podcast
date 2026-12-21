# 播客库维护约定

用户要求统一管理新旧节目，日常只使用三个入口：candidates/README.md、inbox/README.md、library/README.md。

## 单一资料目录

- 所有已收录节目只存放在 library/<节目目录>/，不重新创建 PodcastKit/library、PodcastLibrary/archive 或 quant-podcasts。
- 原 83 期保留原目录名；新增节目采用 yt-<YouTube ID>。目录名不表示新旧、阅读状态或完成度。
- library/registry.json 是收录及阅读状态登记表。新收录使用 reading_status=unread；旧记录 unknown 不得推断为已读。
- materials=full-transcript 仅用于真实存在完整讲稿的节目；summary-and-research 不能标为完整翻译。现有人工稿不得覆盖。

## 候选与去重

- 候选数据写入 candidates/candidates.json，扫描原始记录保存在 candidates/history 或带日期的扫描文档。
- 搜索前按 registry.json 中所有 ID 去重，包括仅有摘要的节目；同嘉宾不同 ID 可作为独立节目。
- 使用技能扫描时把输出根目录设为 candidates/history/<日期>，--library 指向 library。仍需与 registry.json 做全量去重。
- 用户只要求候选清单时，不下载节目。

## 收录与目录刷新

- 获取节目时，技能 fetch 的 ROOT 使用本项目 library；目录已有内容时先核对并恢复，禁止重复下载或覆盖。
- 完成收录后在 registry.json 添加 ID、相对 path、published、title、reading_status、materials。新条目 path 必须位于 library/。
- 每次收录、完成度调整或候选变化后运行 `python3 scripts/catalog.py`，刷新首页、统一库、候选区、待读区和研究笔记入口。
- 技能 finish/index 可能生成只含完整视频归档的 library/CATALOG.md；那不是本项目总目录。以 registry.json 和 library/README.md 为准，不能丢弃历史纯文本条目。
- 只改阅读状态：`python3 scripts/catalog.py --mark-read <ID或目录名>`；重新加入队列用 --mark-unread。
- 研究笔记的校验与资料哈希仍需核对；目录迁移后只更新必要的相对链接和清单哈希，不修改原文。

## 保存与同步

- 视频和模型使用 Git LFS，禁止提交虚拟环境、缓存、账号凭据。
- docs/history 保存历史快照，不作为日常入口；其中旧路径和旧状态仅反映当时情况。
- 当前 Git 仓库是项目的唯一日常维护位置。仓库外的原始解压包保留作本地来源备份，不作为第二个活跃播客库。
