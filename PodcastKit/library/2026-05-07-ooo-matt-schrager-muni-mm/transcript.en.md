# Odds on Open — “If it is easy and obvious, there is no edge in it” - TD Quant Matt Schrager

**Source**: https://www.youtube.com/watch?v=xI6ncO_bf6U  
**Speakers**: Ethan Kho (host) × Matt Schrager (TD Securities)  
**Caption source**: YouTube auto-captions (no manual subtitles)  
**Last timestamp**: 1:15:51  
**Chunks**: 146 (~30s each)  
**Total words**: ~12,520  

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content (Ethan asks questions / introduces; guest gives detailed answers).

---

## [0:00]

A typical equity trades hundreds of thousands and millions of times a day, right? A typical muni bond, people may not realize this, might trade once every 3 weeks. Inefficiency equals edge. Some of these areas like commodities, like fixed income, like private credit, they're gnarly. They're ugly. They're not sexy in a lot of ways, but they're super important and they're inefficient. The world deserves an answer to that inefficiency. And to the extent that people can come in and invent ways to reduce that inefficiency, there's tons

## [0:31]

of money to be made in those ugly corners of the market. Look at how much AUM you have in private markets these days. Trillions of dollars in that asset class, growing at double-digit compounded rates every year. This seems untenable to me. When I was first getting into the industry, I think I had this view that in the heart of any successful trading organization, there was some little bit of magic. What really differentiates great teams is one, having a great top-level vision and philosophy about the way that the world

## [1:03]

should be. And then just an unbelievable dogged relentlessness to make the world that way. Can you give an example of an ugly space that a young person like myself, someone else, maybe a buddy from college, he'd see that and go, "Absolutely no way. That is the dumbest thing ever." But you, from your perspective, think maybe there's some alpha there. Well, we talked about private Hey everyone, we're super excited to announce that Odds On Open is officially partnering with Onyx Capital Group, the

## [1:35]

number one oil derivatives market maker in the world. When my brother Patrick and I started Odds On Open, we wanted to reduce the opacity of the quant finance industry. Onyx is tackling a similar problem in oil derivatives markets. The energy market is one of the most important in the world, but for a long time access to the real wholesale market has been expensive, opaque, and difficult for anyone outside the core industry. Onix is changing that by making access to oil derivatives markets cheaper, more transparent, and easier.

## [2:05]

We truly believe Onix is a game changer in this space and are super excited to have them as Odds On Open's first brand partner. Matt, thank you so much for coming on the pod. Thanks for having me, Ethan. Appreciate it. What are the differences between market making municipal bonds versus other securities? Oh man, let me let me count the ways. Um so to start I think the the part that everybody knows and and

## [2:36]

the the first thing that people think about is the liquidity story, right? Um equities are much more liquid than really all of fixed income, more or less, and definitely if we want to talk about mu- muni bonds as we lovingly call them, uh very different than than muni bonds. Um you know, a typical equity trades what? Hundreds of thousands or millions of times a day, right? A typical muni

## [3:07]

bond, people don't I don't people may not realize this uh might trade once every 3 weeks. Right? And so the kinds of modeling and the approaches that you need to take in a market that trades a given instrument might trade once every three or four weeks is dramatically different than what you might need to apply to something like equities, right? Um kind of baked into this is also a story

## [3:39]

of latency sensitivity. So everybody, you know, um thinks about as a lot of people have heard of the word high-frequency trading. Um similar term would be low-latency trading. They're maybe slightly different, but but very similar concepts. I can go into the details if interested. Um and that refers basically to, you know, the how quickly after something happens do you need to respond? Right? That would be if it's low latency trading, you've got to respond very,

## [4:09]

very quickly. That would be equities. Right? Uh Munis are nowhere near that. Right? Um as as a as a detail like the canonical market event in in the muni market is something called an RFQ, which stands for a request for quote. It's basically an auction. Okay? And and so essentially somebody wants to sell a bond and they put it out for auction. And those auctions are open for like 3 hours.

## [4:39]

So there is approximately zero latency sensitivity, right? Um so in some ways that might make it sound like it's much easier than equities or futures or or low latency things. And that is not true. It's It's hard in very different ways. If it were easy, it would have been automated years and years and years ago. But in actual point of fact, it took much longer than equities to get automated, right? Why? Um

## [5:10]

how many I'll ask you a question. How many roughly how many equity how many liquid equities do you think there are out there? I can't count. There's a lot. Okay, so like what's a lot? Like a few thousand? Yep. Yeah, I'd All right, that's that's probably probably a few thousand, you know, equity that that trade a reasonable amount. In the muni market alone, putting aside all of the rest of fixed income, which are tons of, there's something like a million and a half unique securities. Yeah, I can see it on your your your face. Like that it People don't realize.

## [5:40]

It's a shockingly huge number. And every individual bond, again, trades like once every 3 weeks. So, if I ask you Ethan, what is the right price for this random municipal bond that comes out for auction today? I mean, it's much harder. How in the world do you answer that question? It is very, very difficult, right? And the modeling approaches that you would take in a market like equities where you have just just vast oceans of market data

## [6:13]

uh are very different than the approaches that you would take where you have on an individual security basis almost no market data. But, there's a million and a half other securities that are kind of some are kind of like this one, some are very different. Um suffice to say the the approaches that you end up taking look very, very different uh from from equities. And I'm happy to elaborate uh if if helpful. Yeah. What are the approaches for pricing munis? I mean, cool. How do you think about

## [6:43]

that problem? Totally. And and you know, I'll go into as much detail as I as I can on this, but um so in something like equities, let's say, by contrast, um again, there's lots and lots of market data. So, you can look at an individual Apple stock, let's say, right? And again, answering the question of what is the current price of Apple stock is a meaningful question and you can do it pretty easily, right? You can look at the the last trade or you look at the order book and the order book is a penny wide, right?

## [7:14]

Um and therefore, the challenges involved in making money in equities are very different than asking what's the right price, right? Uh because everybody can do that. So, there's no money in it, right? By contrast, in munis even asking the question, if something only trades once every 3 weeks the question is malformed. There is no current price. It doesn't even make sense, right? There is the the trade and there are other trades and that's really all there is.

## [7:44]

Right? Um and then there's the the the price that will be when you trade it. Right? And so it becomes a much more kind of statistical probabilistic endeavor uh where trying to figure out the right price for an individual bond you have to look at a lot more than just that bond. You've got to start looking at other bonds that might look like it that have traded

## [8:15]

