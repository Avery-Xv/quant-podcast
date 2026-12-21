# Flirting with Models — Richard Falk-Wallace – Risk Models for the Front Office with Arcana (S8E1)

**Source**: https://www.youtube.com/watch?v=mfut6-Ak_o4  
**Speakers**: Corey Hoffstein（主持） × Richard Falk-Wallace（嘉宾）  
**Caption source**: YouTube English original captions  
**Last timestamp**: 67:22  
**Chunks**: 131 (~30s each)  
**Total words**: 12,717 (whitespace-separated, including turn markers)

> Automatic captions may mishear names and technical terms. Use the timestamps to check the recording.

---

## [0:00]

All right, Richard, are you ready to go? >> Yes. >> All right. Three, two, one, let's jam. Hello and welcome everyone. I'm Corey Hoffstein and this is Flirting with Models, the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy. >> Corey Hoffstein is the co-founder and chief investment officer of New Found Research. Due to industry regulations, he will not discuss any of New Found Research's funds on this podcast. All

## [0:31]

opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of New Found Research. This podcast is for informational purposes only and should not be relied upon as a basis for investment decisions. Clients of New Found Research may maintain positions in securities discussed in this podcast. For more information, visit thinknewfound.com. >> In this episode, I speak with Richard Falkwallis, founder of Arcana. Richard began his career in restructuring at JP Morgan and

## [1:01]

distressed credit at Silver Point before moving to equities, covering natural resources at Viking and later as a portfolio manager at Citadel. In the seat, he noticed a gap. Factor risk models had been built for the back office, and as Richard put it to me, the risk tooling doesn't work for the PMs. Arcana is his answer. We discussed the convergence of quant and discretionary investing and why the portfolio construction lessons quants learned long ago are finally landing on the fundamental PM's desk. Richard

## [1:32]

explains how a PM can get a factor bet right and still drag down his book sharp ratio and what breaking a track record into sizing, selection, and timing reveals about skill. We close by exploring the second order effects, crowding when everyone neutralizes the same factors, fleeting themes like AI power demand, and when more information starts to make investors worse. Please enjoy my conversation with Richard Falkwallis. Richard, welcome the podcast. Thank you

## [2:03]

for joining me today. This will be a fun episode, a little bit of a discussion more about the practical implications of factor-based analysis for PMs who aren't necessarily always coming from a quant background. So this will be new territory for the podcast, but I think it'll be extremely enjoyable for listeners both quantitative and not. So thank you for bringing your expertise. >> Definitely. Excited to be here. >> You got started in restructuring and distressed credit before you moved your way over to equities.

## [2:33]

How did that early training in your career shape the way you think about breaking down an equity portfolio? >> Distressed credit kind of gets you focused on what I describe as everything besides the sort of core business aspects of an entity, of a stock, of an idea. Obviously those are always important. That never becomes less important in the investing process, but it does make you think about stocks as structural entities, as it's a capital structure and where do you sit in the capital structure. And there's all these sort of

## [3:04]

components of the investing process that are not to do with revenue and margin, and it kind of gets you focused that way. The other thing is that it's a whole world of rules and tradeoffs and like the bankruptcy code which all of distressed and credit is kind of against the backdrop of. Gets you thinking about everything in terms of these sort of complex rule sets, how your thesis fits through it, navigating those tradeoffs. So I think it was unintentionally but a sort of great preview for some of the things that come in factor thinking. >> As you did eventually sit in that equity

## [3:35]

PM seat and maybe you can talk a little bit about where and that experience, but I'm curious, what did you see that was missing from the risk tooling that you had at your fingertips that convinced you that there was a business opportunity in fixing it? >> In terms of the system, you know, that has existed historically is there've kind of been a system where a handful of multi-managers had built big systems. They were all kind of trending in the same direction, and then a bunch

## [4:05]

of smaller firms had built things that had the same aspiration, but maybe less resource to kind of go build it. So there was a whole kind of collection of artisanal in-house built tools that were sort of pointed in the same direction for a large number, but not a huge number of firms. And then there's a way wider universe of firms that had built nothing, but were tightly connected to that universe of people. People who got on the phone with those investors, who talked with them, who were sort of having conversations about always the fundamental research aspects of stock

## [4:36]

picking, but then having this overlay in those conversations with other people who are saying, "Well, that's true, but it kind of hits you on momentum when you're talking about a stock," translating a different world of language entirely to that fundamental investor. In the biggest places, nobody was building a client-oriented toolkit. The real experience that you have at those firms, and no knock, and this is true for all of the big ones, there are teams of brilliant people building tools, but the client base is also not the end user in a lot of those cases in some ways.

## [5:07]

The client is an institutional imperative, which is a great and valuable institutional imperative, but there's just an aspect of tool usability, detail, sort of accomplishing the purpose of these tools, which we'll get into, I'm sure, in more detail, that isn't being serviced. If it's sort of something built internally, just the nature of building something internally, the end user in our case is our client on both sides, whether it's the risk officer, the portfolio manager, the CIO office, traders, we respond to those needs that are individual. Each one is a

## [5:39]

client. So there's a slight difference in that. So all of those pieces added up, there's a big thing here. It's being done in a sort of ad hoc manner, and there's this wide ocean of people who want to be smarter on this that are not capable of having excellence in tools there. It's all set against the backdrop of a secular trend of: doing fundamental research will always be a cornerstone, whether it's done by partially by AI or systems, or we'll talk about all those elements. But having views on the fundamental stocks, of course, is always going to be a part of the stock picking

## [6:10]

and investment process for any manager. But the other side of the book, the sort of everything besides the business aspect, meaning being analytical about performance decomposition, risk, portfolio construction, hedging, building portfolios that don't have a huge amount of ex-ante correlation just built into them. All of that, there's a secular trend pushing where that kind of element is table stakes at this point as opposed to sort of a nice to have. But there's a secular trend to all of that, the sort of productionization, making

## [6:41]

all of that nice to use and scale and in a way that you have this baseline ability to have that at any firm. >> All right, Richard, let's set the table for the rest of the conversation. What is Arcana? What problem are you trying to solve and what insights does it provide to a manager who uses it? >> Arcana is a portfolio intelligence technology layer that operates either an individual portfolio manager at a firm-wide level, or an individual risk manager, that lets you kind of

## [7:13]

synthesize and connect the dots between risk, portfolio construction, performance decomposition, even investment process in the sense of conviction scores, price targets, and pull those into risk and portfolio construction. The key elements that I mean by that, on like risk, are: ex-ante volatility, share of that volatility and idiosyncratic versus factor type bets, each factor and their exposures, double clicking, drilling down into those, being able to group by and aggregate those either via tags or categories, and

## [7:43]

be able to do that in a regular kind of manner or in a on the fly manner, such as category one of risk and exposure. The second topic is portfolio construction iteration around that, so like what-if analysis, optimization, hedging ideas, things there. You can either keep that pretty high level of, "Hey, help me portfolio construct in a way that's a tighter portfolio," or avoid a certain kind of level of factor exposure. Or, you can go all way down into various versions of mean variance and using my price targets, conviction scores and trying to get things there, or hedging ideas often is like a line by

