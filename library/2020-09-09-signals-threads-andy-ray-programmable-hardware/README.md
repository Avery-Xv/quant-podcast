# Signals and Threads Ep #1 — Programmable Hardware

> **状态**: ✅ 已完成 · 13,891 中文字 · 7 章 · translate 模式
>
> Jane Street 硬件团队负责人 Andy Ray 讲 FPGA 经济性 + Hardcaml DSL：为什么交易公司要自研芯片代码、ASIC vs FPGA 的本质差异、从 Verilog 痛苦到 OCaml-based Hardcaml 的演化、Jane Street 实际用 FPGA 做什么（网络包处理 + 做市数据）。

## 元数据

| | |
|---|---|
| 频道 | Signals and Threads（Jane Street） |
| Ep | #1 |
| 日期 | 2020-09-09 |
| 嘉宾 | **Andy Ray** — Jane Street Hardware team lead |
| 主持 | **Ron Minsky**（Jane Street CTO） |
| 时长 | 59:07 |
| 源 | https://signalsandthreads.com/programmable-hardware/ |

## 文件

- [`LECTURE-NOTES.zh.md`](LECTURE-NOTES.zh.md) — ★ 完整中文讲稿
- [`transcript.en.md`](transcript.en.md) — 原英文 transcript（Jane Street 官方，85 turns）

## 核心论点

- **硬件抽象代价**：CPU 是通用机器，付出代价是延迟和功耗；FPGA 把指令解释换成电路直接连线
- **ASIC vs FPGA**：ASIC 量大才划算（百万级），FPGA 是"可重配置 ASIC"，适合金融这种小批量极致延迟场景
- **Hardcaml**：Jane Street 自研 OCaml-based HDL，避开 Verilog/VHDL 的工程缺陷（无类型、无现代抽象、糟糕的工具链）
- **抽象层之争**：High-level Synthesis（C→硬件）走不通，Bluespec（atomic action）和 Chisel（Scala-based）是更可行的方向
- **Jane Street 用例**：FPGA 主要做网络包处理 + 做市数据 pipeline，不是 matching engine 加速