recently. Right? And you can imagine in the million and a half uh bonds that are out there, some look a lot like the one that you're looking at. Some look nothing at all like the one that you're looking at. To get into kind of machine learning language, there's a bunch of different features about each bond and there's some bonds that have similar features to the one that you're looking at. And there's a lot of bonds that have very very different features. And you have to start treating this like um you can almost think of it like a regression problem. Right? Where you're trying to

## [8:47]

infer from the data that does exist a point that doesn't quite exist. Right? And the way that you actually go and do that, there's a lot of art and science and grunt work and data wrangling and all the stuff that uh you know, quantitative trading ends up looking like. Um but at a high level you have to start looking much broader than an individual security and and thinking kind of across the the landscape and looking at the the market data that that does exist and kind of optimally extracting information

## [9:17]

from it. So it's kind of like a relative value problem, would you say? Uh definitely yes. Definitely yes. Now, you might be thinking of it more from um kind of a a a buy side angle where, you know, um this this bond is rich relative to this one and so want to I want to uh buy the cheap one, sell the rich one. And we definitely do think about that way to to some extent, but it's important to note that we are market makers, right? We are not um primarily

## [9:51]

we are not trying to like put on positions and realize We are trying to The main way that we make money, I think it's important in trading to to know what you get paid for. And what you what you're not trying to get paid for. Cuz if you're going to get paid for something you're not supposed to be paid for it, you're probably going to get blown up. All right? So, what we get paid for primarily is providing liquidity to the market, being there when people uh need to need to buy or or need to sell. Right? And so for us, we're not so much trying to figure out like can we put on this rel val trade that we think is going to realize over you know, X number

## [10:23]

of weeks or months or or what have you, and more like can we always have a fair price that is more competitive than our uh than our competition such that when somebody needs to buy, they want to buy from us, and then when somebody needs to sell, they want to sell to us. And so we think of it more in that sense, but yes, the way that we come up with kind of the prices that we want to buy or sell at would be informed by uh kind of a relative value type of analysis. How do you even determine how good your price is? Because you're the data is so

## [10:55]

fragmented. Um you look at one muni over here, it's so different from the other one over there, which is different to the other one, but you're using two of those to price this one. Can you walk me through that problem? That is a great question, and the highest order answer is it is super hard. And we put a lot of thought into it over the years. Um and you know, we've built over the last 10, 11 years since we started uh a kind of a vast infrastructure whose

## [11:27]

goal is to answer that very question. And it's is Um but I would say um it's multi-layered, first of all. So, the kind of first-order question would be just sort of statistically, like do my models predict the next price? Right? Um and you can go back and you you can look at that, right? And you can say, "Okay, given what I knew up to date X,

## [11:58]

if I try to predict the next trade for this bond, like how often you know, what's the error of of that prediction?" And you can you can you can run that analysis, right? And that's I think fairly um fairly standard, although there's a lot of noise when you do it in such a complicated complicated data set. Um that kind of analysis, I would say, is necessary but insufficient to do this well. Um that kind of tells you like are my

## [12:28]

models are my predictions roughly in the ballpark. Right? It does not tell you will I make money. That's a very different question. Right? Um and to answer the will I make money question, this is where we've tried to be We had a We had a great benefit of um so, we trade these gnarly fixed-income instruments, right? Um that have all these kind of weird unique properties. But we built that business inside of

## [13:01]

one of the best low-latency, high-frequency trading firms in headlines that does really well in the low-latency, high-frequency futures, equities, options type type spaces. And so, we tried to and this is really what made us different when we even when we started, certainly, and even to this day is we tried to adapt the best principles and practices and approaches from that world

## [13:31]

and adapt them to this very very different world of of fixed income but while retaining some of the kind of the the core principles and and benefits. And I can't go into like into all of the details of course. Um but suffice to say that the approach that that we take I think would look at a high level familiar to people at places like Jump and Citadel and Virtu and Headlands. Um but would not look familiar to almost anybody who is uh market making fixed

## [14:04]

income these days. And um you know, at a really high level it relies very heavily on uh on very rigorous backtesting or simulation and then doing smart stuff on top of the backtesting and simulation and pulling off an accurate simulation of a trading strategy in an asset class where the individual instruments trade every 3 weeks is really difficult. And we put a lot of thought into how to do that well.

## [14:35]

Uh and then again, I can't go into all the details, but we try to do some smart given that you have a very accurate simulation can you then use that to do kind of smart uh smart stuff on top of it. Um and so we've again taken that kind of approach. I realize I didn't go into a ton of detail, but um and it's very different I think than what most people are doing in fixed income. On the point of given that you have an extremely accurate simulation, I just

## [15:06]

want to uh talk about the prior. How do you even and I know you can't go into specifics, but how do you even come up with an accurate simulation when these products trade every 3 weeks? This is it's really hard and we put a lot of blood, sweat, and tears into doing it well. Um so again, I'll I'll I'll I'll have to necessarily dance around some of it. Um but I'll try to answer it, you know, to the extent that I can. So and we've been very focused on munis in this conversation, but it's worth noting a lot of what I'm saying is true of

## [15:37]

other fixed income asset classes well, and a lot of the modeling that we do for munis is almost unchanged for things like credit. Uh so it applies there as well. Um but in munis in particular think about it like this from a high level. And munis are a snowflake. They are kind of unique in some ways. Um and and some of what I'm about to say is unique for munis. So when people want to sell muni bonds

## [16:08]

okay? They do it via the RFQ process that I mentioned that auction process. Okay? However, when people want to buy munis they almost never use that RFQ pro and this will become relevant in a second because you have to model these two sides very differently. They almost never use RFQs. And and there's a reason for it and I can go into it if you if you're interested. It's a it's a kind of technical market structure reason that doesn't apply to almost any other

## [16:39]

market. Um when people want to buy munis, they buy it in a way that actually looks more kind of more like equities where it's more like the dealers, the market makers post out all their and asset manager will come and say, "Hey, I I want to I want to lift that offer." Right? So we call that passive quoting is what we call that. Um the way that you have to model trading across those two workflows is very different.

## [17:11]

Um for But I will say if you you model each of those two workflows, you've gotten a decent part of the way to simulating what your activity will actually look like, right? Um So, if you can Yeah, again, if you if you can if you can simulate all the RFQs, you can simulate all your buys, and if you can simulate all the passive quoting, then you can simulate all your sells, and that's pretty much your whole strategy, right? Now, how do you do those? It's very tricky, um but

## [17:44]