## [8:16]

line pro forma analysis of like, hey, I don't want to go into this whole theoretically perfect optimization, but I want to kind of look at individual either stocks or baskets and their pro forma impact flowing through a full covariance matrix and things like that. Or the third topic is performance decomposition both through the lens of a risk model and then under the hood, things like hit rates, signing selection, earnings versus ex earnings, earnings versus multiple, timing analysis, trade history, even on the risk rabbit hole, things like accrued versus bought momentum and honestly at this point hundreds more of ways to kind

## [8:46]

of slice and dice and drill and then they intersect with that categorization, tagging and the ability to kind of manipulate that. All of those tools are available and again, there's a powerful platform, there's an Excel plugin, reporting on the back of that. Everything is API accessible, push and pull, MCPs, iPhone app and so that you have all those different modes of access of having a system in place, again, either at an individual user level or at a firm wide level across risk, portfolio, managers, CIOs, traders, investor relations, that

## [9:18]

full kind of stack of risk, portfolio construction, performance and investment process. >> Let's stick with that secular trend for a moment because it's not just the trend towards table stakes, but I would argue it's pushing from the risk office up to the PM's desk. I'm curious from your perspective, what do you think has changed or revolved in the industry that has moved all that analysis upstream? >> Definitely. I think a few things have happened. One is the simple sort of scoreboard fact, which is the pods won

## [9:51]

or have been winning in terms of realized performance. I think in an earlier era, there was a and still is a very strong strain of the Warren Buffett, what is all of this statistical nonsense you speak of? Just pick good stocks, be concentrated, be right. That's the the school of investment thinking I started in and I think lot of people who care about doing this job well started in. I think increasingly just one basic fact is that the multi-managers showed incredible risk adjusted returns for a long period of time. Whereas there were

## [10:22]

all these questions, you sort of need to prove that out across the industry. So I think that's one big fact is the sort of argument from scoreboard. The other thing is that more maybe fundamentally factor vol has continued to secularly increase for a long period of time. There's a lot of reasons for that. You could attribute it to partially rise of passive. You could attribute it to concentration is a big element. You could also attribute it to in the more really recent period concentration in themes among the more concentrated per stocks. You know, in the way factors and markets are

## [10:54]

constructed, all of that concentration creates volatility and correlation in elements that are predictable. And the third element to mention is just that alpha also is becoming less abundant to some extent. I think the classic tiger cub model in equity long short is that as an output to the end receiver of that investment product, you'll receive some either return of the market with half the vol or your return twice or maybe one and a half times the market return with the same vol.

## [11:24]

That was a product that existed in an earlier era. That outcome, while it can happen in isolated cases, doesn't happen at scale today in the way that it might have in a previous year. Not that it was ever easy, but just to say relatively easier than it is today, these products and the sort of utility curve of how attractive that is is a function partly of how alpha rich the market is. And so the market has become less abundant in alpha and therefore you need to be more ticked and tied on the fundamentals, on

## [11:54]

the not giving leaking alpha or not leaking sharp ratio to obvious dumb mistakes kind of thing. And so any sports analogy applies here. As players get better, you can't make dumb mistakes. Same exact theme. So I think all those three things play out together. >> One of the ways of potentially interpreting this trend is that you have historically purely fundamental investors that are starting to adopt quantitative techniques as a means of sharpening their skill. If you rewind the clock maybe 20 25

## [12:24]

years ago, there's this view that quant was traditionally about breadth and fundamental was about depth. One of the converse trends that's happening here is you're starting to see quants maybe get a little deeper with the advent of alternative data and AI. Curious how you think about the division of labor between quants and fundamental going forward as we're seeing this increasingly brackish water. >> Yeah, I think there are almost two different directions of travel on this whole

## [12:55]

debate or topic, which is one is just how do you realize the benefits of portfolio construction and breadth at some level versus deep insight? And I think the most basic point in all portfolio construction theory obviously is that diversification is the only free lunch. Now, obviously you can't diversify into compounding correlated or concentrated bets in the sense of a factor exposure. And so that's where so much of the discipline comes in and realizing true

## [13:26]

breadth basically. But what the multi-managers pioneered, but now basically every asset manager, allocator is achieving in various ways with the whole rise of SMAs as a financial technology in a way to achieve kind of the same diversification. Asset managers are doing the same thing. The rise of SMA is is happening across the board. But regardless, it's that what you're translating is: the individual portfolio manager or stock picker might not have that ability to gain the same breadth that is useful at the portfolio

## [13:57]

construction level, but you can create that by having many different portfolio managers and managing individually, and their aggregate risk, across many different elements to achieve the kind of breadth. In some ways, while you manage the factors and you manage the diversification, you've kind of found fundamental managers who've have that quant level of portfolio construction expertise. That's kind of the general trend that's been kind of happening in terms of the portfolio construction benefits. The other aspect is the increasing overlap of fundamental

## [14:28]

research types and what they actually are investing on. Historically, most quant and this isn't there's obviously exceptions abound through history, but in most cases the quantitative method of investing is a lot about classic obviously price volume, but a lot of what you could think of it as is kind of front running the trading desk of a fundamental firm as opposed to front running necessarily the fundamental insight of a fundamental investing firm. Now as you add alternative data, that starts

## [15:00]

to bleed into front running the fundamental data point and mapping it to its relevance to that process. Way oversimplifying obviously an entire industry, but just to kind of give a simple framework, if V1 is front running the trader, V2 is maybe front running the sort of fundamental incremental data point at the fundamental investor level. I do think what's happening with AI is you are beginning to front run the investment analysis, the sort of more qualitative insight that a fundamental investor might have. And so quant just

## [15:31]

kind of secularly steps up the stack of front running the fundamental investor in one way of thinking about it. But by the way, by the same token, the fundamental world is getting smarter on portfolio construction and is kind of stepping backwards into being less front run by the quant world. And AI and all of what that enables because it on the quant side obviously as we talked about enables them to front run sort of the qualitative insight pieces, but on the fundamental side coupled with great

## [16:02]

portfolio construction and the insights of quant portfolio portfolio insight does let you increase the breadth both at the individual PM level, potentially creating agents and analyst agents that have really scale breadth. And they might have some advantages too. The fundamental side has some advantages in this because they do that job. To the extent you're at some level front running a fundamental process and always have been, if you can work backwards, there's some advantages too. And obviously most of the dollars allocated in the world is generated by fundamentals. So there's kind of

## [16:32]

advantages from both sides that kind of pressing in on each other and that will only continue. >> What portfolio construction lessons do you think quants have learned historically that fundamental investors have been slowest to adopt? >> Look, the number one thing is leaking sources of knowable correlation. Correlation is always the inverse of diversification or it's fundamentally equivalent to concentration. It's a mathematical fact that the more

