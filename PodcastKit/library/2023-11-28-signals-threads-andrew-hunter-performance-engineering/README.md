# Signals and Threads Ep #18 — Performance Engineering on Hard Mode

> **状态**: ✅ 已完成 · 15,594 中文字 · 7 章 · translate 模式
>
> ex-Google performance engineer Andrew Hunter 对比 hyperscale vs 交易系统的 bursty 低延迟负载：Easy Mode（throughput / mean latency）vs Hard Mode（tail latency / 单事件追溯）。介绍 Jane Street 自研 profiling 工具 Magic Trace（基于 Intel Processor Trace 的回溯式追踪）。

## 元数据

| | |
|---|---|
| 频道 | Signals and Threads（Jane Street） |
| Ep | #18 |
| 日期 | 2023-11-28 |
| 嘉宾 | **Andrew Hunter** — ex-Google performance engineer |
| 主持 | **Ron Minsky**（Jane Street CTO） |
| 时长 | 55:16 |
| 源 | https://signalsandthreads.com/performance-engineering-on-hard-mode/ |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — 原英文 transcript（Jane Street 官方，158 turns）

## 核心论点

- **Easy Mode vs Hard Mode**：Google 优化的是平均吞吐和 mean latency（统计意义上的"够快"），交易系统优化的是单事件 tail latency（每一次都不能慢）
- **测量难题**：tail latency 不能靠采样推断 — 99.99% 分位的事件本身就是异常值；需要"全量追踪"
- **Magic Trace**：Jane Street 自研工具，基于 Intel Processor Trace（PT）硬件功能 — 持续记录所有 branch 信息到环形缓冲区，触发事件时回溯出之前几毫秒的完整指令路径
- **可视化盲点**：flame graph 隐藏 DAG 结构（A 调 B 又调 A 看不出来），pprof 的 DAG 视图更适合 trading hot path 分析
- **OCaml 性能工程**：GC 在 trading 是双刃剑 — 简化内存管理但引入暂停；Jane Street 选择主动设计 allocation pattern 避免触发 GC
- **OODA loop**：性能工程的本质是迭代认知循环 — Observe → Orient → Decide → Act；mechanical sympathy 训练就是缩短这个循环