again, I'm trying to figure out the right level of detail to go into, but um let's say for on the on the on the RFQ side, on the buying side, okay? Um you can do things like for every historical auction, for every historical RFQ that occurred, if you're somewhat clever, like you can figure out where that RFQ actually did clear historically, what the what the winning price in that auction was historically, right? And if you can do that, and

## [18:15]

there's a lot of nuance I'm glossing over it how to do that well, if you can do that, then you can be fairly confident that if your price was higher than that, you would have won it historically, right? And that will tell you, okay, on the buying side, I now know what price I needed to have in order to win that RFQ. And then if you do that across all of the 70,000 RFQs that happen every day, you have a pretty good idea of what your trading on the buying side would have been, um you know, given a certain price that your strategy would have quoted,

## [18:46]

right? That's the easier side. The other side is really hard, um because uh think about it like like this. In HFT world, um so many stocks are like basically traded like a penny wide, like that the minimum minimum increment, right? And everything becomes about queue position, um and and and it's a very different kind of a game. Um there are some stocks that are less liquid that trade really, really wide, right? And when you talk to people who are used to

## [19:17]

in the HFT space, who are used to super liquid penny wide order books, they'll tell you, "The case of a really wide order book is really hard." Because how do you know that even though there wasn't a trade historically at the top of the book, there wouldn't have been if you would have improved the price a little bit, right? Like if the best offer is a hun- historically was 100, and there was no trade. Well, what if you would offered at 99? Would there have been a trade? Really hard to say. Turns out that is the only case that we

## [19:48]

have in munis, because there is effectively never any order book at all. There's certainly not a penny wide order book, right? This is where it's hard to go into all the all the details here, but suffice to say that is a very tricky modeling problem, and I will say it helps a lot to have a lot of your own data to work with, which is one of the reasons that we are we have an an edge here is that we are the largest liquidity provider in the market. We have a lot of data points around like when we try to sell bonds at certain prices, are we successful at that or not,

## [20:20]

right? And it's hard to bootstrap that from scratch. Um, so anyway, I realize a lot of that is like very kind of in the weeds technical, but um, yeah, it it's a it's a hard problem is the is the short version of all that. Sounds challenging, for sure. Um, and then now I'm curious. How do you think about the inventory problem when these instruments don't trade that frequently? Um, it's not like you can just get rid of the inventory.

## [20:51]

Like you kind of have to hold on to like a good amount of it. How do you guys manage How did you guys manage that? That is a great question. Um, and again, that is one of the the the biggest differences again between the HFT space and fixed income is you cannot go home flat. It's impossible. Right? And so yeah, we own billions of dollars worth of worth of inventory in in in in fixed income. And

## [21:22]

and we can go into this later. That's actually part of why we ended up at TD as opposed to Headlands. TD has a lot more balance sheet than Headlands are comfortable. Um but roughly speaking, so you know, step one is acknowledge you have the problem. You're not getting out of it. You're going to have inventory. Right? So, given that you're going to have inventory, what do you what do you do about it? Right? And and we try to be very as we do with everything, we try to be very thoughtful and quantitative in

## [21:52]

answering that question. And roughly the way that we think about it, which is not the only way that it could be thought of, is uh subject to some risk constraint, which every trading group has, right? So, ours is X, right? Subject to some risk constraint, how do we optimally set our bid and offer prices

## [22:25]

such that we maximize roughly speaking, P&L or risk-adjusted P&L, some some objective function subject to that constraint. Right? And that's a really tricky problem. I will point out, you know, whether they want to or not, traders are trying to solve that problem all the time. They're just doing it in their head. Right? Um and so we try to systematize that that thinking into math, roughly. Right? And you know, I

## [22:58]

could go into a lot of detail about kind of what that what that looks like, but roughly speaking, you know, like you can either trade super super wide and you'll, you know, not trade very much and and your inventory will be pretty small and but you probably won't make very much money, right? You could trade super tight and you'll do a ton of trading, but you'll make no edge on any of it. You'll be you'll lose net of transaction costs, right? You can set your bid prices relatively aggressively and your

## [23:30]

offer prices relatively aggressively and you'll buy a lot and you won't sell a ton and you'll have a very large inventory, right? You might make a decent amount of money, but you're going to have a very large inventory. Or or you could go the other way and somewhere in the middle there, there is a theoretical optimal number, right? Such that you know, you're you're buying and selling in in in reasonable volume and at reasonable edge and you're profitable using your risk budget, right? And so, we have

## [24:03]

a very systematic process that by which we attempt to find that that optimal phrasing of the strategy. And once you found that optimal um optimal optimal amount of inventory, how do you manage risk on that optimal? So, I don't know if like how correlated are treasuries to this basket of munis that you're holding? >> Well, you're actually hitting on a an interesting point and one of the things that makes munis kind of a snowflake, as I mentioned, and has some

## [24:34]

of the some of the causes some of the weird downstream effects that I've talked about, um is an interesting fact, which is that you cannot short munis at all. You're it's actually I believe it's illegal to be short munis. They're weird. It has to do with the fact that they're the interest on munis is tax exempt and if you really think through like what would it mean to short a tax exemption? It's a very strange like how how does a tax get applied? It's strange, so you just can't do it. Right?

## [25:04]

So, what that means of course is you are not hedging your long munis with other short munis. Right? In other fixed income asset classes or another asset classes in general like that's very much not true. Like in in credit, you almost certainly want to hedge your uh your long credit corporate bonds with short corporate bonds, right? You just can't do it in munis. So, there's a a menu of options that you can choose to hedge or you could choose not to hedge. It's not what we do, but

## [25:35]

some people some people do that. What's the menu? Yeah, right. So, um you mentioned one of them, Treasuries. Um Treasuries are what I would call a peacetime hedge. They work really well until they really really don't work. Right? And you can imagine the times where they don't work. It's COVID. It's right? Uh it's it's the massive risk off event where Treasuries rally and

## [26:07]

everything sells off. So, a lot of people do hedge with Treasuries. Um we don't. Um you can hedge with credit. Credit has better correlations during tail events, but it's very imperfect. You can try to hedge with muni ETFs, but generally there's not enough borrow

## [26:37]

available and or when you need it, it's incredibly expensive. And the truth is there's just no arb here. It's actually just hard. And if you want to trade munis, you are going to be long a basis that you don't want. And it's part of the reason there's edge. Right? And so I would say if you want to trade the asset class, you got to have a bit of a stomach for some vol, because you're going to have that basis is going to move around. It's mostly benign, but sometimes it's really not, right? Um but it turns out that, you know, the the times where the basis is really tough or that hedge is