## [17:04]

correlation you allow in your book, the more you will drag your sharp ratio, except in very rare moments of all the correlations going in your favor. But in general, that's the fact. And so as you allow sources of forward-looking correlation ex-ante into your portfolio which factors model very capably, not that there aren't thematics and nuances under the hood that can even further dial in modeling of ex-ante correlation. But regardless of how detailed you go into the factor domain, they're modeling

## [17:36]

forward correlation and the big picture thing that portfolio manager, even a portfolio manager is pretty well educated on the factor world doesn't feel as they invest. It's just if I have this massive beta net length or if I have this momentum exposure, while it's true that you got there by fundamental research, it's going to be correlated to the extent of those factor exposures. And just sort of internalizing that and managing the portfolio around that is the number

## [18:07]

one thing that people don't do that the quant world just does by construction. They just start with that premise. >> One of the interesting insights you shared on our pre-call, I thought was maybe what might be a counterintuitive lesson, which is that a fundamental PM who is able to factor time or get factor bets correct can actually still end up hurting the sharp ratio of their book. And I was hoping you might talk about that idea because I do think it's a counterintuitive one. >> Definitely. I think it is an area where

## [18:39]

people it's related to the last point that you can sort of make positive P&L and still hurt yourself on net in a lot of different ways. But yet the fact is that even the factors that are considered sort of positive return or quote unquote good factors are by the sort of phrase that people sometimes use in this world like positive return low sharp factors. Crowding is one of the most classic of those, although the magnitude is much lower than the standard factors at scale. But when you say like all of them have relatively low

## [19:10]

sharp. So like I mean a good example is the market factor. The market factor is a secularly positively performing factor. We used to do it to make it really really simple example. And yet, the more long you are the market factor if you're dealing with a fundamental investment process that has even reasonable amounts of alpha and you're doing excellent portfolio construction with some degree of breadth is going to be a better sharp ratio than... I mean, there are thousands of portfolio managers who have a better sharp ratio, if isolated correctly, than

## [19:41]

the market. And so, to the extent that you have more market exposure which is, I'm just using the market factor as the most basic factor that we all kind of agree has a positive return over the long term, sort of the best factor at some level that is going to just secularly drag your sharp ratio towards the market sharp ratio, which is 0.6 to 0.8. And there are plenty of portfolio managers in the one to two over the long term kind of range when they're market neutral and isolated correctly. And so to the extent you're infecting, so to speak, that residual sharp ratio with

## [20:12]

factor exposure, whether it's the market or again all the same topics on momentum and growth and whatever it is, almost proportionately you're just dragging that sharp ratio towards the market Sharpe in the best case basically. And in reality, many factors don't have nearly as attractive a Sharpe ratio in the long term as the market. Half of the factors are net detractors over time. Half of the non-market factors are detractors over time. And so that's exactly right that you can just sort of hurt yourself even if you get

## [20:42]

the factor call. Right. It's going to drag your Sharpe over the medium term. >> We alluded to earlier sort of the rise of the pod shop or the multi-manager platform model over the last decade and I think there's some interesting lessons to be gleaned from the design there for even independently managed fundamental managers. One of the things we see in those platforms is they put a set of guard rails around their PMs, either things from beta neutrality constraints to limits on idiosyncratic share of variance.

## [21:15]

From your perspective, which of those constraints do you think does the most to improve a PM's outcomes? >> The biggest drag on Sharpe ratio from a factor standpoint is typically beta and momentum. Although in general a portfolio that's performing well is going to be long momentum in an accrued sense at a minimum. It probably realistically in many cases has some bought momentum, which is one of those nuances like of the momentum exposure you have in your book, how much did you accrue passively just by virtue of P&L

## [21:46]

and holding positions that made money as compared to purchasing it. But generally portfolios that perform well on average will have both to some extent. Beta factor is a much more mixed exposure. Obviously it drives a large amount of volatility across the board, industry factors and all those kind of pieces. But again often those are kind of calls and they have a fundamental aspect to them. From a process standpoint at a firm level, often the cleanest is sort of an idio limit, you know, some number. People can vary whether it's

## [22:16]

70, 80 or 90 either by required limit or by sort of institutional practice or push but that are kind of class that are concentration limits on video, individual factor variance contributions. Each one of them has its value and purpose. The more you load up the requirement set to be too extreme, the more, you know, you just add sort of complexity to the portfolio construction process as you have to make those trade-offs constantly. So the cleanest is often

## [22:46]

like a predictive meaning ex-ante beta number in the portfolio that you manage to a band within and an idio share of variance number, maybe a single individual factor kind of limit as well. Those are kind of the cleanest to implement and then you can go down a rabbit hole if you want to. >> How does this type of thinking or maybe this framework translate when we start talking about long only benchmark relative managers? These are going to be managers that are structurally forced to carry factor risk, whether it's that market beta we talked about before or in

## [23:19]

a concentrated market like today, a lot of those managers are being forced to carry size risk in a large cap book. How does this type of thinking translate and help them sharpen their portfolio construction? >> What's interesting about it is that in many cases the largest long only's benchmark relative are actually in some ways as adopted on this sort of framework of thinking as the market neutral. And the firm that's actually figuring out these frameworks the most

## [23:49]

is that Tiger Cub style or the concentrated long biased hedge fund are kind of figuring out what they think about portfolio construction in general and how to adapt and think about these frameworks. The long only investor often is fundamentally in some ways like a market neutral against the benchmark. They might not always think of themselves that way and there are all kinds of institutional reasons that thinking in pure benchmark relative terms are not how those firms are programmed to think. If you have a 7%

## [24:20]

Nvidia position, even if that is the benchmark equivalent position, often that requires an enormous amount of institutional lift, convincing debate when in fact on a benchmark relative standpoint, that's a zero position, obviously. But practically, that's not always the case and probably most often is not the case that you sit there and say, I'm long 7% Nvidia, that's a zero. That's a neutral position. That's intuitive to anybody who thinks in tracking error and risk math. Even those firms know that. That's

## [24:50]

not like some secret, but it's functionally and institutionally owning a 7% Nvidia position is going to in many, many cases require like a big IC meeting and a big debate and a big question and a big research. There's a lot of burden to that. That's a fact of those places, but that said, increasingly as portfolio managers sort of manage themselves against that benchmark, they're realizing the world is really in long-only active space. There's a lot of focus on information ratio, on tracking

## [25:21]

error. And so they don't roll up into it historically through the lens of factors and see that, but they have been pretty adopted on the concepts of tracking error and information ratio or performance relative to the benchmark and tracking error. And that kind of backs you into that same topic. And so as we see particularly arise of a group of portfolio managers in the long-only space who are very close to that world of equity long-short, for example, let's say, okay, I want to be elite at what I'm doing in this job. If you're already focused on benchmark relative

## [25:52]

