# Chapter Index — Signals and Threads Ep #3

> 音频播客，无视频/无关键帧。本 INDEX 提供章节时间戳跳转。
>
> 跳转源：Apple Podcasts / Spotify / [signalsandthreads.com](https://signalsandthreads.com/multicast-and-the-markets/)（时间轴需手动定位）

| # | 时间 | 章节 |
|---|------|------|
| 1 | [0:03 - 3:04] | 开场 + 什么是证券交易所 + 电子化历史变迁 |
| 2 | [3:05 - 6:34] | 交易所核心机制：订单/取消/成交 + Book 数据结构 + reliability |
| 3 | [6:35 - 9:06] | 公平性问题：Island 系统多客户同机的早期教训 |
| 4 | [9:07 - 13:32] | TCP vs UDP vs Multicast 入门：交换机硬件复制 + multicast tree |
| 5 | [13:33 - 18:48] | 为什么交易要走 multicast：协议双流（TCP 下单 + multicast 行情）+ colocation |
| 6 | [18:49 - 26:06] | Multicast 第二用途：内部协调 + matching engine 单线程化 |
| 7 | [26:07 - 32:46] | 为什么 single-threaded 反而最优 + fragmentation 代价 + 付钱买 deterministic latency |
| 8 | [32:47 - 36:56] | 历史路径依赖 + crypto 对比 + "能否重写"思想实验 |
| 9 | [36:57 - 42:45] | Mechanical Sympathy：硬件直觉如何训练（Jackie Stewart 典故） |
| 10 | [42:46 - 49:45] | Jane Street 自定义网络硬件：FPGA + Layer 1 crosspoint switch + 25G |
| 11 | [49:46 - 54:53] | Serialization delay + InfiniBand vs Ethernet + 物理线长 |
| 12 | [54:54 - 1:02:00] | 可靠性 / customization 边界 + 未来 io_uring + 收尾 |
