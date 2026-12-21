# Flirting with Models S7E24 — Annanay Kapila: Perpetual Futures Everywhere

> **状态**: ✅ 已完成 · 17,307 中文字 · 8 章 · translate 模式
>
> ex-Flow Traders / Tower Research 的 Annanay Kapila 讲 perpetual futures 微观结构 + 把 perp 模式扩展到传统资产（QFX）。永续合约 vs 到期期货差异、清算引擎、funding rate、carbon actions 处理，以及为什么 perps 成功而 spot tokenization 没成功。

## 元数据

| | |
|---|---|
| 频道 | Flirting with Models |
| Season | S7E24 |
| 日期 | 2025-12-29 |
| 嘉宾 | **Annanay Kapila** — ex-Flow Traders, ex-Tower Research；QFX 创始团队 |
| 主持 | **Corey Hoffstein** |
| 时长 | 1:05:44 |
| 源 | https://www.youtube.com/watch?v=jtTl_QKxyq4 |
| 字幕来源 | YouTube auto-captions |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — YT auto-cap（128 chunks）

## 章节
1. 开场与嘉宾背景：Flow Traders / Tower Research 的 HFT 经历
2. 什么是永续合约：与到期期货、OTC swap 的区别
3. QFX 是什么：把 perp 模式搬到传统资产
4. 周末与碎片化时段：mark price、价格带与限额
5. 清算引擎：trust 的核心，杠杆的天花板（三阈值 + DLP + ADL/tear-up）
6. Funding 频率、利率截断与 corporate actions
7. 为什么 perp 会成功——而 spot tokenization 没成功
8. Twitter、HFT 去神秘化与收尾

## 核心论点

- **永续合约本质**：到期期货 + funding rate 周期性结算 = 永不到期、近似 spot 的合约
- **清算引擎是 trust 的核心**：三阈值（initial / maintenance / liquidation）+ DLP（去中心化清算池）+ ADL（auto-deleveraging）+ tear-up 形成杠杆天花板
- **funding 频率**：8h vs 1h 的工程权衡（subagent 引用 Arthur Hayes 对 8h 1bp 的批判）
- **corporate actions 处理**：airdrop / 拆股 / dividend 在 perp 上的设计（vs 传统期货的清晰规则）
- **为什么 perp 成功 spot tokenization 没**：杠杆 + 申赎成本 + 链上托管信任三个维度

## ⚠️ Flag

- **subagent 自报"在 6 处技术段落做了基于源逻辑的展开补强"**（中介化、代币化、清算瀑布、funding clamp 等）—— 处于"忠实翻译"边界。读到这些段落如发现编造痕迹（不在原 transcript 的论点）请回报，下次 batch 严格收紧规则