## [27:09]

really difficult are also the best trading environments out there, right? So if you're good enough, those are great opportunities, but you've got to be willing to wear some vol. So you have to be willing to wear some vol. And going back to what we said earlier, to what you said earlier rather, that is why you got like Headlands that, you know, that part was was was bought by TD. Um Can you talk a little bit more about that? Yeah, definitely. So I could talk a lot about this.

## [27:39]

Uh so growing up, if you will, as part of an elite prop trading firm, was awesome. And we got to build things in a way that it never could have gotten built at a a big bank. Um but at the end of the day, you know, a prop firm has relatively speaking limited capital compared to a you know,

## [28:11]

a major a major bank. And so it's one of those cases where uh the the business is just actually worth more to a firm with real balance sheet. Uh because you can take the core of what we have and really scale it up and out, right? But when you do that, you've got to be really careful to not kill what made us who we were,

## [28:42]

right? Which is the ability to be nimble and agile and move quickly and have world-class technology uh and and and hire all the best people and incentivize them the right way. Um you know, our model, suffice to say, looks quite different than what a typical trading group looks like at a bank, right? And so, the um the trick here was to be able to bring the whole team over, but preserve that that kind of magic

## [29:13]

that that made us who we were, right? And I give TD a whole lot of credit because you know, they never tried and we're almost 5 years into it at this point, you know, they've by and large never tried to eliminate or or or dilute what what what made us who we are. And so, we operate inside of TD, I think in in a way that that looks kind of different than a lot of other traditional trading groups at at banks.

## [29:45]

Um you know, we uh have a lot more software developers and quantitative researchers uh kind of embedded directly in our group as opposed to off in a kind of you know, uh IT group somewhere else, right? Um and when you're able to combine this kind of prop firm low latency DNA with the balance sheet and the client franchise and the firepower of a great financial institution, it's one

## [30:16]

of those situations where like the consultants uh and the and the investment bankers would call it synergies. It's the it's the 2 + 2 = 5 situation, right? And and and it's it's actually worked out that way. Like our business is multiples of what it was when we uh when we first got acquired and we've scaled out in in lots of uh in lots of powerful ways. How do you maintain the energy of still being a small firm moving super quickly within a big institution like TD. Yeah. That's something I think about think about a lot.

## [30:47]

Um So, you got to be realistic about it. Like the bank really does operate under a different regulatory regime than a proprietary trading firm. Now, not that prop firms are you know, every trading firm is highly regulated, right? So, I think sometimes this point can be overblown like every trade every trading firm is regulated, but banks do operate under a different regulatory regime. And so, um we can't there is no world in which we just ignore that, right? We we have to

## [31:20]

uh satisfy our regulatory obligations. Full stop. Right? Um but uh if you just try to apply the same models that the bank has always applied as to how you go about doing that, um that that won't work either because a lot of the ways that that banks think about building technology and governing it is is just not compatible with the way that we built the business, right?

## [31:50]

So, it's a lot of working with um you know, people across the firm to find reasonable compromises that both yes, first and foremost, always satisfy our regulatory obligations and keep us safe, but also allow us to kind of keep the operating model um that that we've always had, right? And so, there a lot of I could go into a lot of like probably very boring details about how exactly the sausage gets gets made on that. Um but, you know, suffice to say we we try to be very thoughtful about

## [32:21]

what are the right kind of bridges to build uh back to the rest of kind of the the the the governance parts of the of the organization such that we can give everybody comfort that that everything is being done uh correctly and safely, but within the kind of I hate to use the term bubble, but that's kind of kind of how it within the bubble, like if you ask the average person on our team who was there before and after the acquisition, does it feel very different? I think

## [32:52]

they would say, you know, it's 90% the same as it was when we were part of part of Headlands. Right? So, it but it's a constant battle because you know, uh it really is a different a different regime. So, it's it's a lot of constant problem solving on that front. What's the 10%? Or can you give an example of one thing that the 10% that you had to do differently at TD versus Headlands? More compliance trainings. Okay. Okay. >> no, no, no. That that obviously one

## [33:22]

doesn't really matter. >> Yeah. Um no, there are um for example, um you know, we have to have some more controls around the um SDLC, the software development life cycle. So, uh you know, who has to uh view and approve when code gets shipped into production. Like think things like that. Um but you know, really it it's it's 10%. It's not 90%. So, it really isn't that much day-to-day. There's a lot of conversations that that me and and my partner running the

## [33:52]

business have to have to have with the rest of the firm to keep it that way, right? Um but the actual substantive day-to-day is is is I think really not that different. And how much did the team expand um at TD versus Headlands? Per Uh we have I would say roughly doubled. So, when we got acquired, we were about 15 people. Um and that was, you know, it's important to note when I talk to with

## [34:23]

people who are used to citing headcount numbers that come from larger institutions, like um that's not like a a front office group or a quant group. That's the entire business. That was uh everybody from uh you know, me and my partner running the business through to uh traders and sales and sales trading and quantitative development uh and quant research and software development and networking and infrastructure, like all of it, right? So, it was very lean. It was like a couple of developers, a couple of quantitative researchers. Um

## [34:54]

and since we've gotten here now where I would say kind of in the mid-30s, um and that's just because we do a lot more, right? Not only is the core trading business a lot bigger, but that isn't even really why because, you know, that's mostly just scaling a dial, right? Um we trade more asset classes, so we've grown into uh investment grade credit, for example, and gotten pretty pretty large there.

## [35:26]

And we also um have begun to take this kind of operating model and and technology stack that that we have and we think is really powerful and kind of looks different than a than a lot of what exists at the rest of the bank, and we've started expanding it out into other areas uh of of the organization. Um so, like for example, um there's

## [35:56]

groups like our commodities group, which is a great business that that TD has, um but they don't have a ton of technology yet. Not cuz they don't want it, they just haven't gotten there yet, right? And so, we are actually helping to build out uh and apply the uh the approaches that that we have into other markets as well. Um and there's a few examples of that kind of within the bank now. So, we do a bunch of other stuff, which is why the team has grown, but you know,

## [36:27]

head count is certainly not our our goal. Like we want to keep the team as lean as possible. We think that's really important. Um we've grown because we do a lot more. I'm now exceptionally like I'm super curious about what you said about commodities because when I'm thinking about what you've told me about munis and I'm thinking about commodities products, I don't think people realize how many different types of even just oil there are. So there's WTI and that's composed of a bunch of different others like contracts which are each something

## [36:58]