performance and tracking error, you're really a half step from being really analytical about the factors in the same basic way that a market neutral is. And we see that play out. That isn't sort of theoretical. There's tons of portfolio managers in the long-only space who are as in the weeds on all this stuff as some of the top market neutrals that I've seen. And you see a wider variance in that group of investors than there is in you know, every market neutral. There's a lot of people who are very dialed into this stuff. Long-only, it's a wide range. There are people who are very dialed in and people who are less so.

## [26:22]

That's kind of how it plays out there. In a benchmark relative sense, you don't really have to have any major factor exposures. Where you might be forced in a different positions are if you want to be more concentrated, meaning you have the benchmark as 500 names or even 2000 names or 10,000 names and your job is not to have 10,000 stocks on the book and so you end up just by virtue of concentration and perhaps liquidity limits. Any liquidity limit in a big benchmark is often going to push you towards a little bit of structural size that maybe is more nuanced than the version you

## [26:53]

mentioned. But, just to throw that out there, there are these kind of things that get forced on you when you have huge benchmarks and constraints of various kinds. But at the first order at least, you don't really need to take on huge factor exposures if you're thinking in benchmark relative terms. And so you're just trying to be analytical at the level of the benchmark relative standpoint, focus on tracking error and benchmark relative performance and that naturally leads you into again, same topic as before, sources of correlation. Why am I going to beat or miss this benchmark? Partially it's my individual

## [27:24]

stock selection and partially it's my factor selection. And in a lot of cases, if you're not paying attention to that, you can end up with huge factor exposures. One final point to make is if you're building a market neutral portfolio, I remember doing this, you know, long ago when I was thinking about being in a more market neutral world. I've come from the tiger cub world of equity long short and then moved into the market neutral world and I remember doing a very simple analysis that just looked at my like whole coverage universe and randomly allocated stocks.

## [27:55]

And that produces a book that is basically capable of living in a market neutral world. You could vary by sector and coverage, but if you just sort of randomly allocate ones and zeros and run that a few different times, you're going to basically get to a book that is reasonably high idio because again, you're kind of randomly allocating. That's the point where your book blows up in terms of idio or factor, you know, all those numbers is when you have a bias, a tendency, a concept embedded in your stock selection that isn't random. That said, it's easier in that market neutral if you kind of are picking stock

## [28:26]

stock by stock within a pretty defined coverage universe, it's actually pretty easy to get to a book if you don't have some structural bias. And the problem is often those biases are correlated with themes you like. And so then you got to sort of cut the baby in half and cut your book into a level that eliminates the theme you like. And of course that's just a gift to the gods of like the thesis might be wrong obviously, right? That's why all this structure is built there. But in long only it's harder actually like it's easier to end up out of whack. Some of those large benchmarks versus portfolio size dynamics, some liquidity

## [28:58]

limits, some just sort of sensitivity to that kind of numbers that often benchmarks have relatively low factor exposures because they're so diversified. So it can actually be pretty easy to get out of whack, a little bit easier to get out of whack. And therefore you end up with you know half or two thirds of your benchmark relative performance being driven by those factors unless you either carefully control it. And then again you have to have a little bit of that view on factor performances. You have to sort of take a kind of macro ask view on which factors do I want to be long relative to

## [29:29]

that even benchmark and am I comfortable with those? So it spins into its whole kind of universe but that's the high level. >> I want to stick with the idea of biases here but in a different framework. One of the other benefits that Arcana can provide to a PM is looking at their track record and breaking down their track record into sizing decisions, selection decisions, trade timing decisions. Curious when you look at across managers and you start looking at those sort of attributes,

## [30:00]

what patterns do you see show up most often? >> There are a few that are pretty universal. Sizing versus selection skill is one that's pretty consistent where it's often the case that people don't demonstrate persistent sizing skill. Even if they have the outcome of a sizing skill over a period of time it's often extremely volatile on the way there to the point of what drags sharp ratio. Often it's pretty clear to see the

## [30:30]

selection return having a lot more stability than the sizing return. Obviously that can be dependent a little bit in the weeds on how you calculated, but it's not really that sensitive to it. Fundamentally it's the case that in just absolute performance return, it's as likely as not that you lost money as you made money on sizing. And then in almost all cases it's a sharp ratio drag. Not to say that every period you could have a period where you had a huge return on a large position or a set of large positions that it can work out. But in the vast majority of cases it's a

## [31:02]

drag on your kind of sharp ratio. More often than not it's almost a drag on performance or about a coin flip. That's kind of the fact on sizing or selection is a really common one. Other ones that come up are consistency in earnings versus ex earnings P&L and even patterns underneath that. Earnings versus ex earnings what I mean is do you make money on the day of the stocks reported earnings? Simple kind of question like are you good at trading around your earnings? What's your hit rate on earnings? Often it's the case that somebody will consistently make money on the way into

## [31:34]

earnings and lose money on the way out or they'll have a tendency to make money after earnings but kind of bleed on the way in or somebody will always lose money on earnings. The pattern we find is the consistency within a portfolio manager over time. Often people's types of investment approach leads to that kind of consistency. That's often the case there. I think the meta to all of these performance analyses that you find is often the easiest way to improve performance is to just isolate those things that you're consistently bad at is actually a way because the sort of being good at something in investing is

## [32:05]

kind of the magic. Like that's the hard part. That's the secret sauce. There's no technology or tools that are just going to give you that. That's like where the human judgment lives in a way. But along with that good, that sort of magic that if someone is having some success is there, is often a lot of that, a lot of just sort of dumb mistakes. Again, the easiest way to improve performance across the board is often just cut the things that you're bad at or try to find ways that remove elements that you're bad at without

## [32:35]

hurting too much of the things you're good at. That's often the easiest of gimme in this. It's probably true again. I feel like we're making sports analogies here, or I am, but it's often the easiest way to just sort of improve is keep the thing that you're good at, the magic that's there that's hard to define how you get there in some ways, and then cut the pieces that you're kind of persistently losing money at. Another consistent pattern is often that this is kind of like a pod-supporting philosophy, but it's like the earnings hit rate often ends up being consistent with your overall hit rate, not every

## [33:06]

time, but a lot of cases the earnings hit rate is eerily close to your overall residual hit rate, which makes sense. It's just a catalyst obviously for performance in most areas, not in like biotech, but in lots of cases that's there, and then there's a bunch throughout, right? In terms of we do splits on earnings multiple compression expansion versus numbers revisions, a bit more fundamental. You see patterns and insights there. So the other one that's pretty common to see persistence is how you make money by aging buckets. You'll see so many examples of people

## [33:36]

losing money consistently on the first It We're not talking about like trading the same day kind of trading topic. We're talking about you'll lose money consistently in the first 15 to 30 days of a position, and then you start realizing the P&L of your theses. Often that's the case with somebody who's like has a contrarian tendency. Again, that doesn't mean they should change the thing that is Obviously, in that case that I gave, that person is making money over time, but they're sort of just a bit early to it. And again, those kind of aspects of it can be pretty persistent through time within a given

