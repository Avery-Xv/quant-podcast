# Signals and Threads Ep #6 — Clock Synchronization

> **状态**: ✅ 已完成 · 12,172 中文字 · 7 章 · translate 模式
>
> Jane Street infra Chris Perl 讲全网时钟同步到 100μs 以内：NTP 协议的四时间戳原理、为什么 MiFID II 100μs 监管要求逼出 PTP、为什么不要把交换机拉进同步链路（端到端原则）、混合架构（GPS→PTP→下游 NTP）的落地经验。

## 元数据

| | |
|---|---|
| 频道 | Signals and Threads（Jane Street） |
| Ep | #6 |
| 日期 | 2020-10-14 |
| 嘉宾 | **Chris Perl** — Jane Street infrastructure |
| 主持 | **Ron Minsky**（Jane Street CTO） |
| 时长 | 44:22 |
| 源 | https://signalsandthreads.com/clock-synchronization/ |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — 原英文 transcript（Jane Street 官方，103 turns）

## 核心论点

- **时钟基础**：计算机时钟靠晶振 + 中断累加，50-100 ppm 漂移意味着不同步就是无法对账
- **NTP 协议本质**：四时间戳推导往返延迟 → 假设对称 → 估算 offset。falseticker vs truechimer 算法剔除异常时钟源
- **MiFID II 监管**：欧盟 2018 起要求交易时间戳精度 100μs 以内 — 这是 NTP 做不到、必须上 PTP 的强制信号
- **PTP 精度三要素**：(1) 硬件时间戳（NIC 上盖戳）；(2) 1Hz 同步频率；(3) 交换机参与（boundary clock / transparent clock）
- **端到端原则**：交换机参与 PTP 同步会引入复杂故障模式（grandmaster 关机能让全网发疯），Jane Street 选择 PTP 到主机 + chrony 下游分发的混合架构
- **下一个数量级**：White Rabbit（synchronous Ethernet + syntonization）能到亚纳秒，CERN 用它同步加速器