else in this physical markets in the same way in the same way there's so many things to understand about munis. So I imagine that's an exciting thing for the guys on that team. I guess I don't want to put you in a position where I have to ask specifics that maybe you're not allowed to talk about, but yeah, what is that like? What are the specific things that you're bringing to the table for that team that have been extremely high value? Sure. And I would say uh to level set in this point like we're just

## [37:28]

starting this this journey. With that team in particular, we're just starting this journey. Um but you know, I think it starts with uh even before you get to like full automated trading systems with full modeling um and and simulation and back testing and all these things. Um you probably don't talk to people that work at at banks um too too much and I you know, I didn't come from this world either, right? What you learn is there's a lot of voice business out there still that like we have a

## [37:59]

great commodity there like genuinely they're they're great. Effectively all of their business is is still is still voice, right? And so they don't really um even transact like electronically very much, let alone in an automated fashion, right? So there's all of these liquidity pools that are that are out there and available to them that they don't even really have access to at this point, right? Um and so

## [38:33]

step one is can we uh build them just a you know a world-class kind of basic trading stack for electronic trading in the first place, right? And we have a ton of technology built around like connectivity to uh to to exchanges and uh data aggregation and trade reporting and all these things that actually aren't like they're not individually that interesting, but when you combine them together they're the

## [39:03]

backbone of any real trading business, right? So step one is to build that out, right? And then once you have that um foundation, then step two is really to start layering in you know, a lot of the interesting types of modeling that we've talked about. Um commodities so it's it's both commodities and and and metals. So like think like gold as well. Um gold, silver, etc. And these are interesting markets because there's a very like you know

## [39:34]

uh voice bespoke kind of part of the business like like you were referring to. But then there's also like you know gold ETFs which are super low latency and uh and and liquid. And so they really they start The way that I think about it is you know, markets exist on a continuum of of liquidity, right? And all the way on the left-hand side, let's say you've got like treasuries or whatever the most liquid thing in the world or or equities, right? Um and then all the way on the other

## [40:05]

side you've got um probably munis or whatever even less liquid than munis. Uh an an area that I'm actually pretty interested nowadays is private credit, which is even more Uh yeah, we could talk about that if you want, but way further that way. Um, and and then you've got things that are kind of in the middle, right? And commodities are some they kind of span a decent swath of that continuum, right? Uh, and so it will be uh, a mixture of the kinds of modeling that we do, relative value type

## [40:36]

modeling, right? As well as the more traditional low latency high frequency type modeling. And there's not a lot of people out there I think that like do that super well yet. Certainly not with the kind of platform that uh, that we have here at TD for it. So, you know, very early days there, but we're starting to build that out. And it's not very We're doing this in a in a couple of others as well. Yeah. I mean, very early days, but it's I'm I'm I'm asking about commodities because it's an area I've gotten a lot more interested in and I think especially given the Iran war. And then I think yeah. I mean, also, I think commodities

## [41:08]

trading within commodities, I think there are too few young grads curious about that. I think it's one of the coolest spaces out there and I think everyone is obsessed with quant and hedge funds and no one is thinking about, you know, oil powers basically everything. I totally agree. And in general, Ethan, I look, I can only speak about my journey what I've seen succeed. I think people, especially kid like younger people, should be running to the

## [41:38]

ugly stuff. Like all of the well-understood, easy sexy things. Like yes, there are people that make money in them, but for every one of those, there's tons of people who don't and it's really hard and and and you know, everybody kind of understands what the game is and and it look, you can have a great career in those things. I'm not saying you can't. What I find, you know, intellectually interesting is really searching for where is there real inefficiency

## [42:10]

in the world? And I mentioned earlier, it's important to know what you get paid for, right? What the markets really pay you for is reducing inefficiency, right? Um and this is this is why I got into munis in the first place cuz they were one of the most inefficient places that I could possibly think of, right? And inefficiency equals edge, right?

## [42:40]

So, yeah, some of these areas like like commodities, like fixed income, like private credit, which I just mentioned, like they're gnarly, they're ugly, they're not sexy in a lot of ways, right? But they're super important and they're inefficient. And the world deserves an answer to that inefficiency, right? And to the extent that people can come in and invent ways to reduce that inefficiency,

## [43:11]

there's tons of money to be made in those ugly corners of the market, right? So, uh yeah, I I a very long way of saying I agree with you. And I mean, I I agree, uh and I would even say on top of that. I was having lunch with a friend yesterday and we were talking and he'd graduated from an Ivy League five or so years ago, six or so years ago, and he told me that all his friends who'd done the best were the ones who

## [43:42]

did things and keep in mind, he's still very young, but they did things that peop- where people would have questioned their decision. You know, it's I think all the alpha and all the edge is in doing something where half the people will say you're a genius, half will say you're an idiot, and hopefully you're a genius, right? Could not agree more. Like if if is easy and obvious, there is no edge in it. Yeah, I think that's a general That's not just trading. There's business,

## [44:13]

right? Like, I think nowadays with, and I'll take it too far afield here, but with everything happening in in in the AI world, people have to think a lot about like what actually has edge anymore, right? Not just trading, but like business, right? Where is there actually edge in the world? And my contention is it is it ain't in the easy things. It's in the things that are ugly and you really have to develop like deep domain expertise to understand, right? Um

## [44:44]

and so yeah, I I would encourage people to to look for the ugly spaces, become an expert in those spaces such that you can be confident that you're the genius even if everybody else says you're crazy. I'm sure you've thought about this quite a lot. Can you give an example of an ugly space that a young person like myself, someone else, maybe a buddy from college, he'd see that and go,

## [45:16]

"Absolutely no way. That is the dumbest thing ever." But you, from your perspective, think maybe there's some alpha there. Well, we talked about private credit a little bit. You know, I don't want to get over my skis here. Like this is not I I don't come from a private credit background, but this is kind of a, you know, from from a uh a view from afar, if you will. Um but, you know, you've got trillions of dollars in that asset class. I'm not sure how you're familiar you are with it,

## [45:47]

probably not very much, but um you know, you've got trillions of dollars in that asset class growing at double-digit compounded rates every year. Um getting put into increasingly retail semi-liquid type vehicles that have, you know, whatever quarterly monthly liquidity. And the asset class does not trade at

## [46:17]

all. This seems untenable to me. I'm not an expert in it. I don't want to claim to know more than I know. I will say there are firms out there like um like Apollo who have been very vocal in basically this view as well. Uh who, you know, feel that um that asset class is going to start like I think the way that

## [46:47]