## [34:06]

portfolio manager or analyst or strategy, and those are kind of the easiest things to isolate. And people have seen a ton of success just sort of targeting those things. It's easy to Monday morning quarterback, of course. Well, you shouldn't have bought it here. Well, it's like how would I have known that ex-ante? That's really a lot of the secret sauce of a lot of the quote-unquote It's not secret sauce, but sort of the sports playbook where it's like repeated execution on the basics, which is they just sort of keep that feedback loop very active, and they take action on it in the nuanced, painful way that actually reality requires. And they

## [34:38]

actually make small tweaks, observe that I keep losing money on the exit. I make money on the day of earnings and I bleed for the next 15 days. That doesn't mean every single time you do a simple strategy of just not owning the names. Obviously, there's something great here, but it's like how do we observe that tendency, slightly tweak it, and you do that across 50 things and you get great results. There's a demonstrated track record of people using our tools to do that and again at the multi-managers that kind of skill is persistent and it really particularly when you're dealing with lower, less abundant alpha in

## [35:09]

levered portfolios, those little execution details which truly some people do and some people don't. It's easy to in markets be like, well, doesn't everybody? But it isn't the case. I mean, for a complete fact, most investors don't have that isolation into the process elements. It's not 200. It's a handful of firms have a consistency about iterating on what we're good at, what we're bad at, tracking it, improving it in the way you expect of the Patriots or something. That iteration, it sounds basic, but just

## [35:39]

having the data to dial it in and the execution will and adaptability and ability to drill into the nuance is a big differentiator and at scale can really compound differential outcomes. >> Along the lines of what you're talking about is this old adage that what gets measured gets managed. So maybe we can stick with this theme. How have you seen PM behavior change once they can see their factor exposures and their residual hit rates in real time? >> Yeah, I think it's exactly that. It's where can I make changes that don't

## [36:11]

sacrifice the thing I'm good at, but cut the thing I'm bad at. Now, I've seen people do all kinds of things with the ability to like slice and dice and cut data and that's not to take out the possibility that somebody can find new sources of alpha. I think people do all the time by the way as they overlay elements of risk and exposure and macro and timing and they find all kinds of sources of new positive ideas, but it's exactly that. What gets measured gets managed and being able to kind of measure it and slice and dice it because

## [36:41]

the problem, it's not so easy as to just like get an output sheet once a month. Okay, my hit rate was this. Like, what do I do with that? It's like, okay, what was my hit rate on this type of trade? Okay, I have catalyst ideas, I have secular theses, I have AI risk trade versus whatever it is. How are you slicing and dicing the portfolio? If you just said, okay, I got I got a sheet on okay, my P&L was X, my hit rate was X. I'm tracking hit rates. But like, am I tracking hit rates in a way that's tractable and a thing that I can iterate on and improve on? Or is it like a running game, we have this kind of

## [37:13]

success versus our passing game, we have that? I mean, that's the highest level of split. But of course, you'd want to separate those two. Or, okay, runs with this person. That ability to drill down is obviously what you'd want to do. But in practice, a lot of the firms that sort of quote unquote track hit rate, it's like, okay, what's my hit rate over a month? What do I do with that piece of information? What gets measured gets managed. But it's also the ability to like isolate, drill down, slice and dice and quickly. If it's also going to take like 6 hours to just even run the analysis, people A aren't going to do it. It's not going to be repeated. It 's not going to create a

## [37:43]

process. Can I drill in? Can I understand? Can I get into the weeds and then execute on that? >> Practically, what do you think it looks like when a PM starts managing to a risk dashboard instead of simply managing to their own ideas? >> The portfolio manager is used to dealing with a complete onslaught of information. The reality of the stock picking job, an analyst, a PM, a trader, a CIO, is dealing with so many pitches every day, so many research notes, so many spec

## [38:15]

sales reach outs on Bloomberg. Every fundamental investor's Bloomberg chat is lit up with all kinds of chats they're ignoring in it. And just as you have so many different things coming at you in different ways, the core job of the portfolio manager in a lot of ways, if you think about it, is to just isolate noise from signal. They get so much noise. It isn't the case that like adding some new piece of information is this great addition to the cacophony that they deal with. It's more about what's the magnitude of these elements.

## [38:47]

And I think it's pretty clear to see that that one-off spec sales note about, hey, we saw a block trade coming in this stock at this time of day, just FYI from like a trading desk, that almost just mathematically has not a huge amount of signal. No knock on those in an aggregate, it's very valuable, etc., but that's a tiny relevance. Here we're talking about factors. And factors are huge. They're waves in the ocean of stock picking that are overwhelming your single stock returns, which are

## [39:18]

overwhelming the business elements of your thesis. The business elements of your thesis are overwhelming that one data point that you're hearing about, which are overwhelming the one trading insight that you're hearing from that cacophony. So like it's all about orders of magnitude of the relevance of the signal versus noise in the PM process. And factors are maybe just short of, although in many cases well above, just if you look at the math of video, right? The inverse of video is like what share is factor driven. Often, those factors are driving a huge amount of the R squared of a portfolio, just

## [39:48]

simplifying it to that term; whereas that last piece of information you're getting on email, or the one data point, or the one even after your research note that changed their opinion on a stock like all of those are, in many cases, orders of magnitude less important to your aggregate outcome performance than risk in portfolio. So I think it's just a matter of huge amounts of noise versus signal and just trying to isolate the parts of process that drive outcomes. >> If every PM starts neutralizing the same general factors with similar

## [40:19]

models, does that create the risk a shared lens will ultimately lead to more crowding in the market? >> I think it does and it doesn't. I'll start with the aspect, the sense in which it doesn't. The risk model doesn't tell you whether to be long visa, short MasterCard or long MasterCard, short visa. Like it doesn't tell you which direction on a neutral, long Ford, short GM, long GM, short Ford. It doesn't tell you which direction to take on that trade. It just

## [40:49]

tells you to put that trade on, so to speak, and not literally, but it tells you to have trades that have less extreme factor exposures, but it doesn't tell you which direction to go on either of those, but that's like the first order answer. And then, of course, what the benefit of risk tools does and the factor risk management, maybe I should say the benefit of factors in general is like the original hedge fund of old was like pair trades. Okay, again, long forward, short GM or vice versa. That's very effective for factor risk

## [41:20]

management, but it's pretty constraining. It's pretty painful to have to really pick one of the other, and I might kind of like aspects. What factors let you do is isolate the components of forward versus GM, which are nicely offsetting each other, meaning, okay, they're both auto companies, that's a hedge. They're both of a similar kind of size, that's another aspect of those portfolios. They're both in the United States, that's an aspect. They might have attributes on value and growth, and other elements are kind of similar as well. So in those cases, they're a nice hedge because they're perfectly

## [41:50]

