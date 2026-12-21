# Signals and Threads Ep #23 — Building Tools for Traders

> **状态**: ✅ 已完成 · 18,584 中文字 · 7 章 · translate 模式
>
> Jane Street options desk 工具栈负责人 Ian Henry：交易员工具的工程哲学（OCaml 全栈、自有协议、不跟 npm 跑）、Bonsai vs React 的 UI 框架权衡、面向专家用户的可配置旋钮设计、个人项目 Bauble/Janet/SDF。

## 元数据

| | |
|---|---|
| 频道 | Signals and Threads（Jane Street） |
| Ep | #23 |
| 日期 | 2025-05-28 |
| 嘉宾 | **Ian Henry** — Jane Street options desk tooling |
| 主持 | **Ron Minsky**（Jane Street CTO） |
| 时长 | 1:19:03 |
| 源 | https://signalsandthreads.com/building-tools-for-traders/ |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — 原英文 transcript（Jane Street 官方，181 turns）

## 核心论点

- **内部软件 ≠ 外部产品**：Jane Street 工具是给专家用的，没有 onboarding 焦虑，可以暴露最大配置自由度
- **OCaml 全栈**：前后端都用 OCaml，自定义网络协议，不跟 npm/React 生态跑 — 类型安全和长期可维护性优先
- **Bonsai vs React**：Bonsai（Jane Street 自研 OCaml UI 框架）用 sum type 显式建模 UI 状态机；React 隐式状态（hooks/effects）在专家场景反而是缺陷
- **学交易**：工具开发者必须自己学懂期权交易，否则做不出有用的可配置旋钮
- **告警调优**：交易员被告警淹没等于没告警 — 工具的"安静度"和"准确度"同等重要
- **个人项目**：Bauble（在线 SDF 编辑器）、Janet（脚本语言）、ray marching、image-based programming
- **Expect tests**：从工作借回个人项目的 testing 范式 — 不写 assertion，写"期望输出"，diff 工具驱动迭代

## Flag

- 章节 6-7（个人项目 / SDF / Janet）翻译密度 1.07，略低于其他章节。所有 181 turn 全覆盖、内容无丢失，但技术细节段落更紧凑。如发现读起来偏紧可标记后单独扩译。