they've spoken about it is uh public and private assets are going to start to like there's not going to be a bright line between them anymore. Right? And I I think that's inevitable. Look at how much AUM you have in private markets these days. Not even private credit is one thing, but think some of the largest companies in the world today are still private. SpaceX is private. OpenAI is private. Anthropic is a trillion-dollar companies, right? Um and you know, the the the larger those

## [47:18]

spaces get, um I think there will need to be liquidity of some sort. Uh but it is an ugly ugly problem. Right? And you know, I'm not sure how much detail you you you want to go into here, but you know, if you if you want to like what is a what is a private credit uh loan or an instrument? I mean, they don't even have CUSIPs, right? There's no symbols. Uh it's basically a thousand pages of legal documentation. Right? So, if you want to transact

## [47:50]

I mean, like they do occasionally trade, but what it looks like is somebody going through a thousand pages of legal documentation and Excel spreadsheets of company financials and trying to come up with the correct value. Right? And you can imagine that there's a lot of inefficiency in that process. Right? It's a lot of ugliness. Huge AUM. I would predict that you will see

## [48:22]

changes in that space. And do you think LLMs will lead to a big portion of uh will allow people to scrape up a good chunk of that inefficiency, you know, make a market for it? Basically, I would say increase the size of the pie for everyone. What do you think? Well, the pie doesn't exist today, really. There is no trading, right? They will create They will bake the pie. Yeah. Yeah. Um I think LLMs are a necessary, but not sufficient

## [48:53]

condition uh to enable trading. There's also like a again, a very ugly like settlement and clearing part of it. Again, these are worlds I am not I don't want to overclaim my own expertise, but um you've got to figure out like some way to do kind of seamless settlement and clearing. Uh you've got to figure out how to reduce the kind of due diligence friction uh of going through all those documents like like I mentioned. Um you've got to have participants that

## [49:23]

want it. Right? And I think that from my understanding as an outsider, there's some players like Apollo that really do. There's other players that don't as much. They view the lack of trading as kind of a feature rather than a bug. I think that's somewhat of a questionable view. But um I I think it's I think some innovation in this space is kind of inevitable. I I I think even again, I'm I'm not a I don't want to speak for regulators, certainly, but um

## [49:54]

I think that regulators are keenly aware of the growth in this space and the opacity in how these things are valued and the lack of liquidity. I think there'll be some pressure from that angle, as well. So, you know, look, in a lot of ways, I think history doesn't repeat itself. History may not always repeat itself, but it often rhymes. And you know, 25 years ago, people would have said munis would never really trade, either, right? And and now they do, and it's for a lot of the same It's

## [50:24]

usually a combination of technological change and regulatory change that push markets towards efficiency and transparency. And they really only go in one direction. They don't go the other way. Right? They go at different speeds. The ultimate ending location is not always the same, but they only go in one direction. Right? I would predict that you will see movement in that direction in that asset class. On trying to participate in the

## [50:58]

in making unsexy markets more efficient, how do you even try to participate in those things when the option isn't technically on the table or available? And I'll I'll give an example. Um you could have said the same thing, and I'm sure there were people who said the same thing about cryptocurrencies in the late 2000s, early 2010s, right? But you're a person there, and barring building up your own trading firm or that or exchange, you can't really

## [51:30]

participate in that. Um how do you do it for, you know, I guess this is a a general question about how to actually approach being a part of these rising tides, and this specifically is for making inefficient markets more efficient. How do you participate when those options aren't on the table right now? It's a good question, you know. I think you could generalize that question to how do you get in

## [52:02]

early in inefficient places in business in general? Um and I think there is a bit of a distinction between the answer kind of in the general like I'm forming a startup to do something cool space and in finance because finance is so regulated and institutional. So, it is a little bit different, I think. But, in some ways in some ways it's not. So, okay. Um in

## [52:33]

if you want to start uh you know, whatever, an AI startup, uh you you can kind of just go and try to do it, right? And it will be really hard like any new thing. Um and your success will be largely a function of your ability to w- will your view of reality into existence, right? And it's really and it it's you got to nail a bunch of a million little details, right? Um that part of it is equally true in finance, right? Like

## [53:05]

you've got to be able to manifest the reality that you that you think should exist. And there is no playbook because if there was a playbook, it would have already been done, right? It's you just got to be really stubborn and and and and figure out the steps to get there. Um I will say in finance, it is a little bit different because if you walk into BlackRock with no track record, like they're just not going to talk to you, right? Um so,

## [53:38]

I think in finance like you probably Look, I can speak about my my background. This is how I went about it, which I think is kind of the way that it generally works. Which is um I was very lucky to get put in into contact with uh the founders of of Headlands back in the day. And you know, they had a track record already of creating this kind of change in other asset classes. They were at

## [54:08]

Citadel, right? They were Yeah, they've done some They've done some really cool things. I go to their background, but yes, uh one of them built the options business at Citadel. One of them was more involved in the equity business at Citadel. Uh one one of them uh was the CEO of Island ECN way back in the day, which is way before your time. It was one of the It was one of the first electronic equity trading platforms back in the day. Um ultimately got acquired by through a string of acquisitions by Nasdaq. Um so yes, they've done some some really cool stuff. And they had a vision for

## [54:41]

how the same themes that had driven markets to evolve in equities and futures would play out in fixed income. But it was still so early, right? And I got the opportunity to work with them and and and I jumped at it, right? Um and so they provided the platform and kind of the the gravitas uh to begin the journey, right? So that kind of opened the door. Uh

## [55:11]

but we still had to We still had to walk through it, right? And um you know, the way that you build any new thing in the world there is not a recipe for it. It's It's uh It's difficult and the stubborn people win. Um and and you've got to be willing to push through more [ __ ] than anybody else. Um and you know, that part I think is true in in business and in finance. In finance I I do think it's it's important

## [55:42]

to get either have some experience such that you've built up that gravitas yourself or to be able to kind of join a a platform where um you know, the platform can open those doors for you. What did you learn from working for out with those guys at top firms, been in the space for a long time, and then trying to build out new operation. Doesn't sound easy, but sounds like they were top performers.

## [56:14]

Any specific things? Many things. If I had to distill it down, and it kind of touches on something I was talking about before is you know, what when I'm when I was your age, when I was first getting into the industry, I think I had this view that you know, somewhere kind of in the heart of any successful trading

## [56:45]

organization or group um or team there was some little bit of magic if you will, like some really fancy formula or, you know, trick or or alpha or what have you that was jealously guarded and like that was where the money came from. Right? And I think one of the biggest things that I learned from from working for the guys at Havens

