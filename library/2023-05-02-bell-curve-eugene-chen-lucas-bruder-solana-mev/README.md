# Bell Curve — Solana's MEV Problem (Eugene Chen × Lucas Bruder)

> **状态**: ✅ 已完成 · 28,347 中文字 · 8 章 · translate 模式
>
> Bell Curve 主持团（Mike Ippolito + Hasu）邀请 Phoenix CLOB 创始人 Eugene Chen + Jito 创始人 Lucas Bruder，系统讨论 Solana 上的 MEV：Solana 没有 mempool 的微观结构含义、Phoenix 链上 CLOB 设计、Jito 的 bundle/auction 机制、与 Ethereum MEV 生态的对比。

## 元数据

| | |
|---|---|
| 频道 | Bell Curve（Blockworks） |
| 日期 | 2023-05-02 |
| 嘉宾 | **Eugene Chen** (Ellipsis Labs / Phoenix Solana CLOB 创始人) + **Lucas Bruder** (Jito Labs 创始人) |
| 主持 | **Mike Ippolito** + **Hasu**（联合主持） |
| 时长 | 1:41:44（本批最长） |
| 源 | https://www.youtube.com/watch?v=IknurQzmVhY |
| 字幕来源 | YouTube auto-captions |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿（4 人对话，196 chunks 全覆盖）
- [`transcript.en.md`](transcript.en.md) — YT auto-cap

## 章节
8 章（具体分章见讲稿目录）。核心结构：MEV 基础 → Solana 缺 mempool 的影响 → Jito 的解决方案（bundle + auction） → Phoenix 链上 CLOB 设计 → 与 Ethereum 生态对比 → 未来。

## 核心论点

- **Solana 没有 mempool**：交易直接发给 leader，没有传统 Ethereum 那种公开 mempool —— 这从根本上改变了 MEV 形态
- **Jito 的 200ms bundle auction**：把 MEV 提取通过 off-chain 拍卖机制规范化，验证者收 tip 排序交易
- **98% 套利失败统计**：Lucas 公布 Jito 实测数据 —— 大多数尝试套利的交易直接打水漂，揭示 crypto MEV 的极度竞争
- **Phoenix CLOB 设计**：在 Solana 上做链上限价订单簿，Eugene 解释为什么 AMM 在很多场景被 CLOB 击败
- **多维 EIP-1559**：Eugene 提出更细粒度的 gas 定价模型（不同资源分别定价）
- **三明治攻击解剖**：MEV 经济学的具体例子，validator + builder + searcher 的利益分配
- **Solana 宕机分析**：Lucas 视角的具体技术原因 + Firedancer/Jump 客户端冗余的必要性
- **TradFi vs DeFi 延迟论**：Eugene 比较传统市场 colocation 与链上区块时间的本质差异
- **MEV-Boost vs Jito**：以太坊和 Solana 上的两套 MEV 基础设施对比

## ASR 修正亮点

subagent 修正了大量 ASR 严重误识：
- **Jito** 被识为 8 种发音：judo / cheeto / gito / g2 / gef / gef2 / vegeta / 全部还原
- **Vitalik** → "italic"
- **Phil Daian** → "phil dan"
- **@buffalu** → "buffalo"
- **Anatoly Yakovenko** → "anatolia"
- **Firedancer** → "fire dancer / fire then"
- **Robert Miller / John Charbonneau / Phil Daian / Xavier (Chorus One)** 等 MEV 研究人员姓名全部正确还原

## ⚠️ Flag

- Hasu 是联合主持，subagent 准确识别（开场 "I'm joined as always by my trusty co-host" 自报）
- 章节 7 末尾 Hasu/Eugene 关于 "MEV-capturing AMM 需不需要 app chain" 的辩论有几处主语切换不清，subagent 按上下文判定
- 结尾 wrap-up 双主持长对话（~22 分钟）说话人区分把握度中等偏高

## 与本库其他集的关联

- 与 **Jeff Yan FwM S6E2** 互补：Jeff 也讨论 HFT 在 crypto 的演化，但更偏中心化交易所；这集更偏链上 MEV / DEX 设计
- 与 **Brian Nigito Ep#3** 形成对比：传统交易所 matching engine 单线程 vs Solana validator + Jito bundle auction
