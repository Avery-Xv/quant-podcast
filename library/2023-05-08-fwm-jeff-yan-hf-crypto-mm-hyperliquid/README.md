# Flirting with Models S6E2 — Jeff Yan: HF Crypto MM & Hyperliquid

> **状态**: ✅ 已完成 · 17,298 中文字 · 7 章 · translate 模式
>
> Hyperliquid 创始人 Jeff Yan（ex-HRT）讲 HFT crypto market making 基础 + 中心化交易所 infra quirks + adversarial algorithms + 为什么 HFT P&L 对中期价格预测有信息量；后半 Hyperliquid 起源、L1 选型、AMM 批判。

## 元数据

| | |
|---|---|
| 频道 | Flirting with Models |
| Season | S6E2 |
| 日期 | 2023-05-08 |
| 嘉宾 | **Jeff Yan** — Hyperliquid 创始人；ex-Hudson River Trading；前 Chameleon Trading |
| 主持 | **Corey Hoffstein** — Newfound Research 联创 / CIO |
| 时长 | 1:12:16 |
| 源 | https://www.youtube.com/watch?v=HqCksxcX49w |
| 字幕来源 | YouTube auto-captions（无人工字幕） |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — YT auto-caption 清洗后的英文 transcript（30s 切片，140 chunks）

## 章节
1. 开场与 Jeff 的职业轨迹（0:10 - 5:21）
2. 做市 vs 主动成交：HFT 的两条路（5:21 - 9:00）
3. 基础设施与数据：脏活才是 alpha 的源头（9:00 - 20:22）
4. 入门路径选择与对抗性算法（20:22 - 32:20）
5. HFT P&L 的预测性与"黏滞流体"市场模型（32:20 - 45:20）
6. DeFi 的失望与 Hyperliquid 的诞生（45:20 - 54:38）
7. L1 选型、AMM 批判与终极愿景（54:38 - 1:12:16）

## 核心论点

- **HFT 的两条路**：做市（passive quote）vs 主动成交（aggressive taker）—— Jeff 大量讲 HRT 的做市基本功
- **infra 脏活才是 alpha**：低延迟连接、订单簿数据预处理、交易所 API quirks 解决 —— 不是数学/策略层面的 alpha
- **adversarial algorithms**：HFT 对手不是普通参与者，对方算法主动针对你的报价行为
- **HFT P&L 的信息价值**：成功的 HFT 策略的盈亏曲线本身就是市场微观结构信号 —— Jeff 类比"黏滞流体"
- **Hyperliquid 起源**：从对中心化交易所 infra 的不满 → 自己造去中心化永续合约交易所
- **L1 选型**：为什么不用 Ethereum/Solana，自己造 HyperBFT 共识（订单簿性能 vs 通用 L1 的取舍）
- **AMM 批判**：Uniswap-style AMM 对真做市效率低（LVR/无常损失），订单簿才是正解

## ASR 处理 flag

YouTube auto-caption 质量尚可但需修正大量专名：`hoffstein→Hoffstein` / `hyper liquid→Hyperliquid` / `hudson river→HRT` / `chameleon trading→Chameleon` / `tradify→TradFi` / `john henryman→Tendermint`（ASR 严重误识）/ `auger→Augur` / 大小写规范化 L1/L2/MEV/USDC/dYdX 等。subagent 已全部修正。