## [57:16]

is there is no magic. To the extent that there is any, it is in a group of really really talented and motivated people uh coming together and grinding through years of really difficult, tedious ugly, to the point that we talked about earlier details

## [57:46]

forever. And yes, those people are smart and talented and we use um you know some interesting and fancy tools in terms of machine learning, etc. But, that's table stakes. That doesn't really differentiate. Everybody has those tools. That doesn't differentiate anybody, right? Um what really differentiates great teams, and again I think this is true of businesses as it is in trading, is one having a great top-level vision and philosophy about like the way that the

## [58:18]

world should be. Or like some what what is different about the way that the world should be than the way it is today? And and why is your view correct? And then just an unbelievable dogged relentlessness to make the the world that way, right? And it never feels great uh as you're as you're building it out. In fact, it often feels terrible. It often feels like you're losing every day, right? Um but

## [58:49]

uh you know, you you you keep keep chipping away at it and uh every few months you've you stop and you take a breath and you look back and you you realize we've actually made a lot of progress, right? And then you put your head back down and you keep grinding, right? And you know in some ways I I find that to be um kind of a more empowering view of what success looks like, right? Like magic is ineffable. I don't How do you find magic?

## [59:20]

Right? But, putting your head down and grinding I could do that. I I think that's, you know, that's how those guys built those businesses over the years. It's what they instilled in in us. It's what I try now to instill in our team. And it's it's worked it's worked it's worked well for us. I love that picture. Like I absolutely love it. And I mean I wouldn't knew I wouldn't even put myself close to people like that, but even with content

## [59:51]

um I mean I remember there's a time a couple weeks ago. You're basically the Ken Griffin of content. What are you talking about? um but I you know, I I was sick very sick. I had to edit a podcast. I had to do the I you know, like use some clips for the intro. um and I had yeah, I had some personal stuff happening as well. um and I was like, okay, let me get it done. um and I and I get the job done. I'm on my laptop work on the Sunday. um

## [1:00:22]

I check my laptop on Tuesday morning. um and it's not turning on. And so I go to the Apple Store and I show them you know, my laptop just stopped working all of a sudden. They take a check on it. And actually on the way to the Apple Store um you know, I had went to one wasn't available so went to the other cuz I needed it to to get this done. And uh they tell me you we know like you know, they take a look at the at the device. They tell me it's broken. We know you

## [1:00:54]

didn't do anything to cause it to break, but we can fix it for free. So that's the good news. Bad news is you're going to lose all your files. >> That's all right. And I was I can't remember in the moment I was like are are you are you serious? I just I you know, all that work was was for nothing. And then I realized um that's just part of the game. Right? If you want to participate in any game and you want to be good at it There're going to be things like that will happen. You might as well just

## [1:01:26]

play the game. So, I bought a new laptop. I returned it, you know, a week and a half later. Um but I bought a new laptop. Got the thing done that day. Uh still sick. But I was actually felt a lot of comfort and joy in that because it was like, "Okay, this is just how it feels like." And if you're fine with that, then it's fine, you know? Success is the byproduct of a great process. I I I I looked at I'm a

## [1:01:56]

a a big sports fan. I I look at people like, I don't know, like LeBron James was becoming huge as I was as I was growing up and you know, you look at a at a at a guy like that and and and or a Steph Curry or people like that and you listen to them talk and it's all about the process, the process, the process. Right? Um and if you need the ego boost of success in order to keep going, you you won't make it. Right? Like

## [1:02:26]

you've got to be able to not just tolerate, but almost relish the difficulty. Because again, if you were doing something easy, there would be no edge in it. The reason that there's edge is that is that it is hard. Right? And part of what distinguishes those who are successful from those who aren't is the ability to like rel- another another uh good

## [1:02:57]

um reference point here is uh Jensen. Jensen Huang. You ever heard his It was like maybe like a year and a half to years ago. He is a great clip. It's on YouTube. You could you could play it. Um where he was talking to a bunch of uh I think it was Berkeley graduates, so- something like that. I forget which school. Uh and he was like basically he was like I I wish upon you great pain and suffering because pain and suffering is really the only way uh to

## [1:03:30]

to get to to to get to success. Right? His point was he he talks about uh resilience. Right? And resilience being the maybe the main ingredient in those who succeed versus versus those who fail. And don't get me wrong. Look, like yes, you have to be smart. You have to be capable. You have to have the technical skills. You right? Like you have to have the deep domain expertise. But that part is just table stakes. Like that part is just a given.

## [1:04:00]

Right? There's tons of people that have all that. Right? Given that bar what separates people I think is just refusing to let your losses defeat you. I love that and I love applying the concepts in investing to life. So something and I'll give an example cuz I was on the phone with my brother the other day. And you know, I was thinking about the concept of risk premium and uh

## [1:04:31]

getting excess return gaining yeah, getting paid to take on risk that others don't want. Sure. And I was saying, you know, if you were to apply that on a personal level I think being happy to look like a fool yields enormous benefits. And it's not even a real risk, you know, and that that's the Mostly your ego, but who cares about your ego? Exactly. And I love you these you know, there's this hedge fund

## [1:05:01]

manager who's who's now become a mentor of mine and one of the ideas he likes to you know, he likes in stocks or continuous he likes to see in the loss the velocity of the improvement in fundamentals. He likes to see that that's increasing. And he says, "You look at Palantir when that velocity of of the earning, they keep beating it." Or Nvidia, they keep beating it. He was saying that, you know, and I think there's some momentum and grin within that, but I think it it is also a a pure indicator in a sense. And he was telling me that he likes applying that to people

## [1:05:32]

as well. So, you see you see a guy, and he's not the best. He's definitely not the best. But you just see that every week month he just somehow he just keeps improving. And And his rate of improvement not is not only fast, but it sometimes it increases. He says, "Watch out for that guy." And when when when he saw it when he told me that, I started seeing it in people, and I was blown away. I thought it was magic just seeing, you know, this some guy, you know, from high school, and he just every single month, like you're just blown away by the guy.

## [1:06:05]

Totally. I mean, maybe an imperfect comparison here, but um you know, we do a lot of of recruiting, obviously. It's like probably the biggest thing we spend our time on is is hiring and retaining the right people. And I'm not going to say that the way that we've gone about it is the only way that one could go about it. Um but this was kind of related to Jensen's point as well. I mean, he was talking to I think it was Berkeley or some great some amazing

## [1:06:35]