offsetting, but it might be the case that you have a differentiated view on GM, but have no real view on Ford. If that's the case and you have the pair trade, you're creating a dead zone in your portfolio of a non-alpha generative aspect. The short and what factors let you do is decompose the various elements that need to be hedged out and therefore be able to scan your full universe for areas where there is alpha as opposed to simply having a dead weight hedging program that has a non-alpha generative but matching offset. So that's what like a factor model in general does. It gives

## [42:20]

you that flexibility to not have to find perfect offsets. So it's kind of like the benefit of it there. In terms of what like your choices are on building portfolios around that, I think it just gives you all that flexibility. >> The POD model rests on the idea that persistent residual hit rates ultimately reveal skill. Curious, what horizon do you think is actually necessary when evaluating PMs to distinguish between signal and noise in that residual hit rate.

## [42:52]

>> One simple way to describe a Sharpe ratio is a T statistic of the statistical significance of return stream against the null hypothesis, obviously, of zero excess returns, you know, and some nuance in the math there, but big picture, that's the idea. And so you have to look at that in terms of what's the period of time that makes sense? What's the number of data points that gives you a clean signal? In market neutral land, the range of trading frequency goes to anything from like

## [43:22]

eight turns a year to, let's say, 20 something, low 20s turns a year, meaning you can sort of think of it as trading once a month or twice a month. On average, turning over your book once a month or twice a month. And there's a nuance if it's like total trading versus new idea trading. Big picture, are you turning over your book once a month or twice a month? Twice is pretty high, so you know, somewhere between like one and one and a half times a month. And so you can just sort of think of those as frames or events, each of those month, month or a half periods, as the sort of

## [43:54]

portfolio outcome, the dice you're rolling at some level. And then how many rolls of the dice of that periodicity is necessary to get to a confident signal around that? And as a just practical, you can kind of play around with the numbers and debate it, but the practical kind of reality is something like a couple years is a reasonable framework. That isn't to say that you can't extend that by a bit or you can't shrink that by a bit if it's super clear and if the magnitude is very

## [44:24]

obvious. And the composition, like again, as it would, it matters by what's the volatility of that portfolio? If it's a relatively higher vol portfolio, in theory, you need a longer period of time to have that clean signal. The lower the volatility, the more you can bring that tenor shorter. And by the way, like a quant book, you might have that frames or periodicity of that trading signal happening at much shorter time horizons too, you know? And so obviously you can have a much shorter window. So again, it all comes down to some reasonable, not just statistical

## [44:55]

significance but human confidence, that even enough frames at that of portfolios to get a clean signal and two years is a reasonable kind guess. >> Arcana isn't prescriptive about which factor models need to be used in a risk decomposition. You have your own internal factor models, but you let clients plug in third-party factor models or even introduce their own custom factor models at varying degrees of breadth and depth. Across your client base, I'm curious,

## [45:26]

what do you see as being important from the type of factor models or characteristics that need to be introduced for fundamental PMs to see the most improvement in their practice? >> The reality is that the core workhorse of the factor modeling universe has the sort of stable elements of growth, value, quality, momentum, beta industry, of course and a couple others that are pretty persistent and have shown repeated reentering into the sort of

## [45:59]

drivers of ex-ante correlation over decades at this point. Like there's no world in which your beta exposure is not going to be relevant, momentum exposure is not going to be relevant, growth versus value. All of these factors, by the way, come in and out of quote-unquote favor, but in and out of statistical significance in the risk model. One of the beauties of the risk model is there are periods when growth and value are incredibly statistically significant and periods where they're really not that relevant at all and beta or momentum is dominant. And of course, I think the question that people

## [46:31]

always ask with risk modeling is, okay, but AI is the thing that matters today. Like how can we account for that and how do we model that? And there's a lot of truth to that. I think also, just to make a slight diversion for a moment, one of the challenging things with themes, and by the way, themes you do tons, people build them into their own risk models. We have all the bank baskets from every bank, you know, on a thematic basis kind of built in. We have our own prediction market exposures to democratic policy suite, which has also been relevant this past week or whatever it is. So there's all kinds of ways we

## [47:01]

let people go a level deeper below the kind of classic models. But just to give the classic models their brief mention of why they kind of are relevant. Some of this might be obvious to the more quantitative listener. But if you're trying to say, like, what is the risk in a home builder to, like, rates rising, that's actually a very challenging problem to model in a certain sense. Because if you just look at the correlational historical exposure of any of the home builders to rates rising, you're often going to find a very low correlation at low magnitudes. And then

## [47:34]

it won't be relevant at all. Like rates will go float around, go up and down. And then in a moment when rates rise dramatically, then it has a huge impact on the stocks. And that's a very challenging thing to model. Obviously, there are many solutions to that in the statistical toolkit. You can do event studies, you can go back to thresholds, you can look at correlations above a certain level. But again, those correlations become very challenging to model when you're dealing with a really small N in those big events. So how do you model those kind of larger moves? What factors have the benefit of is they

## [48:05]

model often fundamental attributes. What's my industry exposure? What's my valuation in the stock? So in many of the factors, and obviously there are market factors and that are more price based and time series based, but it has a combination of fundamental attributes and time series attributes that let you kind of avoid some of those problems that you might have in the home builder world. So just in that example, a classic factor model typically doesn't have a rates factor, a ten-year factor. But a ten-year factor if you did in a time series sense wouldn't model your

## [48:36]

home builder rates exposure correctly. What would model your rates exposure in those home builders correctly is simply having exposure to the home building sector. If you neutralize that, you would have correctly neutralize your risk to that large move in that ten-year. Now that's a pretty simple answer, but it's often the one that's assured and that is confident over the long term. And so the the factor model has these benefits against any time series based correlational kind of version that lets you kind of avoid some of the problems with any other kind

## [49:07]

of modeling. That's where that kind of workhorse of the factor modeling universe, which has those classic kind of style factors, market factor, beta factor, momentum, value, growth, quality, and then industry, of course, those classics are always necessary and always model risk ex ante in the baseline starting point most accurate way and create a really clean again to the point you made earlier on process. You need something that's stable that you can come back to and has a consistency if I value this period versus the previous period.

## [49:38]

Again, not to say you can't go deeper and can't go into the different components. An example again on this point is all of the AI risk, which one of the things we have people do as they try to think about thematics under the hood is model residual to residual betas to let's say a big bank basket. If it's the JP Morgan AI basket or the MSCI basket or the Goldman AI basket or whichever it is, if you want to look at residual beta of each stock to the residual returns of that AI basket, as you model that, that's actually a really simple but pretty clever way to model what's my

## [50:08]

true AI risk under the hood of the factor model. So I'm not overlapping and finding momentum or beta in the correlation aspect of this. But on the flip side, in this past week, you can see a lot of those numbers changed, right? I mean, just what's happened in the past week is a certain stock in AI long or an AI short. Nvidia itself, right, has flipped from being an AI long to an AI short. Anything that's kind of got that time series element is going to be pretty volatile in managing that. So I think the core concept of a risk model, whether you pick Barra has a long history, Axioma has a great history,

