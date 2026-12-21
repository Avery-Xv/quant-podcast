# Flirting with Models S6E2 — Jeff Yan: HF Crypto MM & Hyperliquid（中文讲稿）

> 主持人 Corey Hoffstein (Newfound Research) × 嘉宾 Jeff Yan (Hyperliquid 创始人, ex-HRT) | 源：[YouTube](https://www.youtube.com/watch?v=HqCksxcX49w) · 时长 1:12:16
> ⚠️ 字幕来源：YouTube auto-captions（无人工字幕）

## 目录

1. 开场与 Jeff 的职业轨迹（0:10 - 5:21）
2. 做市 vs 主动成交：HFT 的两条路（5:21 - 9:00）
3. 基础设施与数据：脏活才是 alpha 的源头（9:00 - 20:22）
4. 入门路径选择与对抗性算法（20:22 - 32:20）
5. HFT P&L 的预测性与"黏滞流体"市场模型（32:20 - 45:20）
6. DeFi 的失望与 Hyperliquid 的诞生（45:20 - 54:38）
7. L1 选型、AMM 批判与终极愿景（54:38 - 1:12:16）

---

## Chapter 1：开场与 Jeff 的职业轨迹（0:10 - 5:21）

**Corey**：大家好，欢迎收听节目，我是 Corey Hoffstein，这里是 *Flirting with Models* —— 一档拉开量化策略幕布、揭示其背后人性因素的播客。Corey Hoffstein 是 Newfound Research 的联合创始人兼首席投资官，由于行业监管规定，他不会在本播客中讨论 Newfound Research 旗下的任何基金。所有播客参与者表达的观点仅代表他们个人，不代表 Newfound Research 的观点。本播客仅供参考，不应作为投资决策的依据。Newfound Research 的客户可能在本播客讨论的证券上持有头寸。更多信息请访问 thinknewfound.com。

本期节目的嘉宾是 Chameleon Trading 创始人 Jeff Yan。Jeff 的职业生涯始于 Hudson River Trading 的高频交易岗位，但很快他就转战加密世界，在那里搭建起了这个领域内最大的做市公司之一。在 Jeff 先帮我把高频做市（market making）的基本概念过一遍之后，我们会切入一些更深的内容，尤其是围绕中心化加密交易所的部分——包括基础设施的怪癖（infrastructure quirks）、对抗算法（adversarial algorithms），以及为什么 HFT（高频交易）的 P&L（盈亏）实际上可能对中期价格走势具有预测性。在对话的后半段，Jeff 会讲他对当前去中心化交易所的批判，并介绍 Hyperliquid——一个建立在自有区块链之上的新型去中心化交易平台，目标是为 perpetual futures（永续合约）提供高性能的 order book（订单簿）撮合。请享受我与 Jeff Yan 的这次对话。

Jeff，欢迎来到节目。这一季我们一开场就上加密的内容，看看听众会怎么回应——但我觉得这期会很有意思，因为我们会聊高频交易，可能还会挖一点高频交易里的"秘密"，然后在对话的后半段会聊协议设计——那是一个完全不同的、量化思维的新领域。所以非常高兴你能来，谢谢你接受邀请。

**Jeff**：很高兴来到节目，Corey，谢谢你邀请我。

**Corey**：我们先按惯例来，给那些可能还不认识你、或者还没追上你那条增长得很快的 Twitter 信息流的听众，介绍一下你的背景。

**Jeff**：我的故事大概跟外面很多 HFT 圈的人挺像。我从哈佛毕业，主修 computer science and math（计算机科学和数学），毕业之后直接去了 Hudson River Trading (HRT)——这是 TradFi（传统金融）里比较大的 market maker 之一。我在那里做 US equities（美股）。体验非常棒——是一个完美的环境。我加入的时候大概是 150 人，现在我知道规模已经大得多了。我对它的评价怎么夸都不为过——学到了非常多东西，做的全是最有意思的问题，工程和数学的混合比例对一个 quant（量化研究员）来说简直是天堂。

但 2018 年来了，伴随而来的是那一波建立在 Ethereum 之上的 smart contract（智能合约）的加密狂热。我读了 yellow paper，一下子就 click 了——我知道这就是未来。于是我从 HRT 离职，去搭建一种 L2 exchange（二层交易所）协议——它是一种 prediction market（预测市场）的形态，因为当时 Augur 已经找到了不错的 product-market fit，但我们真正感兴趣的是底层的交易所技术。我们融了钱，搬到了旧金山，组了一个团队来搭这个东西——但几个月之后就把项目关了，因为我们意识到时机不对。监管不确定性很大，更重要的是我们 really couldn't find users（真的找不到用户）——当时大家几乎不懂 smart contract 是怎么用的，他们更感兴趣的是在 token 上做投机，对 DeFi 本身并没有什么兴趣。

所以把那个项目关了之后，我做了一段时间的 soul searching（灵魂拷问），去旅行了一阵，最后还是决定回到 trading，因为做交易这件事的日常 day-to-day 比挣扎着找 product-market fit 要 a lot more interesting（有意思得多）。我本来在想要不要回到业界、加入某家公司，但既然我从搭交易所那段经历里学了一堆加密相关的东西，我想"既然我懂这些，那干脆先自己尝试 trade crypto"。一开始它真的只是一个 side project（副业项目），但我很快就看到了那里的机会，规模 scaled up 的速度比我预想的快得多——我对市场的 inefficient（低效）程度感到惊讶。于是就埋头干这件事，到现在差不多三年了。我大概是 2020 年初才真正认真做的，时机非常好，正好赶上"跟着市场一起成长"——当市场体量翻 10 倍、甚至 100 倍的时候，我们也跟着 grow with it（长起来了）。最终我们的市场份额成为中心化交易所做市商里最大的之一。

大概一年前，我们开始看 DeFi 的交易机会。那种感觉非常 reminiscent of（让人想起）当年我们开始做中心化交易所交易时的样子——市场上有大量 inefficiency（低效），但这一次问题在于：协议本身设计得 quite poorly（相当糟糕）。我们也看到了对一个真正去中心化产品的需求——FTX 事件之后，人们终于 catch on（意识到了）"not your keys, not your coins"（不是你的密钥，就不是你的币）这种对手方风险的事情。所以基本上对我们来说这一下子就 click 了——这就是搭建去中心化交易所的正确时机。我们做这件事到现在大概一个多季度，HFT 那一块还在后台跑、处在 autopilot 维护模式，但我们现在的重心和兴奋点都放在搭这个 DEX（decentralized exchange，去中心化交易所）上。

---

## Chapter 2：做市 vs 主动成交：HFT 的两条路（5:21 - 9:00）

**Corey**：里面有很多可以挖的东西，我们后面会聊到的。我特别想聊一下你在高频这一摊里学到的经验，以及这些经验最终是怎么影响到你设计这个 DEX 的。但我想先从高频的基础聊起。当我跟做高频的人聊天的时候，感觉做市（making）和主动成交（taking）之间的选择，是你必须做的最大的 decision（决策）之一——它似乎是一条 very clear line in the sand（很清晰的分水岭），两类策略的具体打法非常 differentiated（不同），要在每一类里 succeed（成功）所需的能力也不一样。希望你能解释一下两者之间的差异，以及这些差异对策略设计、infrastructure 需求乃至 research process（研究流程）的影响。我一直在想，这就是你开始做 HFT 的时候第一个需要做的 big decision。

**Jeff**：从高层次上讲，我想说两者的相似点比差异点更多。归根结底，你都是在做这种高度依赖 infrastructure、对延迟极其敏感的交易。但在很多方面，它们也是相反的。最大的一个差异是：做市更偏 infrastructure、更重型；主动成交更偏 stats、math、model 这一侧。所以决定走哪条路的最佳方式，就是看你自己倾向于哪种工作、哪种研究方向。

举一个具体的例子。做市的时候，你完全被进场的对手方牵着走，你不能 slip up（出错）。你经常持有相当大的 implicit exposure（隐性敞口）——因为你 lever up（加杠杆）了，又同时在很多个 instrument（品种）、很多 price level（价位）上挂着 open order（未成交挂单）。一旦你 screw up（犯错），那种 heavy tail（厚尾）真的会非常痛。

而 taking 这一侧，你可以有一种策略一天才下一次单——它仍然可以是一个非常好的策略，仍然可以是高频的——可以是基于新闻的，也可以是某种小众信号——但你有那种 luxury（奢侈品级）的余地去把它做得更聪明。如果你的策略大多数时候 slow、大多数时候不触发，that's okay，只要你触发的时候它的表现是好的就行。

但做市完全不是这样。如果你 99% 的时间都做得很好，1% 的时间稍微 slow 一点、跟不上数据，那 1% 时间亏掉的钱就足以把另外 99% 时间赚到的 P&L 全部 negate（抹平）。这就是两者之间 infrastructure vs model 的根本差异。

**Corey**：这样讲是不是太简化了——做主动成交的时候，你预期市场会朝你交易的方向移动，因为你愿意跨过 bid-ask 价差（买卖价差），所以你期待市场继续走；而做市的时候，你希望市场不要动——对手方跨过价差来吃你的单，然后你希望市场不动，这样你能再跨一次价差卖回去。一个是希望市场在这一笔交易期间几乎是平的，一个是希望有方向性的移动，这样描述算公平吗？

**Jeff**：对，正是这样。在 HFT 里我们倾向于 mark out（盯市评估）到非常短的时间窗口，但这件事其实在任何频率上都成立——不管你交易的频率是什么，你 take 的那一瞬间，你实际上就在承受一笔亏损，因为你 mark to mid（按中间价计算）的那一刻你就是亏的。你只有在平均意义上、在你的预测时间窗口内、价格平均能补偿你这笔即时亏损再加上手续费，你才会盈利。

而做市的时候是反过来——初始 P&L 就是它能达到的最高值，你已经赚到了一个 spread。但你赌的是：这笔成交在平均意义上不是 adverse selection（逆选择，对你不利的成交）。所以做市天然的特点是：如果你把你所有成交在持有期上做 mark out 平均，那这条 P&L 会随时间衰减——你的希望是它不要衰减到零以下。整个生意基本上就是在管理这种衰减。

---

## Chapter 3：基础设施与数据：脏活才是 alpha 的源头（9:00 - 20:22）

**Corey**：在我们这次通话之前你提到过——把生意 scale up（做大）的时候最难的部分，其实不在 research（研究）这一侧，而在 infrastructure（基础设施）这一侧。我在 Twitter 上看到你说过类似的话，大致是"知道怎么 normalize 数据本身不会让你 print money（印钞），但没有它你肯定 won't（印不出钞）"。希望你能聊聊你在 infrastructure 这一侧学到的几个最大的经验，以及为什么你觉得它这么重要？

**Jeff**：你这个问题其实有两部分，它们也密切相关。一部分是 trading infrastructure（交易基础设施），另一部分是 research infrastructure（研究基础设施）。数据清洗这种事其实落在 research 这一侧，它更像是 statistical practice（统计实践）层面的事情；而 trading infrastructure 是 HFT 比较独有的东西。这两块都极其重要。

统计那一侧大家可能更熟悉，但还是值得强调一下：HFT 里 signal-to-noise（信噪比）这件事的 regime（量级）比学术界研究的大多数东西要差好几个 orders of magnitude（数量级）。所以过滤 outlier（异常值）的重要性是 exponentially（指数级）更高的。如果你不正确地处理这件事——如果你只是直接忽略所有的 outlier——那真的发生 Black Swan（黑天鹅）尾部事件的时候你的模型会被 screwed over（搞死）；但如果你不去过滤、不去正确地归一化它们，那么这几个数字基本上就会 determine your entire model（决定你整个模型）。具体来说，看你做的是什么，用 percentile（分位数）往往会比用 actual values（原值）更稳健。而如果你确实用原值，那就要问：你是把 outlier 丢掉？还是 clip（截断）？这些选择对结果有非常大的影响。

在基础设施这一侧，我们学到的最大的教训听起来有点傻，但你真的需要亲手踩一遍才能学会——你必须 look at the data（去看数据）。你可能会觉得自己很聪明，已经有了一个很好的 pipeline 来把数据清干净、给你想要的输入喂给模型；但实际上，花在 look at data 上的时间永远不会嫌多，你总是会学到新东西。所以开始做的时候，就直接把交易所给你的所有 raw stuff（原始数据）写下来，逐条 comb through（梳理），去找 outlier，做 sanity check（合理性检查）。

一个 super pretty crazy 的例子。某次某个交易所的 feed 机器上出了 bug，把 price 和 size 这两个字段对调了——我忘了是 book stream 还是 trade stream，反正这把我们内部的计数代码彻底搞坏了。想象一下，Bitcoin 的 price 和 size 被对调——"20K 0.1" 这件事被记录成了 "0.1 20K"。我会说很多公司在这种事故里要么直接停盘，要么快速地把数据源切到一个备用 alternative data source。但你真的要尽量贴近 raw data（原始数据），因为不管你写多少逻辑，它都不可能 perfectly robust（完美稳健）。

另一个建议是：要重点关注 timestamp（时间戳）。交易所通常会跟着数据给你一堆 timestamp，搞清楚每一个 timestamp 的精确含义这件事是落在你头上的。这件事在理解黑盒、理解你的延迟时非常关键——你到底在测量什么？你是不是跟得上？或者比如说他们给你发了垃圾的 timestamp——timestamp 本身就是一个很好的方式去区分这几种不同情况。

**Corey**：高频交易员之间经常讨论的一个概念是 "fair"（公允价）。我知道你也写过几次，提到过要确保有人围绕 fair 在交易。什么是 fair？怎么衡量？为什么它是一个重要的概念？

**Jeff**：对每一家做交易的公司来说，"fair" 的含义都略有不同，它其实反映的是你做的是哪种风格的交易。但宏观上的共性是：fair 是把你建模的那些东西抽象成一个预测价格。它是一个非常有用的抽象，因为它把"写一个盈利策略"这个问题切成了两块——而根据你做的是哪类策略，这两块的难度是 comparably difficult（难度相当）的——一块是预测价格的那一块，另一块是执行你订单的那一块。这有点回到你前面问的 making vs taking 的问题：making 更重在执行那一侧，taking 更重在建模那一侧。所以做 taking 的话，你几乎把所有时间都花在思考这个 fair price 上。

至于 fair price 里到底应该放什么进去，这真的是看你这个 trader——你觉得自己在处理哪类数据上有 edge？市场在哪里是 inefficient（低效）的？另一件事是：fair price 不一定只有一个。你可能有多个 fair 作为输入——这种就更像机器学习风格的交易。你可能有一个 1 秒的预测、一个 1 天的预测，你的执行策略可以用不同方式去结合它们——优化问题在 P&L 空间里可以呈现出不同形态。

但刚开始的时候，你可以用一个非常干脆的切法走得很远：好，我先把所有功夫花在弄出一个数字上——这个数字就是我交易围绕的中枢，我会围绕它去报价、用它来跨 spread——这就是我的 oracle（神谕）；然后再来想，好，这个 oracle 价格已经给我了，那我围绕它执行的最佳方式是什么？

**Corey**：那个 oracle 价格能不能像这样简单——你只看一个交易所，你可能会说"流动性几乎全在 Binance，那我就假定 Binance 的价格就是 fair"，然后如果别的交易所滞后了几毫秒或几秒，你就用 Binance 当 fair，OK 我可以在 OKX 上跨 spread 去抢，因为我预期它会在不同交易所之间追上来。然后还有另一类更统计的方式估 fair——你不从某一个交易所取 truth，而是试图用其他 order book 相关的信号去构造 fair。这样讲算正确的解释或者 idea 吗？

**Jeff**：对，这个思路是对的。把最活跃的 venue（场所）作为 fair，是一个非常好的 first approximation（初步近似）。在我开始做加密之前——回到那个远古的年代——我觉得这大概就是最佳做法，因为那时候交易所之间有十几个 arbitrage（套利）机会，问题不是"怎么预测价格"，而是"怎么把钱在交易所之间挪"，所以这种做法那时候 work 得非常好。这些年走过的轨迹挺有意思——先是 liquidity 的 splintering（分裂、分散），然后又有一定程度的向 Binance 集中，尤其是最近。所以你提到的那个方法是个挺好的起点——就用 Binance 作为 fair。

不过话说回来，你要小心直接把一个外部源当 fair。是的，OKX 也许真的就是慢几毫秒，也许不是，今天可能没那么简单了。但比方说每次 Binance 一动，就有一个机会去关掉 OKX 上没人 lift（提走）的 arb——这种事大多数时候是 work 的。但毕竟是加密——OKX 也许某天进入 wallet maintenance（钱包维护），那枚币暂时无法在 Binance 和 OKX 之间充提——你就突然看到 arb 关不上、两边价格分化了——如果你的 fair 就只是 Binance 的价格，那你会被坑。所以即便在最简单的例子里也有很多 subtle（微妙）的东西，永远不会是简简单单从一个 feed 里拉一个数字就叫 fair。但作为初步近似，它确实是个好起点。

**Corey**：这正好顺到我下一个想聊的话题——加密交易所的一些 idiosyncrasy（怪癖）。从历史和口碑上看，它们在技术层面是出了名的不可靠。你刚才举了脏数据的例子——price 和 volume 字段被对调。还有 broken API、文档很差，并不是所有 API endpoint 都有文档，有些 endpoint 是隐藏的，有些参数没人知道是干嘛的。你最近在 Twitter 上发了一个很好的例子，说能跳过 risk engine（风控引擎）、或者让 risk engine 在 parallel（并行）模式下跑，这些都是完全没有文档的。这些就是非常有意思的 orthogonal alpha（正交 alpha）的例子，跟围绕 fair 做价格预测无关。仅仅是比你的竞争对手更懂 API、或者更正确地测量 endpoint 的延迟，里面有多少 alpha？比起更传统的、用 order book 去猜 pressure（压力）和方向的那种统计 alpha，又如何？

**Jeff**：你提到的那条 tweet 是我比较火的一条之一。我到今天还不知道它是不是一个 April Fool's（愚人节）玩笑——好吧愚人节已经过了，所以我可以 allow myself to say 它是个玩笑——但它比大家以为的更接近现实。真正的笑点其实在于：它差不多就是真的。我一直想发一个 follow-up（后续帖），谢谢你的提醒，podcast 之后我应该去补一条。

但你的 intuition（直觉）是对的。你在一家 quant 公司里工作，你会开始养成自己的偏好——or maybe you come in with preference（或者你进来的时候就带着偏好），比如"是的，我学的是数学，那我就只做酷炫的机器学习模型、找信号、生成 alpha，那才是最重要的事，因为那是最难做的事"。这种态度在大公司里也许行得通，因为人们高度 specialized（专业化）。但如果你想要 run hft on your own（独自跑 HFT），那这种态度 you're not going to get anywhere（你哪儿都去不了）。所以你说的那种"脏活"——更好地理解 API、看文档里缺了什么、测量 latencies——这些都是 super important（极其重要）的。

我对 HFT 的 mental model 是这样：HFT——or really just like things in life（其实跟生活里很多事情一样）——它是 a product of many numbers（多个数的乘积）。作为 quant，我还是想以量化的方式来讲——你的努力分散到不同分桶里的时候，桶内是 additive（加性）的——你可以把你的模型变好一点，maybe you like spend 10x time in it（也许你花 10 倍时间在它上面），make 10x stuff Delta（在那个 bin 上做出 10 倍的 delta）；但归根结底，把这些桶 product 起来，整个是乘积。比方说 infrastructure × model。一个具体的例子：as a concrete example（举个具体例子）——如果你的 infrastructure 是 1、modeling 是 10，那你下一个单位工作应该花在哪？显然，you can mathematically see you should always work on the thing that is smallest（数学上你永远应该去做那个最小的项）。HFT 难的地方在于：要搞清楚这个公式里"animals playing together"（一堆变量一起耦合在一起）的每一项各是多少其实是很难的。

我们刚开始的时候以为这主要是 modeling 工作，但你需要做这种 meta-analysis（元分析）——"等等，我到底在做最重要的事吗？"你很快会意识到这并不 obvious（显然），而光是"知道该去做什么、什么时候做"这件事本身就是巨大的 edge。永远是去摘 lowest hanging fruit（最低的果子）——80/20 原则——尤其是在事情顺的时候，你很容易掉入一个陷阱："好，基础都打完了，那我去做点酷的机器学习研究、做点 innovative 的东西吧。" 我们自己也 fell into this trap as well（掉进过这个陷阱）。倒不是说那边没有 alpha，但那是 a lot of work for diminishing returns（要做大量工作换来逐渐递减的回报）。所以当你是一个小团队、机会还很多、策略也跑得不错的时候，永远要诚实地问自己——don't be convinced by what the data tells you（不要被数据告诉你的东西糊弄过去）——你还有更基础的工作要做。

---

## Chapter 4：入门路径选择与对抗性算法（20:22 - 32:20）

**Corey**：对那些想入门做加密 HFT 的人，你的建议是——要么直接上 Binance 做市、把重心放在 alpha generation（alpha 生成）上——我把这种理解为 taking 而不是 making；要么挑一个 long tail（长尾）交易所，去搞清楚那个长尾交易所的 infrastructure quirk（基础设施怪癖），把那当作 edge 的来源。能不能展开讲讲为什么你觉得这两条是最佳路径、它们的方法又有什么不同？

**Jeff**：这有点像那个 "bell curve meme"（钟形曲线 meme）——你最不想做的就是站在中间的那个家伙。在这个例子里，如果把 bell curve 类比成交易所，那大问题就在于中间那一段——比如说排名 2 到 7 的交易所。你比 Binance 少了很多 volume，但你的竞争激烈程度跟它差不多、toxic flow（有毒单流）的程度也跟它差不多，flow 的质量甚至可能比 Binance 更差——至少 Binance 我们知道，它 volume 这么大的原因是它对 retail volume 有 complete stranglehold（完全的垄断性掌控）——我不知道他们怎么做到的，but they do（但他们做到了），数字摆在那里、speak for themselves（自己说话）。所以中间那批交易所，你拿不到那种"toxic flow 加 retail flow"的好混合。大的 HFT 公司们已经 onboard 了头部不知道多少家——let's say like 头部 15 家他们肯定都已经 onboard 了——他们会在那些场所跑满 capacity 的 taker 策略，所以你在那儿 not going to get much juice（榨不出多少汁）。所以如果你愿意去 challenge yourself（挑战自己）做那种超大规模、可扩展的中心化交易所交易策略，那就直接 start with Finance（从 Binance 开始），它会泛化得相当好，there's no point in studying in the middle（没必要去研究中间那段）。

但你提的另一种——也就是站在 bell curve 极左的策略——也完全没毛病。找一个被大玩家忽略的、或者 capacity 不够大不值得他们去做的小机会，没什么丢人的。Niche infrastructure（小众的基础设施）就是个非常好的例子。交易所都是人写的，跟 DEX 一样，协议设计有时候就是 outright dumb（赤裸裸地蠢）；这种情况在很多更小的中心化交易所的技术栈上也能看到，程度轻一些。如果你是唯一一个洞察到它怎么 work 的人，那本身就可以是一个策略——infrastructure 经常本身就是 alpha 的大来源，"infra vs model" 之间其实没那么干净的界限。

这条路你可能会担心：好吧我搞懂了某个小破交易所怎么搞，但这件事对 Binance 派不上用场。是的，确实如此。但我觉得人们低估了"先有一个 live 跑着的东西"这件事——这应该是每个人的头号优先级，根本不应该太在乎它规模有多小。当然有一个下限——除非你做的真是非常奇怪的东西，否则只要那东西有点 volume，你就会赚到一些钱；而如果它 Sharpe 高、稳健、对 tail event 也 robust，那你拥有了 99% 的人没有的东西。是的，那个具体策略也许不能泛化，但根据我的经验：你完整地把一遍 research loop（研究循环）跑下来——也就是把东西推到 production——你学到的东西多到无法想象，到时候你即便把它扔了、转去做 Binance，难度也比一开始就上 Binance 低好几个数量级。

而且经常会发生这种事——也许其他交易所的技术栈不完全一样，但你开始 notice 一些 principle（原则），你开始从那些"已经 work 的东西"里源源不断地获得一个 fountain of ideas（想法的源泉）、获得一个无穷的 stream of ideas（想法之流）。这种来自"已有 working 系统"的想法，往往比你 just out of thin air（凭空）想出来的那些要好得多。两条路都很有价值。如果你不确定，那就从小的开始；老实说，两条路都试一下。

**Corey**：你刚刚用了一个词 "toxic flow"（毒性单流）。能不能给从没听过这个词的人定义一下？

**Jeff**：基本上就是 informed flow（有信息的单流）。我对加密市场怎么 grow up（演化成长）的 mental model 是这样的：我进来的时候已经 a little bit late（有点晚了），所以更早的样子我只能往回 project（投射）想象。但即便我进来的时候，市场上仍然有相当多的零售在做交易，也有大玩家在玩，但当时的 balance（平衡）是：retail 想要的流动性远远超过当时市场上现有的流动性。所以 retail flow 就是你想 target 的对象——最显然的事情是你只要写一个通用的 maker 策略，post（挂出）一些流动性——按我们前面聊 making vs taking 的说法——retail 进来撞到你的 maker 单，你就吃下他们跨过来的大部分 spread。你就这么做就能赚钱，这本身就是一个强信号，说明 flow by and large 是 retail 占主导。

但慢慢地，大家都注意到了这件事，把自己的 micro strategy（小策略）架起来了。然后 maker 这一侧 liquidity 多了之后，taker 策略 suddenly makes sense——spread 收紧，大家开始竞争去 capture 这种好的 retail flow。然后 taker 突然涌入，开始挑那些做错的 maker 单——市场就是这么演化的。taker 提供的 value 其实也不少；并不是说 maker 单都是做市商、taker 单都是零售——它是一个混合体。所以在我看来，最好的市场就是大家自由交易。

但是从一个 maker 的视角来看，这些 taker 是非常 annoying（恼人）的——以前有个超简单的策略，挂个单出去、每次被吃就赚一点钱、像收 retail 1 个 basis point 那样；然后突然之间，在你成交里 1% 的那条尾部上，你每笔亏 10 个 basis point，而你从其他 retail 那儿收的不过就是 1 个 basis point 而已。所以这是一种 mental model。所以 toxic flow 大致就是这种意思——它取决于你问的是谁——单流对谁来说是 toxic 取决于你跑的是什么策略——但大致就是 retail 与 sophisticated 之间的分野。

**Corey**：说到 sophisticated flow——我相信任何高频交易员都会把这种东西视为 toxic——也就是 adversarial algorithm（对抗性算法）——它会去骗你的算法。加密在很多方面来说还是 wild west（西部蛮荒），存在相当程度的赤裸裸的市场操纵——这些操作在大多数传统市场里很可能是违法的，而在这里它就被用来对付你、来骗你、来利用你的任何自动化高频交易策略。我很想知道你在野外见过多少这种情况——也许你可以分享一个你亲历的例子。还有作为一个跑过高频策略的人，你怎么去 protect 自己？

**Jeff**：It is indeed the wild west（确实是 wild west）。看待加密的一种正面方式是：it's also an experiment（它其实是一场实验）——your perspective matters a lot（你的视角非常重要）。监管方明显会 latch on to this（抓住这一点）——"这帮人不遵守我们 carefully researched（仔细研究出来的）证券法"；但 DeFi proponents（拥趸）会说"these securities laws really are probably the result of a lot of lobbying and human judgment（这些证券法其实很可能是大量游说和 human judgment 的产物）——加密是一次机会去看一个 more libertarian（更自由意志主义的）实验——我们到底真正需要监管什么？"I don't know（我不知道真相是什么）——the truth is somewhere in between those two（大概在两者之间）。我不是监管者，也不是政策制定者，所以这些只是我在这件事上的 philosophical thoughts（哲学层面的想法）。

但从 practical 角度看——如果你 don't pay attention to these manipulative extractive strategies（不去关注这些操纵性的、榨取性的策略），你在加密 HFT 里 going to have a hard time（就会过得很惨）。这也不是说交易所不想监管——it's just not clear which bodies regulate which exchanges（只是不清楚哪个 body 管哪个交易所）——certainly not clear to me（至少我看不清）。很多 laws are country—maybe that's a bit of why this happened（很多法律是按国别走的——这也许是为什么会这样）。而且经营一个交易所本身就很难，they've got other things to worry about（他们还有别的事情要操心）。

具体例子。spoofing（虚假报单/欺骗性挂单）是一个很大的。所谓 spoofing 我并不太知道严格的技术定义——美国证券和期货法里有很多术语——但我大致的意思是：你在 order book 和后续的价格图上能非常清楚地看到，有人挂了一些非常巨大的单，他们明显不想被成交。某种意义上，如果这些单真成交了他们会很 unhappy。intent（意图）很难证明，但很明显这些单不是为了被填，是为了给人一种"那一侧有 demand"的印象。结果是：如果某个 algo 在用 order book 上的流动性作为价格走向的信号，那希望就是骗这些 algo 把单挂到错的一侧——然后看那个 spoofing 算法想完成的 trickery（骗术）是什么——可能是在 algo 错挂的那一侧再放一些 maker 单等被 aggress 吃掉，甚至直接 aggress（主动击穿）那些被误挂的 passive 单。这是非常常见的一种例子。

还有一个例子我不知道严格算不算市场操纵——但有一些 pump-and-dump（拉高出货）的小圈子，纯粹是为了好玩。我作为旁观者加过几个、从来没参与过，但这些事还真挺壮观的。最近这种东西被清理了很多，这是好事；但当年它们能制造非常 crazy 的 volume。基本就是某个 insider（圈内人）宣布某个币，我不知道他们是从哪儿找来这么多 retail——反正能说服一大批人同时买，然后 insider 再把货倒给他们。想象一下 HFT 处在这个中间——你可能觉得"这有什么问题"，但实际上 surprisingly tricky（出乎意料地棘手），因为整个 perversion effect（扭曲效应）非常强，你很容易被骗到。

具体怎么应对，回到你之前问的 infrastructure vs model vs strategy 这个问题——你的工作时间往哪儿投。我把这一类视作又一个 category——杂项的、随机冒出来的事件 / 风险管理 / 特殊场景。如果这一项你不做、其他都做得完美，根据你所处的 regime（市场状态）以及你交易的标的，这一块可能就会 make or break（成就或毁掉）你平均的 P&L。

我们第一次撞上这种东西的时候挺吓人的——我猜刚开始一段时间运气好，可能我们最初交易的那些 symbol 比较难被操纵，或者那时候大家还没顾上做这事，所以我们就完全没追这个问题、naively（天真地）在对它一无所知的情况下把系统建起来了。然后等到事情发展得不错、P&L 起来了，突然撞上这些 trick 的时候非常 dramatic——如果你不调你的策略，它们会去做蠢事；有时候自动化交易是最蠢的交易——它就是一个简单的状态机，没有人类裁量权，它就按你写的代码做。你能在一分钟之内亏掉一整天的 P&L。

我们的方法是非常 pragmatic（实用主义）的。你可以坐下来分析，试图建出 model 去预测有没有操纵正在发生；但当时我们最大的 edge 之一就是动作非常快、我们也并不在乎所谓"proper way"（正确做法）是什么——一切非常 grounded in data（以数据为准）。所以我们的做法是：好，这事正在发生、没那么经常发生，那就直接在我们以某个特定 pattern 亏钱的时候把策略 shut off（关掉）。这种东西你一小时之内就能写出来、推到 production，当时这就是我们的 80/20。你确实会错过一些机会，但它给你腾出时间去做那些真正能 10x 你 P&L 的事情，而不是去纠结"5% 的时间策略被关了、我可能错过了什么"。这是个 judgment call（判断题）——核心是去 concentrate 在"最该做的事"上。

从那之后我们有更多时间去做更复杂的 model，去预测这些 regime（市场状态）、搞清楚发生了什么、并且对策略做 continuous adjustment（连续调整）而不是离散的 on/off。所以到现在这个时间点上，我觉得我们对这些操纵者怎么运作、怎么检测他们已经有相当好的理解了。但对刚开始做这件事的人来说，80/20 原则非常重要。

**Corey**：你觉得这种市场操纵、spoofing 这种事，在长尾交易所、长尾币种上更常见一些，还是即便在 Binance 这种交易所、即便在 Bitcoin、Ethereum 这样的资产上你也会看到？

**Jeff**：Bitcoin 和 Ethereum 在任何交易所上都很 rare（少见），因为流动性太大了。我会说这件事更多是关于资产本身，而不是关于交易所——我在几乎所有交易所上都见过，人们在不同交易所做不同的事，控制权属于不同的人，但他们都遵循类似的 pattern。有一个 sweet spot——如果币种流动性太低就不值得做；但某种有点 pale、有点 volume 的资产，你就可以骗骗那些 algo——algo 期望看到某个量级的 volume 和 trading，你可以骗它做一些 bad trades（坏交易）。

---

## Chapter 5：HFT P&L 的预测性与"黏滞流体"市场模型（32:20 - 45:20）

**Corey**：我相信一件事——我们看市场的方式经常受到我们交易时间窗口的影响。你作为一个高频交易员，对市场怎么运作的直觉来自 microstructure，那种直觉应该跟我这种在更长时间窗口操作、更关注长期收益的 fundamental driver（基本面驱动因素）的人非常不一样。你有一条推文我觉得很有意思，你说"一种关于市场的 mental model 是：它像一种 viscous fluid（黏滞流体）——系统冲击在价格发现过程中以 damped oscillation（阻尼振荡）的方式释放"。这个 idea 我觉得非常有意思，想请你展开讲讲——这句话你到底是什么意思。

**Jeff**：我也是一个 big believer in（极其相信）"对事物要有 fundamental 理解"的人——这可能跟我数学和物理的 upbringing（背景）有关。如果我不理解一个东西，我就发现自己很难在这个 black box（黑箱）之上做出 innovation（创新）。所以我喜欢做这些 mental analogy、给事物的运行方式找一些类比和隐喻。viscous fluid 这个模型的话，可能正确的问题应该是：HFT 凭什么 make money（赚钱）？你去问 retail（散户），他们经常觉得这是 predatory（掠夺性）的东西——"他们在 front-running 我们、在 hunting 我们的 stop"，类似这样。我不是在说 HFT 在做 "God's work"（神圣的工作）什么的，但我觉得它的的确确在向这些市场提供一种 needed service（必要的服务）。

所以从"系统冲击"的角度看，我们的模型是这样：在 market structure 之外，一个抽象的价格因外部因素而动，对我们的目的来说这些因素本质上是随机的。可能某个人就是需要买很多、要求即时流动性；可能有一个新闻事件把这个 token 真实的 fair value 改了，所以有一些人要去交易那件事。这种需求经常是凭空冒出来的，然后买完走人；订单簿上是个非常 PVP（player-vs-player）的场景，大家执行非常紧迫，常常是一个循环——有人在做 momentum（动量）交易，成交可以触发其他成交，存在大量 unstable equilibria（不稳定均衡）。

所以会有一个 big shock（大冲击），然后大家进来，几乎是在 "having a discussion"（开一场讨论）——讨论真实的 fair 到底是多少。第一波动作 typically the biggest（通常是最大的），然后经常会有人说"诶，我们 overshoot 了"，会有人进来做 mean reversion（均值回归）的交易——可能是某个中频 trader，也可能是一个 HFT，因为他 just knows like "5 秒之后 fair price 在哪儿"。然后又有人说"不不不，这件事是个 much bigger deal（大得多的事）——我们要开始 TWAP（按时间加权平均价）把价格干到上涨 20%"——Elon 把 Doge 加到 Twitter 上是 real thing（真事儿）——"and you guys are wrong（你们这帮人错了）"——他们会去把 mean reversion 那帮人的单 pick off（吃掉）。所以这几乎是在不同 actor 之间发生一场大讨论 / 大战斗，但核心特征是：动作 get smaller and smaller（越来越小）——人们 voting with their money（用钱投票），越来越多的人进入到他们想要的 position（仓位）里，然后会发生某种 dollar-weighted averaging（按金额加权平均），价格最终 settle at the fair。在所有这些 chaos（混沌）之中，市场就是这么运作的。

HFT 的 mandate 是 "buy low, sell high"。如果你想象那条 squiggly line（上下波动的曲线），HFT 平均来说在曲线低的时候买、在曲线高的时候卖；那么 HFT 的市场冲击在平均意义上是 smooth out（抹平）这条 squiggly line——这对所有人都是好事，它让价格更快地 snap 到 fair price，并且尽可能确保价格沿着它的轨迹尽量贴近 fair。HFT 做得越好——也就是你这个市场上 HFT 流动性越多——这种"流体"就越 viscous（黏滞）。我不知道这个 mental model 完美到什么程度，但那条 tweet 大致就是这个意思。

**Corey**：你问过我一个问题——我觉得 HFT P&L 是不是 positively autocorrelated（正自相关）的？我大概可以想到一些为什么会是的论据——可能它是 regime-dependent（依赖市场状态）的，特别是在左尾——一旦你开始 incur losses（产生亏损），我能想象那个 algo 不管出于什么原因 no longer printing（不再印钞）了，所以你一开始亏就会继续亏。但你做了一个非常有意思的 study——你不是在看 P&L 跟它自己的自相关，而是把它作为一个输入，去做一个预测模型——预测你正在交易的那些标的的中频价格。如果你问我 HFT P&L 会不会对你交易的那些标的的价格有任何预测力，我会说"也许不会，除非是 taker 策略全朝一个方向"——maker 策略我尤其不期待它有预测力。但你发现那里其实真的有信号——你自己 HFT 这一侧的 P&L 是中频价格波动的一个有意义的预测变量。给我展开讲讲。

**Jeff**：这是我们更疯狂的 idea 之一。我之前提到过——基于"已经 working 的东西"去做事，almost always better（几乎总是更好）——你的 hit rate（命中率）会高得多，你有一个 base 可以去 scale。但我们 definitely leave room for（也确实留出空间）去做这种"一次性的疯狂 exploration"，有时候它们真的会 pay off（有回报）。这就是我们做得比较 successful 的 hobby project（业余项目）之一。

进入研究的时候我们没有强先验。主要的动机是：我们能部署到 HFT 上的资本要比 HFT 策略能吃下的多——我们已经把交易所一个个 onboard 完了，那是一个常数因子级的 scaling，回报在递减——因为越靠后的交易所越小。所以也许我们能进入"中频"这件事——那是 golden goose（金鹅），Sharpe 3、Sharpe 4 的策略，容量是 HFT 的 10 倍、100 倍——听上去太好了。这是初始动机。但我们整体上挺相信市场有效——"OK 我们在 HFT 上有所有这些 edge，但你扔给我一些 market data——比如日收益、随便什么——让我去预测日收益，我们都不知道从哪儿下手。"

带着这份谦逊，这个疯狂 idea 是一种切入中频的方式——经常如果你能拿到某个有用的、别人没有的数据源，那这本身就可以是一个交易策略。不是说像那些经典案例那样发卫星去拍停车场——但话说回来，我们有什么数据？嗯，我们有自己的 HFT P&L，它显然是我们 private（私有）的、显然不是随机的，光看图你就觉得很有意思。如果你想想它跟什么相关——回到我们前面聊的 toxic flow vs retail flow——它跟 retail flow 是挺相关的。你的先验大概是：如果你能 segment 出市场上某些 actor、搞清楚他们在做什么，那 in general 来讲这是一个挺好的信号，是一种先验上对某种东西有预测力的信号。方向不那么显然。所以我们就抱着"OK，我们有这个东西，它对 retail flow 有 say，它可能跟某些东西相关——那我们干脆把它过一遍、分析一下"这种动机进去了。

分析的做法是：我们基本上把各种 P&L based 的 feature 跟 delta P&L（P&L 的导数）一起去回归到各种中频 price 单元上。我们也不知道中频究竟怎么 work，所以撒了一张大网——OK 也许 5 分钟 return 我们能预测，也许我们能 scale 到一两个小时。这就是整个 study。我们恰好有这个数据，是因为我们有一个 dashboard，它报告我们所有策略的 P&L，所以我们也可以按交易所、按策略、按 symbol 切片。所有这些切片我们都做了。

数据很 noisy，处理上当然有各种技巧。我们显然不会拿一个 coin 的 P&L 去回归预测那个 coin 的中频走势——噪声太大了。我们基本就是做了一次 80/20，做了一些 bucketing（分桶）、binning（装箱），遵循我们的先验、避免过度过拟合，by and large 我们发现了一个 pretty interesting 的 effect——我觉得这跟我聊过的所有人的直觉都相反——我们的 HFT P&L，不管是 maker 的还是 taker 的，它跟加密的 return 都是负相关的。

这个 effect 挺强的。但你 zoom in、实际去 trade——我们当时超兴奋，"我们就直接干啊，HFT 亏的时候我们就去做中频"——effect 真的很强，我不记得确切数字，但大概是几十个 basis point 在一两小时窗口、容量很高。问题是，如果你实际去看怎么落地——这个信号只会触发"做空"那一面，反过来没有一个对称的效果——我猜也许有，但我们策略不亏钱时不会触发，所以观测不到。OK 那你做空什么？short futures（做空期货）？你真去看怎么落地——首先有一个 effect 是 funding rate（资金费率）——在这种时候，很多 sophisticated（成熟的）玩家其实都在做空。我不觉得所有人都在看同一个信号，但 in general，alpha 跟其他 alpha 是高度相关的——大家可能看的是完全不同的东西，但归根结底 alpha 都互相相关——所以人是聪明的，他们做对的交易。

所以一是 funding rate 这件事。另一件事是：那些表现绝对最好的 symbol——离群点、极端的 success——我们当然在任何 study 里都会看一下这些——但这些往往是非常难做空的资产。净效应仍然 interesting，因为我们交易的时候本身就会积累 inventory（库存）。你可以 internalize（内部冲销）库存——不同公司对这件事的想法不一样——但显然你有事情可做。即便你不去做 internalize，你也可以在这个信号最强的时候 bias 你的策略去不持有 inventory——这有正面效果，但不是一个"独立可做"的、明显的孤立 trade。

所以期货那一侧我觉得有点东西，但不够 compelling 到值得围绕它做一个独立策略——这也是为什么它是"最接近 alpha 的东西"、是"那种可以在 Twitter 上分享的料"。但取决于你的策略组合、你在跑什么，对某些人来说这可能是非常 actionable 的 alpha。

**Corey**：我特别喜欢这个 idea——它可能并不是一个 actionable alpha，比如说真去 short 期货，可能已经被定价进 funding rate 里了；但 bias 你的 inventory 是另一种把这个 alpha 落地的方式——一种可以对你的 P&L 产生实质影响的方式。这让我想起我自己交易的那个频率——比如 DFA 这种公司，他们并不是显式地在交易 momentum，但当他们去买 value stock（价值股）的时候，他们会把 momentum 特别低的那些股票筛掉。他们不是把 momentum 作为一个 factor 显式地纳入，而是等那个 momentum 在另一个完全不同的时间窗口上出现一个负值之后才去买他们的 value stock。完全不同的 factor 组合，但思路相似——把一个理论上 orthogonal（正交）的 alpha 信号——不显式地去交易它，而是把它 incorporate 进你交易的方式里——给你正在做的事情加上一点 marginal edge（边际优势）、marginal improvement（边际改进）。我很喜欢这个概念。

**Jeff**：我想在这上面补一下。你这个例子我之前没听过，挺有意思。我听过一些更疯狂的故事——一些手动交易、swing 很大 size 的 trader，他们似乎知道自己在干什么，会说类似"在加密里，当 50 日 moving average 穿越某个东西的时候——它不是我的技术分析信号，但当那个事件发生的时候我就触发"。我没具体研究过那个，但它让我很想起你刚说的那种——等另一件事——你觉得它本身没什么了不起——触发，然后把它当作一个 conditional signal（条件信号）去切换你做事的方式。

---

## Chapter 6：DeFi 的失望与 Hyperliquid 的诞生（45:20 - 54:38）

**Corey**：太有意思了。我们提到的一件事——我们聊了一堆中心化交易所，但还没怎么聊 on-chain 策略、或者 DEX。你之前跟我提到，你最喜欢但已经停掉的一个 on-chain 策略是交易 RFQ。能不能讲讲那个策略是什么、为什么是你喜欢的、为什么它 work 得那么好、又为什么停掉了？

**Jeff**：这大概是半年前的事。当时我们正在扩张 DeFi，听说很多最好的机会开始转移到链上，中心化交易所交易也开始进入 diminishing returns（回报递减）、volume 偏低，所以我们就觉得"OK，多花点时间看 DeFi"。当时 RFQ 还有点 fad（流行）的味道，Croc Swap 的 Doug 最近写了几条有意思的 thread，我大致同意 Doug 的看法——它不是一个好的设计，它在试图把 TradFi 里 work 的东西硬搬到 DeFi，但没把它正确地搬过来。

给听众讲一下背景——RFQ 是 "request for quotation"（询价请求）的缩写。这个 idea 是好的——"让我们来试图过滤掉做市商讨厌的那种 toxic flow，让 retail 直接跟 maker 交互。retail 会进来说'我是 retail，给我一个 quote'，maker 给 retail 一个 quote，通常是 BBO（best bid offer，最优买卖报价）之内，至少在 retail 想要的那个 size 上，要比 retail 直接撞 order book 要好；然后 retail 拿到这个 quote，对 DeFi 来说就是一个 signed payload（签名报文）广播到某个 smart contract，由 contract 验证然后做一笔转账——把 retail 想买的东西从做市商那里转给他"——它就是 OTC，但围绕它建了一个协议。

听起来挺好，TradFi 里也经常这么搞，我相信 Jane Street 做了很多这类东西，我觉得挺好——你抓到 desirable 的 flow、给 retail 更大的 size、不被 HFT front-run，理论上是好的。但在 DeFi 里它显然是 dumb idea——你怎么证明你是 retail？大家都是 anonymous（匿名）、没有 KYC。我们做这件事的概念验证就是简单地 spin up 一个 Python 脚本，去问这些做市商要 quote，把他们给我们的 quote 记录下来。比如说 5 个 basis point 之外的 quote 有效期 60 秒、90 秒——大多数时候做市商对这件事是 fine 的、能 fill 掉，但他们 quote 的 size 比如说 100K 美元——我们就等价格动。加密非常 volatile，价格一动我们就直接广播这笔交易——"你能拿我怎样？"这看上去 Sharpe 超高。

而且你甚至可以做得更好——你不必等价格动了才触发，它本质上就是一个 free option（免费期权），而 option 还有 time value（时间价值）——你就字面上等到 option 快到期了再决定要不要交易，所以它比"等价格动"还要稳定地赚。我们就这么干了。我们不是第一个做这件事的，或者也许我们是，反正最后做市商反应过来，说"OK，我们不再 quote 你了，你在让我们亏钱，你显然不是 retail"——他们就给你超宽的 quote、根本不可点击。然后你只要换 account——找个新钱包再来一遍。

策略本身根本没什么问题。我对这件事唯一的一点"担忧"是：我们跑这个策略最大的价值是在向世界证明 RFQ 这种 microstructure 是 dumb 的，应该发生一种"智识上的资本再配置"——大家应该去做更 make sense 的东西。也许我们某种程度上做到了。我们现在的看法是"maker 持有 last look，而不是 retail 持有 last look"——我们停掉了这个策略。但这是一个演化。一旦你做这件事，RFQ 整套的 benefit 也就消失了——你可以在 Twitter thread 上看到那些讨论。这是个很难超越 central limit order book（中央限价订单簿）的问题，我也 refuse 再做。

我猜这是一个很好的例子，让我们看到 DeFi 这个空间有多不成熟——协议设计根本没想清楚。这正好接到下一个话题——我们决定"诶，也许我们自己才是搭一个真正服务于 retail 的平台、创造一个真正去中心化价格发现的平台的最佳人选"。

**Corey**：那我们就接着这个话题——因为这是我下一个想聊的——你最新的这个项目。你高频那一摊还在继续跑，但你把很多 intellectual horsepower（智力火力）都转到了 Hyperliquid 这个项目上。它到底是什么？你为什么要做这件事？

**Jeff**：我们做这个的原因是：在 DeFi 上交易的时候，我们其实很 perplexed（困惑）——即便是 2022 年中那段 DeFi winter（DeFi 寒冬），retail flow（零售单流）还是很多的，而他们在用绝对 horrendous（糟糕）的协议——他们付一堆 gas、因为 L1 太烂；他们用的协议设计也烂——比如 RFQ。这其实是某种 trust 的体现——大家真的想用这种东西，从数据里也能看出来需求摆在那儿。所以我们就开始探索这件事。我记不清 FTX 具体是什么时候——但我们的探索发生在 FTX 崩塌之前不久。FTX 一炸，叙事彻底变了——counterparty risk（对手方风险）、"not your keys, not your coins"——这些原本只是 meme 的东西，突然之间挂在了所有人的嘴边。这件事 solidify（强化）了我们的信念——这就是我们必须 build 的东西。

具体 build 什么这件事，我们其实 struggled with that a decent amount（纠结了不少时间）。我们想搞清楚人们到底想要什么、市场上哪些东西没有被服务到。有一大堆 Uniswap 的克隆、innovation（创新）、integration（集成）——aggregator（聚合器）、各种不同的 curve（曲线）、不同的公式、各种 adjustment（调整）让某种 AMM 形态能 work。我们 not strong believers in AMMs（不是 AMM 的强信徒）——我觉得这里面有大量 dumb liquidity 是被 "impermanent loss"（无常损失）这种 false misleading narrative（误导性叙事）所驱动的、或者由 yield farming 的残留所驱动的；所以我们对 AMM 本身就 not really strong believers。而且 even if that were the thing that the market was demanding（即便它真是市场所要的东西），已经有 so many people 在试着服务那个市场了——我们 build 一个 AMM 又能 add 什么？

所以我们转过头去看中心化交易所——人们想要什么？price discovery（价格发现）发生在哪儿？什么是 liquidity（流动性）？答案是：it's all in perps（全都在永续合约里）。perps 真的是一个绝妙的 innovation——我相信它最初是在 chat（早期讨论/白皮书）里被发明出来的、然后被加密圈推广开了。那么在去中心化的形态下做 perps 的有谁？basically no one（基本上没人）。dYdX 的 order book 是 centralized 的——he's the closest you can get（他们是你能找到的最接近的）——他们有 some fraction（一些小部分）。我们就 basically thought（基本上觉得）："why don't we build this（为什么我们不来 build 这个）？"

所以对 trader 的 pitch 是：你喜欢 Binance、你喜欢 Bybit、你喜欢某种中心化的东西，但你又不想被迫 trust——那就有 Hyperliquid 这个东西。最近以 closed Alpha 的形态刚刚上线了。它给你的体验是一样的——也许 liquidity 暂时还不在那儿，但是 fundamentally 没有什么 boring（无聊/底层差异）的不同——同样的 liquidity、紧的 spread、即时的 confirmation、Epsilon gas（gas 几乎为零，只用来防 DDoS）；链本身能轻松处理每秒数万订单也没问题；一切都是 transparent（透明）的，一切都 on chain（上链），一切都是一笔 transaction。这就是我们的 vision。

我们以 DeFi 作为起步目标，是因为做那种"educational pitch"（教育性的 pitch）真的很难——很多人都在试图教育别人"诶你其实不需要一个 custodian（托管方），通过 blockchain、smart contract 你可以 self-custody（自己托管）"——that is like a hard thing to sell（这是个很难卖的概念），也不是我们的 edge 所在。但今天就有这么一批人是想这么做的——他们就是你的 parking（目标人群）——你给他们展示："看，DeFi 上这一堆协议绝大多数都不 serious（不严肃），它们大多数只是 phones（手机）——or something（或者类似的东西）——是某种"它差不多能 work"的 band-aid solution（创可贴方案）、基于某种 local price（局部价格）——这种东西对 degen gambler（degen 赌徒）来说还行，但不适合那种想要真正 liquidity 的 serious trader（严肃交易者）——Hyperliquid 之所以 stand out（脱颖而出）就是因为它从一开始就是带着这种 mindset 设计的"。为了做到这件事，我们必须在技术上做了非常多的 innovation。

我们埋头做了 a good part of a quarter（一个季度的相当一部分时间）。一开始我们 really wanted to make it work through some smart contracts（真的想用 smart contract 来做）——我们有点被 dYdX 的那个模型说服，那种 "trustless（无需信任的）链下撮合 + trustless 链上 settlement"。但深入再想了一下之后，我们觉得这个其实有大缺陷——整个系统的去中心化程度 only as decentralized as its weakest component, as its most centralized component（只取决于它最弱、最中心化的那个组件）。所以我们 basically 觉得这是 not acceptable（不可接受）的、它没法达到我们想要的 vision 的 scale。所以倒推回去——OK，we need to be fully decentralized（我们必须完全去中心化）——那留给我们的选项就很少了——我们必须 build 自己的 blockchain。然后我们就 kind of just did it（差不多就这么干了）。我们的态度一直是 no-nonsense、不把任何东西视为 take it for granted（理所当然）。大家都说"建 L1 很难"，我们就说"OK，那就去找一个 consensus 协议——Tendermint，honestly 算不上 great（伟大），but it works（但它能 work），经过 battle-tested（实战检验）"——所以我们拿过来，在它之上 build——这就把我们带到了今天的位置。

---

## Chapter 7：L1 选型、AMM 批判与终极愿景（54:38 - 1:12:16）

**Corey**：可以多讲一点这一块吗？我知道选择建自己的 L1 是 Hyperliquid 跟其他 DEX 的关键差异化点，也是你方法论的一个 crucial component（关键组成）。先假设一下——有些听众完全不知道 L1 是什么——你先解释一下 L1 是什么，然后再讲一下为什么这个决策对你来说这么重要。

**Jeff**：L1 这整个叙事——围绕 Solana、Avalanche 等等的那些大笔投资——这就是所谓的 L1 principle / L1 故事。但其实很简单：L1 就是一条 blockchain（区块链）。它通常是跟基于 smart contract 的方案做对比——所谓 smart contract approach 是你拿另一个现成的 L1（不管是 Ethereum 还是 Solana），然后把你的交易所写成一个在那个 L1 上执行的 smart contract。L1 就是 L1，就是这么简单。

这件事之所以重要，是因为这里有一种很奇怪的激励错位在起作用——大家之所以想在 L1 上 build，是因为你能拿到 VC funding、把整个 token 圈起来、拿到那种背书和 PR，它被视为一种"更安全的 bet"。显然 L1 们也很想拉人去他们上面 build——因为一个通用 smart contract L1 上如果没人 build，它就一文不值——所以存在一种向"smart contract 默认方案"倾斜的偏见。但如果你看 Cosmos chain——它们都建在 Tendermint 之上——没人特别有动力去推它们，因为现在价值不会 accrue（回流）到 Atom（虽然他们好像开始想办法做了）。它本质上是一个 self-sovereign（自主权）的系统，记着这一点。

要在两者之间做评估的话，我个人的意见是——两条路我都试过——我觉得很难想象在一个 smart contract 平台之上做出一个"好"的交易所，尤其是做衍生品，尤其是想跑 order book。对这个 idea 的一个 validation 可能是：dYdX——它可能是 smart contract 这条路上的领跑者——在 5 年之后也在 pivot 去建自己的 blockchain。对他们来说可能是某种法律压力，我只能猜。他们当前跑的东西显然不是 decentralized 的，大家都知道这件事，他们想停的时候会把它 sunset 掉。但从我们的视角来看，L1 才是建好交易所的正确路径。

举个具体例子。如果你跑一个 smart contract 交易所，你就被 smart contract 协议的工作方式所约束。在 Ethereum 上，transaction 必须由 user action 触发。那么对一个永续交易所而言，有一个非常基础的操作——比如每 8 小时分发一次 funding，这是把永续价格推向 spot 价格的机制——如果你要在 L1 上跑一个 order book，比方说有 10 万个 outstanding position（未平仓持仓），你需要更新的 storage slot（存储槽）数量在 Ethereum 上根本塞不进一个 block。所以你必须围绕"谁来触发"这件事去设计协议——可能要做某种拍卖给被授权触发 funding 的特权角色，谁拿到信用、还得给他们一笔手续费因为他们付了 gas、它不是 atomic 的，会出现"funding 大约每 8 小时来一次但取决于参与人数也许会延迟 3 分钟"这种现象——你怎么围绕这个跑一个交易策略？这是一个超基础的操作、所有交易所都需要它，本该是个 trivial 的事——你直接把它 bake 进 consensus protocol——"OK，在生成新 block 的时候你可以执行任意代码，如果这个 block 跨过了从零点起算的 8 小时整数倍，那就触发这件事、做该做的事"——简单太多了。所以"跑一个交易所"这件事，其实比起"写一个简单的 smart contract"更接近于"建一个 L1"。

**Corey**：你刚刚聊的是 perps，我想稍微回到当前中心化交易所——抱歉，当前 DEX——所运行的传统玩法——也就是通过不同 fee tier（费率档位）的 liquidity pool（流动性池）。想提供流动性的人——比如要为 ETH/BTC 这对资产对提供流动性，他可以把 ETH 和 BTC 放进池子里——他可以选在 1bp、5bp、30bp、100bp（我记得上限是这个）这些费率档位上提供。但它们是非常具体的桶——我不能比如说在 15bp 这种水平上去提供流动性。这种模型跟 order book 模型非常不一样——你在自己做 HFT 那些年对 order book 是非常熟悉的。为什么你觉得你为 Hyperliquid 选择的 order book 模型，从本质上比当前 DEX 所用的这种 fee tier 结构要好？

**Jeff**：费率档这件事挺有意思——你看 AMM 也在慢慢向 order book 演化。DeFi 让人有点 frustrating 的地方就是它一直在 reinventing the wheel（重新发明轮子）——途中也许会有一些 innovation，但 fundamentally，liquidity pool（流动性池）这个模型既 ingenious（绝妙）又是 scam（骗局）。它的诞生纯粹是出于必要——你回到 2018 年或者 Uniswap 刚被搭起来的时候，做任何超过几个简单算术运算、超过每笔 transaction 做一两次 storage 更新的事情，在那时都是不现实的——用户对自己愿意付多少 gas 也有忍受上限。所以它生于计算上的约束。

他们某种程度上让它 work 起来了，办法基本上是把人骗去给池子提供 liquidity。"impermanent loss"（无常损失）这个营销手段简直是绝妙的一招——某种程度上 borderline unethical（接近不道德）。我不知道——这些都是聪明人，我难以相信他们不知道自己在做什么——但骗人说"嘿你把你的币放在这儿，你不是在交易、不是在挂 liquidity，你只是 deposit 到这样一个 yield 产品里，你可能会有一点 loss 但别担心它是 impermanent 的"——这是非常 questionable 的。但我觉得现在大家逐渐反应过来了。如果你只是把价格建模为随机游走——这件事上以前曾经有过大量争议，我不太懂为什么——作为一个 trader 你显然看得到，你去套利这些池子、赚一堆钱——现在是一个 super competitive 的 trade，但是个非常好的 trade。

那么提供这种 liquidity 的是谁？不是像 order book 里那样的专业做市商，而是一堆 retail——他们可能资金放进去之后字面上就 forgot they put it there（忘了自己把它放在那儿了），长期来说就是在 suffer 一个 negative EV（负的期望值）。他们在上面叠了一层 yield farming 来激励 liquidity，然后过段时间 yield farming 也 dry up（干涸）了、retail 又忘了自己的 liquidity 还在那儿。这不是一个可持续的模型。有人会说"啊 volume 不是挺高吗，看起来还 work"——但那是因为这种 ingenious 的营销 scheme。我预期长期来看 liquidity 是在下降趋势上的；当它真的 hit equilibrium（达到均衡）的时候，你会发现 liquidity 已经差到——fees pay for the adverse selection relative to the retail flow（手续费刚好对冲掉相对零售单流的逆选择）——做一下数学计算，那个 liquidity 水平是糟糕的。这就是这种 pool-based 东西不 work 的根本论点。

这条演化路径的下一步是 GMX 或者所有 GMX 的克隆——它们不用一个 constant curve（恒定曲线），而是用 oracle price（预言机价格），加上一堆 trick、加上 limit，让 oracle 价格在交易进来的时候相对准确。但即便如此，你也会看到一些挺有名的案例——人们在中心化交易所上操纵价格，然后在 GMX 上对着被操纵过的 oracle 价格做交易。这些都是 band-aid solution（创可贴方案）。

我觉得技术终于到位了——在 L1 共识或者这个大方向的研究上，你不必再做这些 trade-off——你可以 have your cake and eat it（鱼与熊掌兼得），既去中心化又跑 order book。从经验上看，这是目前人们发现的、唯一能够 encourage real price discovery（鼓励真正价格发现）、形成真正市场的方式。

**Corey**：拥有自己 L1 的一个潜在问题是：需要把钱从某个法币 on-ramp 或者另一条链 bridge（跨链）上来、又 bridge 出去——这本身是有速度上限的，可能对价格发现构成风险，因为资金进出本身就被 bridging 这一组件的速度所限。你怎么看？这是经营自己 L1 的潜在风险，还是说这其实不是个 issue？

**Jeff**：在加密里 in general 这件事是一个 issue，甚至不仅仅在 DeFi 里——即便你是在中心化交易所交易，当你做 arb 的时候，你的提现和充值都发生在链上——所以如果链上 congested（拥堵），你也会遇到这个问题。但我们一开始的目标是 perps，因为这里就是 80/20——几乎所有的 volume 都在 perps 上。perps 的好处是你还可以再做一次 80/20——你可以 just margin them with USDC and call it a day（直接用 USDC 做保证金，call it a day）；之后要再多加几个 stable 来分散稳定币风险也不难。by and large（大体上），人们对这个模型是非常 willing 接受的——"OK，我把我的 USDC 充到这个 bridge / chain / contract / whatever 里去，让我能够对一大批加密资产表达观点"——这件事是挺 cool 的。所以在 high volatility（高波动）、price discovery（价格发现）发生的时候——只要你有 collateral（保证金），你就可以表达观点。在这种意义上，"spot arb"（现货套利）是个 statistical thing（统计性质的事情）——你只是在采 funding rate、采那个介于 spot 和 perp 之间的 profitable spread——做这个 trade 你并不需要 move the spot or the USDC around（把现货或 USDC 挪来挪去），at least the perp leg you can do on Hyperliquid（至少 perp 这一腿你可以在 Hyperliquid 上做）。

话虽如此，bridging 这件事 in general 是一个 interesting 的关切，我觉得最近有很多有意思的 omni-chain（全链）技术涌现出来。我们已经集成了一些，并且一直在寻找更多。我们很乐意支持那些在 frontier（前沿）上 push 的人。我们自己盘子已经够满，所以暂时不会自己去做 multi-chain innovation 这件事。但 ultimately（最终）目标——这其实是一个技术限制，正以很多方式被解决——ultimately 目标是：你的资产在任何 source chain（来源链）上，你都可以基本上把它发到这个 trustless bridge / 去中心化 bridge 协议，它就能在 Hyperliquid 上作为 collateral 使用。

**Corey**：即便是写自己的 custom L1，我的预期是你跑的速度仍然会比大多数主要的加密中心化交易所、以及传统金融交易所要慢几个数量级。你觉得越快总是越好吗，还是这个 benefit（收益）是有上限的？你能用一种"order book 速度还是比 Binance 慢几个数量级"的方式跑出一个 99.9% 接近的体验吗？

**Jeff**：今天如果你从 UI、或者从 Python SDK、或者直接从 raw API 用 Hyperliquid，你看到的延迟可能是 100 毫秒、可能是 300 毫秒——它不是完全 deterministic（确定性的），因为 block 的生成有点抖动。你可能会说"这太糟了，比 Binance 的下单延迟差 10 倍"。但延迟这件事不是这么 work 的——它不像 fees（手续费）那样是线性关系，certainly for a user（对一个用户来说，肯定不是）——尤其是 retail——而 retail 是你必须首先 cater（迎合）的最重要细分——人类的 reaction（反应能力）分辨不出 100 毫秒和 10 秒之间的差别，就算分辨得出他们也不在乎。他们只是想要一种"immediate"（即时）的感觉。在 100 毫秒 vs 10 毫秒之间，价格几乎不会怎么动，from all intents and purposes（从所有意图和目的来看）就是零。所以"block time 造成的延迟"这件事基本上是被一个 custom L1 解决了的问题。如果你看 Ethereum 或其他 blockchain——超过 10 秒，那对用户体验来说是巨大的打击，价格在 10 秒内能动很多——所以在这件事上你能看到 diminishing returns（收益递减）出现在哪里。

至于 order book 速度本身，你真正在乎的是 TPS（transactions per second，每秒交易数），对一个 DEX 来说就是每秒能下多少 order、撤多少 cancel 这一类。是的，一个去中心化交易所跟 Binance 之间在这件事上会有一个数量级的差异。但我觉得这件事也不 matter——计算机本来就在指数级地变好。即便现在，它们也已经够好了。我不知道 Binance 撮合引擎的确切数字，假设它每秒能做 100 万笔；再假设我们写出来的 L1 性能很好，能每秒 10 万笔。差 10 倍，但这件事其实不能这样比——你可以非常容易地设计一个每秒在 10 万笔封顶的协议，这就是一个 great protocol，足以为已上线的资产做价格发现。在疯狂波动的尖峰，也许 reorder（重排）上链时会延迟几个 block、十个 block，但这种事情在中心化交易所上也照样发生。是的，差一个数量级，但它是发生在"差一个数量级也不会带来数量级 cost"的那个方向上。

而如果你去看那些非-L1 chain，它们可能每秒只能做 10 笔——10 笔和 10 万笔之间的差距才是真正巨大的问题。在这件事上有些人有不同的看法——这不光是一个 TPS 问题，它也是个工程问题。dYdX 很看重 off-chain order book（链下订单簿）的 idea——他们 V4 的计划是让 validator 跑 book，只把 settlement（结算）放在链上。理论上你可以拿到一个数量级的 TPS boost（提升），但你放弃的代价是相当大的——增加了 MEV（Miner Extractable Value，矿工可提取价值）的机会，并且"truth source 到底是什么"变得 ambiguous——order book 在我心目中是 state 的一部分，把它放在链下、然后还要去 reason about 它，是有点难的。我觉得你在这里、那里接受几个数量级的 hit，但你最后建出来的东西鲁棒得多、有韧性得多、得到的透明度也好得多——我觉得 far outweighs the cost（远远超过代价）。

我还要补充一下，我们对 consensus 上的最新研究看了很多——因为我们预期 ultimately（最终）它会成为 limiting factor，相关研究里有不少 cool 的东西。Tendermint 已经挺老了——这个 idea 我相信至少 10 年了——我不知道这个 idea 的真正诞生时间，但至少 10 年——从那以后人们对这个问题想得非常多。唯一的问题是现代 consensus 协议还没 production ready（达到生产可用）。所以我们目前用 Tendermint，但其他一切都是从零建——不依赖 Cosmos SDK，用 Rust 写得非常 performant（高性能）。我们做过研究，并会持续保持关注，对我们来说要把 Tendermint 换成我们认为 production ready 且更好的 consensus 协议非常容易。等到那一天，我们预期至少能拿到 10 倍提升。我们对技术栈、对我们在 build 的东西相当乐观，proof of concept 摆在那里，benchmark 看上去不错。如果我们不觉得这个平台能撑得起这个交易所，我们也不会去做营销和 user access push。

**Corey**：Jeff，我们快到尾声了。听过我的播客很久的听众会知道——我每一季都会完全换 cover art（封面艺术）。这一季的 cover art 灵感来自塔罗牌，我让每一位嘉宾挑一张对他们有触动的牌。你挑了 Chariot（战车），所以这就会是你这一期的 cover art 设计——你还没看到，但很快就会出来。最后一个问题——你为什么挑这张牌？

**Jeff**：它有 positive version（正向版本），也有 negative version（负向版本）——control（控制）、willpower（意志力）、success（成功）、action（行动）、determination（决心）——这些都是非常正向的东西。我觉得它非常贴合我们做事的方式，也是把我们跟这个领域里很多项目、团队区分开的地方——我们瞄准的是某种 pretty unreasonable（看似不合理）的事——是的，大多数人会说"你能用完全去中心化的方式 build 出一个 Binance、不做任何牺牲吗？the party say maybe in five years or something（保守派说也许 5 年之后才能）"。但我们 don't make assumptions（不做这些假设），我们 push ourselves（push 自己）、从 first principles（第一性原理）做 research、把东西 ship out（发布出去）——所以这就是 willpower、action、determination——这就是我们做事的方式。

而对于 trading 来说也是——it's part of the game for trading（这就是 trading 这个游戏的一部分）——you got to like winning just as much as you want to make money（你必须像想 make money 那样去想 winning）；如果你只有这两项中的一项，you're not going to succeed in trading（你在 trading 里不会成功）。而 now that we're building something bigger（现在我们在 build 一件更大的事），这一点 even more important（更加重要）——we have this vision（我们有这个 vision），it's like people need this thing（人们需要这个东西），and nobody's building it（而没有人在 build 这个东西）——and so it's partly because it's just really hard to build（一部分原因是它就是真的非常难 build）。我们的团队 is like the Chariot（就像 Chariot 这张牌）——we're just gonna go do it（我们就是要去把它做出来）。

**Corey**：我很喜欢这个回答。Jeff，这真的太 fantastic 了，非常感谢你的时间，祝 Hyperliquid 一切顺利。

**Jeff**：谢谢你，Corey，跟你聊得很开心，感谢。