school, right? Um and those those kids, I mean, you where I I don't know where you go to school. I You go to Columbia? Like you you're super smart, right? Like unbelievably talented, the the best of the best. Um but his point was often people that have only ever seen success have very low resilience. And that actually is a negative indicator, right? And it turns out that we and we try to hire from everywhere, we often end up hiring uh people that have come not from like the MITs and the Harvards and the

## [1:07:08]

uh you know, the the the Berkeleys of the world. Not We have hired some of them, but we've had, I think, the most success with the kids that come from, you know, a good Big Ten school, but have like a massive chip on their shoulder. And are just like, "I will not be outworked. I'm pissed I didn't get into MIT. I will not be outworked." Right? And like that DNA, I think, has uh at the least worked worked well for us. But I think it hits on some of the themes that you're talking about.

## [1:07:38]

On hiring, are there any things that you look for that people wouldn't normally look at? Like are there any counterintuitive or traits that you can see? Um and if you have an if your answer is generic, that's fine, but I'm curious if you have a differentiated view on that that you think others could could gain from. >> I think maybe we do. I mean, maybe it's I think it's differentiated in compared to a lot of the world, maybe not to like all of all of trading, but

## [1:08:09]

um the way that we think about it is uh the we're really trying to hire the same person over and over again, but we will never find that person because they don't exist. And so we make compromises and we try to train train them into that person, right? Who is that person? That person for us is somebody who combines uh a set of traits that are very difficult to find in the same person. So, what would those be? Those would be um

## [1:08:42]

number one, great uh business context. So, like deep understanding of the markets that we're in, so whether it's munis or fixed income in general or commodities or whatever asset class we're talking about. Number one. Number two would be great software development um software engineering capabilities, right? And we don't care so much about language as much, but just a great software developer. And then number three would be great stats, math, machine learning toolkit, right? And then all of that, of course,

## [1:09:12]

is you could tell by the way that we're talking about it, the given is an absolute killer from an attitude perspective, right? Um that person is a unicorn. In our experience, I think the closest we've ever come to hiring somebody with has been somebody who had maybe two and a half of those three legs of the stool, right? Um and then we try to train in the the third one, right? Um it's very difficult to to

## [1:09:43]

find people like that. I do think actually AI might be changing this picture a bit cuz it kind of collapses some of those roles down into each other a little bit, very much in the early in the early phases of that. Um but yeah, we we kind of look for that unicorn. And then people, of course, look in practice end up specializing, you know, if you're great at software development, you're probably going to be more of a software developer. If you're great at trading, but you don't really you you only know a little bit of Python, like you're probably going to be more on the on the trading side, but we don't put bright lines between the roles. In fact, we don't really have give people like roles or titles.

## [1:10:15]

Everybody's just sort of somewhere on that technical quantitative trader continuum. And the ideal is you want everybody to have that entire cross-sectional skill set. We find that it is much more efficient to do it that way than to have like your silo of traders over here who really know trading, but can't really understand the technology. You have your software developers over here who are great at C++, but don't really know about trading. Um when technology is the business and the

## [1:10:46]

business is technology, you need your personnel to reflect that, right? And so we don't want to draw lines in between those parts of our business. So we We have a bit of a unique kind of a hiring profile profile, I think, compared to a lot of places. What do you say to the person who sees all the new models, the GenAI models, they're the LLMs, and not just says, "These models are improving so fast, I'm screwed." But says, "I'm reasonably

## [1:11:17]

smart." Okay, let's say like I'm reasonably smart cuz I have a lot of friends who who who think this way. I'm reasonably smart. I would say I'm say 90th 90th percentile in math, stats, whatever it may be, CS. Um but feels like the bar for that talent to be valuable, well, you know, the bar for for talent to be valuable is going up and up and up every single year. And so they're kind of forecasting into the future where um one elite 99th 99.9th percentile guy

## [1:11:49]

with an army of agents could theoretically, and please disagree with me if Please interrupt and disagree if you think this is wrong. Uh could beat the, you know, 10 90th percentile guys even if they work really hard. Um what are your thoughts on that? Like how would you how do you navigate that? Do you agree or disagree? First thing I would say is I think the world is trying to figure out the answer to your question. Like we're in the bottom of the first inning of this whole evolution with AI, right? So anybody who speaks with

## [1:12:19]

uh perfect certainty on any of these things is is lying to you, right? We're all trying to figure it out, right? So I can give you my view. Um but it it's it's necessarily an early uh kind of guess, right? I think that AI does change things um materially. Um what it doesn't change is what makes people successful. Like I

## [1:12:52]

think what you got to do is figure out what are the most important skills in your desired area of of work, which today, I think in basically every field, AI is going to be one of those skills. And you've got to go make yourself the best at that in the world. Right? Um you've just got to become better than almost anybody at it. Right? And how do you do that? You just become obsessed with it. And then learn how it works better than it better than better than almost anybody. But I don't I mean

## [1:13:22]

I think implicit in your question is that there's going to be just like far fewer jobs or something like that. Um because in absence of that point, like I think what will happen is just, you know, like everybody's skills will change, but like 90th percentile is still 90 you know, you're 90th percentile AI enabled, you're still 90th percentile. Just the 90th percentile person can just do a whole lot more than they could before, which means they should have get paid more. Right? Um I I don't I don't think at least in the

## [1:13:53]

the short term that especially young people should be afraid of this change. I think they should be thrilled by this change because they have the opportunity you know, people who are have been around for a while you know, people hate change and they're never the first to adopt anything. Right? Kids coming out of colleges these should run circles around you know, people my age or or or older than me who

## [1:14:26]

have been doing it the same way for forever. Right? And I think that's an enormous opportunity. I think companies are going to be dying for talent that actually knows how to harness what's happening in AI and you know, it's changing. We're in a world where the the world is doubling every 3 months. Right? Like normal people in normal jobs can't keep up with that that that pace. If you look on you know, you look on Twitter and you get the

## [1:14:57]

sense that like everybody knows all this stuff and everybody is up to date, but if you go talk to actual people in real companies, most of them don't know anything beyond like chat GPT. Right? I think there's an enormous opportunity for people who are really really good at this stuff to have uh really impactful um roles within within within companies. I wouldn't be the only way that I would be afraid of it is if I didn't want to put in the work to be great at it.

## [1:15:27]

But for for you know, a kid coming out of college who's willing to put in the work to be really great at being AI native, I think the demand for that skill set's going to be much much higher rather than lower. 100% and I think obsession in any regime leads to victory. Thank you, Matt, for coming on the pod. This was This was awesome. Thanks, Ethan. Really appreciate it.
