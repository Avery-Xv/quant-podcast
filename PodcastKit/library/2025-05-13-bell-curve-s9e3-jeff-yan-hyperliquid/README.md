# Bell Curve S9E3 — Jeff Yan: Hyperliquid's Bold Vision for DeFi

> **状态**: ✅ 已完成 · 22,001 中文字 · 8 章 · translate 模式
>
> Bell Curve 双主持（Mike Ippolito + Myles O'Neil）邀请 Hyperliquid 创始人 Jeff Yan 系统讨论：从 HRT 离职到 perp DEX 的演化、HyperEVM × Hyper Core 可组合性、staking 三重身份、MEV 与多 proposer 设计、垂直整合 vs 模块化 DeFi、HYPE 作为"钱"的 thesis。比 FwM S6E2 更偏商业/产品视角。

## 元数据

| | |
|---|---|
| 频道 | Bell Curve（Blockworks） |
| Season | S9E3 |
| 日期 | 2025-05-13 |
| 嘉宾 | **Jeff Yan** — Hyperliquid 创始人；ex-Hudson River Trading (HRT) |
| 主持 | **Mike Ippolito** + **Myles O'Neil**（双主持） |
| 时长 | 1:28:37 |
| 源 | https://www.youtube.com/watch?v=xHGKv0Cx7ao |
| 字幕来源 | YouTube auto-captions |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿（重译版）
- [`transcript.en.md`](transcript.en.md) — YT auto-cap（171 chunks）

## 章节
1. 开场 + Hyperliquid 起源（0:01 - 7:16）
2. 从 perp DEX 到 L1：为什么要自建 EVM（7:16 - 22:26）
3. MEV、toxic flow 与多 proposer 设计（22:26 - 38:50）
4. 模块化生态、builder-deployed perps 与 fee 分成（38:50 - 53:24）
5. 垂直整合 vs DeFi 韧性 + 稳定币经济学（53:24 - 1:00:39）
6. Hype 代币定位、美元定价与 Chameleon 收尾（1:00:39 - 1:05:48）
7. 主持人复盘上：模块化 vs cold-start 策略（1:05:48 - 1:13:08）
8. 主持人复盘下：Hype 代币、L1 决策与长尾资产（1:13:08 - 1:28:30）

## 核心论点

- **HyperEVM × Hyper Core 可组合性**：自建 L1 不只是 perp 交易所，是面向 DeFi 应用层的"高性能 EVM"。Hyper Core（原生 perp 撮合）与 HyperEVM 在同一区块里互操作
- **Staking 三重身份**：HYPE staking 同时承担 (1) 守网 (2) 手续费折扣 (3) HIP-3 perp deployer 抵押 — 一个代币三种 utility
- **MEV 作为 toxic flow 子集**：Jeff 把 MEV 不当成"问题"而是 toxic flow 的一个子集；多并发 proposer + 区块速度形成"区块速度即解法"的三角
- **DEX vs CEX 真正护城河**：不是费率/UX，是社区与去中心化 — CEX 永远造不出可靠的"public good"用户感
- **一方 vs 三方应用**：让 perp 像哈希函数一样成为"public good"基础原语，三方应用免费用，HYPE 在上面收税
- **垂直整合的悖论**：DeFi 信仰模块化，但 Hyperliquid 选了"垂直整合 + 协议化协调" — Jeff 论证 10,000 人在 1,000 公司 + 协议比模块化更高效
- **稳定币经济学**：Hyperliquid 暂不优先抓稳定币 yield — 因为 USDC/USDT 已经把这个市场吃干净
- **HYPE 作为"钱" thesis**：钱不能强 build，只能通过实际经济活动慢慢沉淀

## ⚠️ Flag

- **本集经历过一次重译**：原始版本 16K 字 / 密度 0.93（YT auto-cap filler 过度压缩）。重译版 22K 字 / 密度 1.28，过硬性下限
- ASR 严重误识：Myles 被识为 Monae/Monet、Hyperliquid 被识为 hyper liquid/hyperloop/hyperlid 等 5 种变体、Vitalik → italic、Jeff → jeeoff — 全部已修
- Mike vs Myles 区分把握度中等（Mike 主导提问 / Myles 更技术深入）

## 与本库其他集的关联

- 与 **Jeff Yan FwM S6E2 (2023-05-08)** 形成 Jeff Yan 双集组合：FwM 集偏 HFT MM 技术细节 + Hyperliquid 起源；这集（2025-05-13）偏后续业务发展 + L1 决策。**建议按时间顺序合读**
- 与 **Bell Curve Solana MEV (Eugene Chen / Lucas Bruder)** 对应：crypto MEV 双视角 —— Solana Jito + Phoenix vs Hyperliquid 自建 L1
- 与 **Annanay Kapila FwM S7E24 (Perpetuals)** 互补：perp 微观结构理论 vs Hyperliquid 实际产品
