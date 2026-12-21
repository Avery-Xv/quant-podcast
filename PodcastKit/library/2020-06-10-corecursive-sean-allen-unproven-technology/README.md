# CoRecursive #055 — Unproven Technology Case Study

> **状态**: ✅ 已完成 · 9,009 中文字 · 9 章 · translate 模式
>
> Wallaroo Labs 前 VP of Engineering Sean Allen 讲怎么选了 Pony 这门"未经验证"的语言做分布式流处理框架：首个落地场景是 Wall Street 风控系统，含 Knight Capital $440M 部署事故剖析。HFT 工程师视角的语言选型 + 工程经济学叙事。

## 元数据

| | |
|---|---|
| 频道 | CoRecursive |
| Ep | #055 |
| 日期 | 2020-06-10 |
| 嘉宾 | **Sean Allen** — ex-VP of Engineering, Wallaroo Labs |
| 主持 | **Adam Gordon Bell** |
| 时长 | ~60min |
| 源 | https://corecursive.com/055-unproven-with-sean-allen/ |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — 原英文 transcript（CoRecursive 官方，91 segments）

## 核心论点

- **45 分钟破产**：Knight Capital 2012-08-01 部署 bug，45 分钟亏 $440M — Wall Street 风控系统不能容忍 GC 暂停或部署事故
- **毫秒值百万**：Wallaroo Labs 的核心约束是 sub-millisecond tail latency at 300 万 events/sec、80 万次计算/sec
- **为什么 JVM 跟你作对**：GC 暂停在 tail latency 场景是致命的；JIT 启动慢；调优需要专家
- **为什么 Rust 也不行**：当时 Rust 没有 actor 运行时 + 异步还不成熟；Sean 团队没时间从零造
- **为什么选 Pony**：reference capabilities 在编译期消除 data race；actor model 内建；无 STW GC（per-actor GC）
- **优雅 ≠ 奢侈**：选 Pony 是工程决策不是品味决策 — 把"语言层面的难题"挪到编译期解决，比"用主流语言但每天 debug 并发 bug"便宜
- **一年零事故**：押注未经验证的 Pony 后，生产环境一年零 data race / 零 GC pause incident

## 与其他 HFT/订单簿研究的关联

- Knight Capital 案例反复在 Signals and Threads 系列被引用为"为什么部署流程要严谨"的标杆
- Pony 的 per-actor GC 思路与 Signals and Threads Ep #3（Brian Nigito）讲的 single-threaded matching engine 哲学一脉相承
- 反例：传统金融用 Java/C++ 还是主流，Pony 路线没大规模采纳 — 但工程逻辑可借鉴