## [50:38]

Wolf is an up and comer, our models, you know, they all have those core aspects to them. And that's the key thing. But we see firms throw in a crowding factor that really adds relevance to people. Another aspect is you want to have a risk model that resonates with the portfolio manager as well. And so there are other innovations in risk models that get closer to sort of resonating with that portfolio manager that how could we not include a how can we not have an AI factor? How can we not have a rates factor? And those are also great points. I'm not

## [51:08]

trying to say, hey, the core risk model captures everything. There's reasons that core workhorse risk model has been pretty effective over the long term, but you also want one that resonates with the portfolio manager and lets you go a level deeper into those pieces. All of that is to just say it's a pretty practical set of trade-offs that people work with. They're sort of the theoretical, hey, this would be the optimal risk model at this moment in time, but then there's also all of these practical trade-offs, implementing, executing at scale. You're dealing with

## [51:39]

the realities of implementing this at scale with humans, with human ideas, with complex ideas. That's all super important as well. >> Let's say we're starting with a portfolio manager who's not looking at a risk decomposition. And we can sort of split into parallel worlds, one where they use some off-the-shelf model like an Axioma or a Barra, one where they use your off-the-shelf model versus one where there's a homegrown model. How much of a difference does it make in the initial potential lift of their refinement between those models versus

## [52:10]

say the incremental refinements they could make? >> If you add more momentum factors, if you add more beta factors, if you make the time frame of the covariance matrix shorter, if you add principal component statistical factors into a model, all of those are going to both increase the R-squared of the model almost monotonically, case by case, but they're going to increase the explanatory power of the model generally. They are also going to reduce the simplicity,

## [52:40]

persistence, cleanness of that. It's already hard enough to manage a process around the core factor models. If you're adding those elements, and then, by the way, if you add transient thematic factors, that's also going to increase, which again, a PCA kind of can capture some of that. But PCs are going to often capture like the most powerful ones, where some of these thematics are less powerful at the cross section of the market but super important at the sector level, or things like that. So again, all of these are going to increase the explanatory power of the model, but maybe not the sort of tractability, usability, persistence, consistency, performance, process,

## [53:12]

decomposition elements that exist. And so that's often the real tradeoff. And a lot of firms make that tradeoff by including a crowding factor. Crowding's another one. Always relevant, always, you know, useful. That's a pretty simple gimmick. If you're doing most of the big risk model providers, most of the off-the-shelf models ours included won't. They'll have crowding often as a reference factor outside of the main one, but you know, a lot of internal firms will throw that in. There are puts and takes that. The magnitude might be a little bit in question in the cross section, but can still be relevant. I think there are tradeoffs to that, and I

## [53:43]

think often, again, the most important thing because the broad concept of risk modeling, whether you throw in a PCA or whether you throw in a crowding factor, whether you don't, whether you include more momentum factors or less the big picture fact is that the big differentiator is not those last mile components. It's like do you even adhere to a risk model that's solid or not? And do you integrate that into process and make that a core component of your investing workflow? That's the big differentiator. Not to knock the components of that. You should always be striving for the best risk model, and

## [54:15]

there are plenty of levers to pull there. And that's an interesting thread onto itself. But the biggest differentiator is do you embrace it or do you not embrace it at all in the execution of your day-to-day investment process? The most important thing is buy-in. Are you building a model that has buy-in from all of the parties involved, the PMs, the CIO, risk? Is everyone kind of bought into this framework? As long as you're operating within the area of fundamental cross section model factor risk models doing the basic things, as long as you're doing those things, the most

## [54:45]

effective split is going to be just whatever model your firm buys into. One of the persistent challenges a lot of PMs face in this area is the idea of like factors that are around and established versus themes that are hot but important in explaining risk. And And you might look at something like AI or AI powered demand, but they might not last long enough to become a permanent factor. In these sort of situations, how should a PM decide whether to treat something

## [55:16]

as a factor worth neutralizing versus no, it's actually that theme is idiosyncratic risk that they are betting on. >> That last mile is the art of managing portfolios in the context of being really thoughtful about risk is how much of those thematics are overlap I mean, there's the mathematical side, which is how much of my thematics are overlapping with my core factor exposures. I think I'm taking a theme bet, but actually it just overlaps with these classic factor exposures. I know for a fact there's

## [55:47]

going to be this correlation that's going to happen in my book. It's going to drag in the long term if I keep doing this kind of thing. So that's one. There's all the mathematical aspects of that. The second mathematical aspect is just modeling in some loose sense, what's the vol impact of that thematic that I have? Even if I model it residually or under the hood just loosely, what's the vol of that residual return stream under the AI case? What's the beta that my book has to that? And what's the contribution that it'll have ultimately to, you know, incremental volatility or correlational volatility

## [56:17]

in my book? Lots of little mathematical aspects you can do to that. Once you've sort of roughly had your hands around that, there's just the question like do I like this theme? Is it worth the volatility I'm taking on for it? People all the time take on lots of factor exposure. There are firms, one of the phrases that some of the big pods use is like there's no gold star for a higher idio, meaning there's a threshold. There's a number you want to be above, but there's no gold star for having the tightest book. There's a threshold of an idio number and then

## [56:48]

there's P and L. Are you above the level on managing the factor exposure that's necessary? And then there's a last component that's always going to kind of move around your book and it's hard to manage that last mile of and you kind of just accept that and there's no gold star for just having the tightest book. The gold star is for the outcome, the P and L subject to that constraint. That's kind of the way to think about it is there's no prize for having the tightest kind of book construct. >> At what point does having more information start to make a fundamental investor worse at their job? >> It's about order of magnitudes and it's

## [57:19]

about that onslaught of information that fundamental investors get. I think, perhaps, there are other parts of the financial ecosystem where people aren't so overwhelmed and adding an element of information can really... In the case of the fundamental stock picker, the analyst, the portfolio manager, that person is consuming so much irrelevant content, so much noise relative to the signal they're trying to discern in their fundamental stock picks in the again, block trade examples and Twitter feeds and a data point that's not even

## [57:51]

true that they hear from some scraped data set, or from even a high quality set that's inaccurate or misleading. There's so much stuff and again it comes back to just order of magnitude of importance, how big is the effect on your performance? That's the round truth that you have to circle back to. And in the end, the factors are incredibly impactful to They're the most impactful in a lot of ways to your performance. The job of the investor is to sort through signal versus noise, and as you stack rank those things that are signal generative versus noise generative, you

## [58:23]

can loosely mathematize that. And of course, you can't do it on the onslaught of random stuff you hear, but it's pretty easy to say factors rank towards the top of that, meaning factors, risk, exposure; all of these elements are substantially higher, and certainly the more breadth you go, they're more important in some or the more seniority in some ways. If you're a starting out junior analyst, then your job is to be just really incredible at a very small subsector or even a single stock as you start on things. If you're focused on a single stock, you don't need to focus on this stuff

## [58:54]

because you know you're concentrated. That's a fact. But as you build portfolios, this becomes one of the most important things to your outcomes. It doesn't really drag Certainly, anecdotally, we see the people who are most focused on this end up having the best returns. We don't do aggregations or studies or anything from a data standpoint, as we talk to people and they share stuff with us, there's certainly the anecdotal fact of the people who are most dialed into this stuff tend to do the best. Not to say somebody can't go overboard.

## [59:24]

In everything people can go overboard, but there's certainly a positive correlation between the extent to which people dial in on this stuff and their performance. >> It's one thing to have these sort of metrics and statistics consistently reported, and it's another thing to be able to interact with them. And I know that Archon has been working hard to integrate AI tooling to allow fundamental PMs to start to query this risk and research data and interact with it in a more plain language way. How do you expect the way they

## [59:55]

interact with risk information to change over time as you integrate these tools? >> Definitely. There's even two levels to what you mentioned. The interactivity is the key idea, whether it's the difference between a sort of high-level report that says "on my hit rate overall for a week" that you can't really do anything with, versus "oh, I can drill into that, slice it by the various components that are, you know, economically or business relevant to what they're doing." That's one dimension of interactivity. Another is yeah can I write it in a way that just writes in natural language?

## [60:26]

All of them are pursuing the same goal which is yeah as you point out can I interact with this information? And so yeah we have you know on-platform AI, we have MCPs, we have APIs that people pull into whatever coding tools they use. The key thing, as you phrased it exactly correctly, is interactivity with that data: to be able to slice and dice and manipulate in a way that's, again, economically relevant to the decision and process that you're running, as opposed to a sort of simple output that you're just looking at and

## [60:57]

doesn't really lead to action or process or improvement. And so that's the key thing. Yeah we have on-platform AI that's awesome. It'll like you can ask it things in natural language. It can run optimizations where you can slice and dice that and say okay we'll categorize my portfolio in this way and then slice across those dimensions and see my performance across those things. So all the things we just talked about, it can kind of run autonomously, it can run on a regular basis, it can sort of have an agent that looks at those risk and exposures and runs those in a regular manner. But then yeah, you can like ask those in

## [61:27]

different ways, but you can also again drill in, slice and dice that using the platform or you can do that on MCP or you can do it in an Excel plugin. Our phrasing is like platform maximalists: that both within a firm, where there's the API heavy user, there's the platform heavy user, there's the person on the iOS app who wants to use it, there's somebody who's Excel jaunty; but even within a person, sometimes a person wants to be doing a lot of their work in a LLM harness. Other times they want to be building their own model and math and

## [61:58]

report in Excel. And so having the availability of the tool and all those dimensions yeah, lets you ultimately interact with that information in a way that's very proactive. So I think it adds a layer of that interactivity. That's really what I see is it doesn't eliminate that previous layer of interaction, it just adds to it. It just Jevons paradoxes everything about this world, meaning people do analyses, they build dashboards, they answer questions they wouldn't have otherwise answered and

## [62:28]

circling back to the original point is there's so much left on the table in the area of risk performance. If you said like okay, where is the investing world in 2100, it is very dialed in on this stuff. I mean you are building portfolios and building processes that don't leak obvious errors in portfolio construction at scale. Alpha will not in 2100 be so abundant that you can ignore the stuff as it was more abundant in the past and wherever we are in the middle between the investing philosophy of 1950 and the

## [62:58]

investing approach in 2100, you won't be making nearly as many obvious errors in that future state. And the way that people interact with that is going to be there's so much scope for Jevons paradox in this whole area in the sense of people can build all kinds of of to that process. There's so much being at every moment in time across every dimension from core factor exposures, how we model our portfolio, how we see process and performance integrated into that risk and exposure, thematics, the new thematic, trending

## [63:29]

new aspects of the portfolio that can generate new ideas in alpha, portfolio construction, hedging ideas, basket hedging, single name hedging, custom baskets. There's just an infinite scope of ways that we currently aren't good at the job in the fundamental area. It's one of the more in some ways exciting aspects of being a fundamental investor is and in the last 5 10 years has been a massive improvement of course in the level of this skill, but one of the exciting things is there's still, certainly in dollar terms, a huge amount of alpha being generated at the single

## [64:00]

stock inside level and there's a ton of basic mistake that happens across the industry in terms of portfolio construction, investment process, and then let alone all of the feedback loops and self-reinforcing cycles that can come from improvement on these dimensions and all those pieces. So it gets back to your highest level topic of the synthesis or the compression of the quant framework and the fundamental framework, but there's a lot of scope for that to play out through every tool. >> Maybe to put a bow on the conversation, let's think about the hypothetical

## [64:31]

fundamental PM who has not adopted this lens or these risk insights into their process. What would you say to them as being sort of the lowest hanging fruit that could help them improve both the consistency and magnitude of their outcomes? >> I think the first is just to be aware and intelligent at the sort of topic of portfolio construction. It's no longer becoming a high priests of risk quant domain. It's

## [65:04]

now becoming every solid investor is becoming aware of portfolio construction as a discipline, how much you can mistake there. So I think the first is just becoming broadly educated on it and the second is just integrating the process. Again, like I think about come to this sort of high-level point that the real gap isn't between the finer points on implementation, nuance, and all those things. It's just do I have a structured process around risk, portfolio construction, and not only

## [65:36]

like performance analysis. I think when people think of performance analysis because of how the sort of outcome was generated in a historical way, it's like reports and by the way, I have tons of reporting and investor relations reporting and all that kind of stuff. But that's not what I mean by performance decomposition. I mean incorporating into a process that feeds into because it becomes all very connected, the risk, the performance. The gap is mostly on the fundamental side between people who do incorporate any of these elements in a sort of regular, structured, persistent way and

## [66:06]

those who don't. And I think the number one thing you can do is become broadly educated on this space and understand the core drivers, the basic trade-offs, the ways to practically use it. That doesn't mean like getting into the weeds on the mathematical elements. Like I think a funny thing that I observed is at the multi-managers, the people who are most in the weeds at the fundamental level of the risk models, what they call the risk model, which isn't actually the sort of deep risk modeling points, but is more like how does this practically translate into my day-to-day investment

## [66:37]

operation? Okay, when this happens in this kind of factor or this exposure that I receive, what does it mean for how I have to trade the rest of my book, how I have to hedge, how I have to portfolio construct, have to optimize? All those pieces are kind of practical. So it's like one becoming educated on the basic trade-offs, the concepts, the meanings of these things, and then two is how do I incorporate this into a regular process at baseline level and then allow myself to kind of iterate and prove and go deeper and deeper. And so I think it's as simple as that. It's just

## [67:08]

acquiring the basic understanding of the trade-offs and fundamentals and then implementing a regular process around that for that, you know, in order to improve starting from scratch. Richard, thank you for joining me today. I really appreciate the time. >> Thanks so much.
