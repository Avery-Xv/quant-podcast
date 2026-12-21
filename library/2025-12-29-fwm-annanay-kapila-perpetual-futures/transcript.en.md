# Flirting with Models S7E24 — Annanay Kapila: Perpetual Futures Everywhere and All the Time
**Source**: https://www.youtube.com/watch?v=jtTl_QKxyq4  
**Speakers**: Corey Hoffstein × Annanay Kapila (ex-Flow Traders/Tower)  
**Caption source**: YouTube auto-captions (no manual subtitles)  
**Last timestamp**: 1:05:44  
**Chunks**: 128 (~30s each)  
**Total words**: ~13,941  

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content (Corey usually asks questions / introduces; guest gives detailed technical answers).

---

## [0:02]

Okay. Are you ready? &gt;&gt; I'm ready. Yes. Let's do it. &gt;&gt; All right. Three, two, one. Let's jam. [music] Hello and welcome everyone. I'm Corey Hoffstein and this is Flirting with Models, the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy. Cory Hoffstein is the co-founder and chief investment officer of Newfound Research. Due to industry regulations, he will not discuss any of Newf Found Research's funds on this podcast. All

## [0:33]

opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of Newfound Research. This podcast is forformational purposes only and should not be relied upon as a basis for investment decisions. Clients of Newfound Research may maintain positions and securities discussed in this podcast. For more information, visit thinknewfound.com. In this episode, I speak with Anan Capill, founder and CEO of Cufex, a 247 centralized perpetual futures exchange

## [1:04]

for [music] traditional financial markets. Before founding QFX, Anan worked at Flow Traders and Tower Research, where he was introduced to highfrequency trading and market microstructure in both crypto and traditional markets. Insights gleaned during these experiences led him to the conclusion that the perpetual futures model applied to traditional so-called realworld asset markets like equities was an inevitable future and one he wanted to build. In this episode we discuss the ramifications of what that

## [1:35]

world looks like. First we discuss what perpetual futures are and their distinguishing characteristics from traditional futures. Then we discuss how perpetual futures can work in markets like singleame equities where the underlying do not trade 24/7 and have unique features like corporate actions, opening and closing price auctions and limit up limit down bounds. A consistent thread throughout the entire conversation is risk management. When leverage is your key feature, it is

## [2:05]

important to think long and hard about how and when liquidations might occur and the safest way to process them. Finally, we discuss why Anan believes perpetual futures will succeed where spot tokenization has failed and his view on the current regulatory landscape. Please enjoy my conversation with Anane Capilla. Welcome to the show. Excited to have you here. This is going to be a little bit of a different episode than some of the ones in the past cuz we're going to talk

## [2:36]

a little bit about a mix between market structure and regulation. I think we're at a really exciting intersection of where traditional markets are headed and if I can be so bold, something that traditional markets are taking from the world of crypto, whereas I think in the past you've seen it vice versa. So really excited to have you on the podcast and thank you for joining me. &gt;&gt; Thanks for having me. I think you summarized it perfectly. I think it's a very exciting time to be in financial markets. Probably the most exciting time since the dawn of like API trading on

## [3:08]

life which is a few minutes walk from me here in London believe it or not was the first exchange to do API trading and yeah looking forward to cracking the nut open on this one with you. &gt;&gt; Now before you started your entrepreneurial journey you were working at Flow Traders and Tower Research which are two firms that are really sort of always competing at the edge of modern market micro structure. I'm curious what you saw there, especially around how exchanges operate, how the world of market micro structure works that ultimately led you to this insight that

## [3:41]

sort of a crypto style centralized exchange for I don't want to say traditional futures, but perpetual futures in traditional markets might actually be the future of futures architecture. working as an HFT quant, right? You really have like a unique view, maybe even better than the exchange into how an exchange actually works because your entire job is to get orders from your system through the exchange and back as cleanly and as fast as possible and as

## [4:13]

reliably as possible cuz sometimes you're doing like half the exchange entire volume by yourself. So I started flow I was doing crypto there then I moved to tower where you know I was doing much more technical things especially on the crypto side and then the genser happened SEC happened Biden happened and there was some lashback against different American firms trading crypto especially out of the US tower is an American firm so there was a famous blue article where it was like trading firm AB and C are listed in a lawsuit SEC versus you know trading firms ABNC southern district of New York and I got

## [4:43]

moved to traditional assets and it was almost like changing job cuz it was like a totally different industry and I I if I had to summarize it in a word, it's like intermediation. So in a traditional exchange which has evolved from traditional market structure, the exchange used to be a pit where guys would scream at each other as mostly guys those days and mostly still is. And then you had the clearing houses which were basically the ones that would track all the orders and then brokerages which is just like representative on the pits for guys who couldn't make it to the pits and securities legislation especially in the US commodities

## [5:14]

exchange act while securities and futures regulation basically recognized the structure formally and they said you need to have separate structures for all three and coming from a crypto world that was insane to me because basically I saw the efficiencies that you could achieve if one company did all three of these functions. The exchange knows how much risk is actually running on its book. It knows how much is able to be liquidated any one time. Be much more capital efficient. It doesn't have different people talking to each other once a day asking to post variation margin and is scared of what happens in

## [5:45]

the next 24 hours that person lose their position. Basically, I saw that the crypto style of exchange was able to offer all these cool things like there were 24/7. There were like very little operational work that had to be done. Capital efficiency was much higher. So, they could offer a lot more leverage. could trade Binance, Bitcoin for like 100x even though it's way more volatile than Tesla which I going to do on 3x on Robin Hood right now. I learned that basically these choices are basically design choices the exchanges made particularly around the way they do margin management and margin calls and liquidation and tear-ups and ADL and all these things and that the US approach

## [6:17]

the approach that's traditional in the US I shouldn't say it's the one that's like written down explicitly in legislation basically says that you can't offer too much leverage because all these intermediaries are kind of relying on each other to not go bankrupt by offering too much leverage because they have to put up capital in case these intermediaries go bankrupt. So this cryptostyle architecture is able to offer leverage efficiency. That's something institutions and retail both want. It will offers 24/7. We'll go into I imagine in a while into why 24/7 is so important. Our UX is way better for

## [6:48]

retail. The APIs are friendlier for people who aren't necessarily guys with 10 years of C++ experience. And per themselves are very interesting because they recognize the fact that again people are mostly just trading for capital efficiency and leverage reasons, right? That's why they trade futures. The only reason you would have futures expire is if you're a farmer in the Midwest or the US and you know you need to sell your crop before it harvests. That's where futures were made. Now why does ES S&amp;P mini futures on CME the most

## [7:18]

liquid futures contract in the world trades $500 billion a day? Why does that need to expire on the third Friday of the month? It's not being harvested. So all these design choices were just made in a more modern era where post the advent of retail trading and post average of large institutional trading. And I just couldn't figure out why no one had bought this exchange to traditional markets cuz people are trading for the same reasons. You know farmers a small percentage of US futures markets now in commodities and that was the dawn of the idea basically. So if I take you at your word that for markets

## [7:51]

without physical delivery the per maybe is a superior product design. Why don't you have exchanges like CME or ICE who are the incumbents actually adopting this new product? Like obviously they have all the volume and they have all the incentives in the world to keep the volume in their existing product but why not you know sort of self vampire attack for lack of a better phrase. What's preventing them from adopting this?

## [8:21]

&gt;&gt; Yeah I would say exchanges historically are not great with change. They don't like to piss off the market makers who already making a lot of money there. Lots of examples of this in recent past. You know, URX tried to UX had a rather insanely large tick size for example for his Euro stock future which means that cost of retail is just like always really high like if you cross the spread it's just always like one tick wide they tried to reduce the stick size reversed in like a week. So exchange are generally very hesitant. Also making money on the role and the HFTs were keeping the exchange alive and making

## [8:51]

money on the role. You know I estimate certainly somewhere in the range of like 2 to10 billion a year is lost by institutions who are basically holding a futures position that they want to hold for longer than the expiry and they have to sell it and then buy the next one before the expiry and you know used to make money at that with both my previous firms. There's no incentive for like the current system to like go ahead and do it. The other aspect I'd like to point out is like the intermediation right. So large incumbent exchanges like CME and ICE have pigeon holed themselves into the kind of old school US structure of markets where they not only have an

## [9:23]

order book which is the exchange but also they control the clearing and they control the brokerage and they have multiple other brokerages feeding their orders into their exchange. Now if somebody like it happened with FTX before they blew up tries to kind of put a proposal to the CFTC saying like hey we think this structure is outdated. Can we do something about it? Well, that's a huge edge the CME has because in order to compete with the CME, then you need to also build up this network of brokerages. So, it's not just your own business, but you have to worry about other businesses as well. So, they would rather keep things on the same term because they're the biggest cog in the

## [9:53]

machine. They don't want to remove the other cogs. They don't want to go into single gear mode. They want to keep that mode for where it is. And this is the easiest way for it to do them. It's not through innovation. Now, &gt;&gt; so perpetuals are something that folks who have been trading in crypto will be very familiar with. Not all of my audience is necessarily crypto native or cryptofluent. The concept of perpetual actually, as far as I can track, comes from the world of traditional finance. There are some research papers on it a long time ago, but it's been implemented a little bit differently than the original papers. I think actually Schiller wrote one of the

## [10:24]

originals. The original papers sort of inspired. Can you talk about at a high level what makes a perpetual future distinct from standard expiring futures that most traditional finance operators would be accustomed to? I mean there's a great little white paper on this from Paradigm way back from 2021 by Dave White. I think basically you can view a perpetual as a auto rolling without any fees future that expires every few hours or something like that. If you don't know what a traditional future is that you should already have a pretty good idea

## [10:54]

of what this thing's trying to do. If you don't know what a traditional future is, basically it's like a contract. It's a piece of paper that over a predefined period of time, like an hour or 8 hours or something, you just track whether this contract generally traded at a premium or a discount to the underly supposed to track. And then if it traded at a big enough premium or discount, say it was trading at a discount, you pay the guys who are long from the guys who are short a certain amount of money. And basically, this money is just incentivizes people then to go long because they think, oh, if this thing

## [11:25]

continues to trade a discount, I'll get paid if I go long this contract. And that buying pressure will move its price back in line to the underly. If you haven't heard what futures are before, this seems like the most logical way to build a contract basically to track an underlier. And then you have to question like why do futures exist? Why do they have this? Cuz the reason they track their underlier is actually not trivial. You have to start thinking about how you would arbitrage it and no arbitrage conditions. And the answer is really that this was built with leverage trading in mind and futures kind of fell into the realm of leverage trading by means of an accident. For institutional investors, PERPS might

## [11:57]

sound a little bit like an OTC swap. So maybe functionally, what's the difference there between PERPS and an OTC swap? And what do you gain or lose by making PERPS an exchange traded instrument versus say a bilateral one? &gt;&gt; I would agree with you there. I think an equity per the type we list on QEX or the type that are being listed in a few other markets around the way are very similar to a swap that can be traded over the count of the bank. Generally there's this trend of electronification of markets right like there are still a few use cases where people want to trade

## [12:27]

over the phone with their bank it's generally because they don't understand the underlying tech of an exchange to connect to it directly the advantages are obviously numerous right like so by making it exchange trade instrument you've now standardized the contract type so all the liquidity that wants to trade this thing can trade it pulled in one place simple marketplace economics right like if you take all the people in the world who want to transact one type of thing here let's say it's leverage exposure on Tesla You make that into one standardized contract and you put it in one physical place in space. All those people can find those people over there. So just

## [12:57]

like you know we saw first FX then equities now recently kind of government debt and even credit kind of finding its way from over the counter broker markets over the phone onto electronic trading venues. I think we're going to see the same thing with swaps. And if you are institutional listener then yeah per just exchange trade version of swaps. &gt;&gt; We can get philosophical for a moment. What do you gain by eliminating the expiration element of futures? Or maybe to use your own phrasing, like making it expiration every hour, every couple

## [13:28]

hours. And what do you lose? Is there a point at which not having a defined settlement introduces new frictions or risks that traders underestimate? &gt;&gt; Let's start with the gains first. So gains are I've seen this myself. Basically, if you have a bunch of futures that expire at different dates altering the same product, what happens there is a fragmentation of liquidity. So, if I am somebody who wants to trade oil, let's say, I generally just want to

## [13:59]

do that. If I'm trading for leverage, which is you most of the traders of oil, most of the open interest on oil futures market, I generally just want to do that on the most liquid contract. Okay, there are now three contracts that are liquid on oil. What that means is the market makers who are market making those contracts have spread the capital they can use for market making across those three order books. So if I just execute on one of those order books, I will not get the best possible liquidity. I will need to do some smart execution. I'll need to hit all the order books at the same time. It gets more messy and then kind of zooming in more towards what happens close to expiry. There are a lot

## [14:30]

of issues with on CME most commodity contracts for example are physically settled but most people are trading them don't actually want physical settlement. So as they get closer to expiry what you have to do is you have to sell the contract or you know if you're long sell it. If you're short buy it close your position basically and then buy the next one. Every time a trader trades in that market they incur a cost. So the cost is in the spread the cost is in fees. The cost is in the fact that they even have to set up a system to do this automator or they have to hire a guy to do it. And that cost is just directly born as P&amp;L

## [15:03]

both for the exchange as fees and for the market makers and spreads. And in particular, I think you know people who work in HFT will understand this. These are perfect conditions for high frequency trading. When you have a ton of very dumb and very forced flow that has to go into the market, execute into the market, models go crazy. they become way more accurate and you can predict flows and even use that to one of a better word frontr run some of this flow right like you can package it in different ways so that it sounds more and more compliant but effectively what you're doing is you're saying hey I think a bunch of people are going to sell the front month oil contract and

## [15:34]

then buy the next month one say after roll their position let me get ahead of that let me preedge for that so all those things you gain you can't do any of these strategies basically if you're in per space because there's no expiry there's no fix point that people are forced to trade at what do you lose you have to get philosophical now so yes if you're a farmer you don't have a crop to deliver on harvest. So, you do lose that. I've heard people saying that, you know, the use case for perpetual options is like a little bit tougher. I would say it still makes sense that options have an expiry because of kind of the nature of the product that they're offering. And then basically for high

## [16:06]

frequency trading firms, it's a little bit easier to kind of cross margin if you know they have an options position and they have a future expiry at the same time. That being said though, most equity option or even you most options volume in general in the US now is on zero day expireies and generally futures expire monthly or every 3 months. So most options volume is not actually even coinciding with future expireies right now. So it would be a very small winning and your HFTs can generally work out how to margin their positions properly so that their options positions are hedged with corresponding futures. But yeah, that's like a small use case I can think

## [16:36]

of. I really had to rack my brain to think of answers to this question when you posed it to me. So that's another one. The perp [snorts] funding model is incredibly flexible. In theory, you could trade per non-tradable underlying and you can do that with traditional markets, too. But to the point you made earlier, a lot of the relative pricing between traditional market futures and their underlying is an arbitrage condition. And that's doesn't inherently have to be true with the crypto model. But I'm curious, even

## [17:06]

with all this flexibility, are there places where using per fundamentally doesn't make sense? Are there markets that really per should not be traded on? &gt;&gt; Yeah, absolutely. I think one way to look at it is like you generally should not put derivatives anywhere where the underlier is the liquid. It's kind of annoying because Schiller's original paper made per in order to kind of be a more robust derivative contract where markets are illquid. But I think

## [17:38]

Yoshilla's original paper was talking about the housing market. It's quite hard to manipulate the housing market. Generally, if you have a kind of low friction market which is also illquid, it just means it's manipulable. So any market like that it's relatively tough to put per on because there's the risk of market corners or all these kind of like manipulative strategies basically that can lose people money and then yeah again they do it on the funding rate in this case which is a little bit different to how they would do it on futures but there's lots of kind of examples of this happening in the past especially in the US where people have

## [18:09]

cornered you know there's this hilarious onions corner which happened which led to a law where they banned onion futures trading where somebody bought like all the onions in the Midwest or something. So you shouldn't list per on onions. Let's say that's one. I think also people are trying to list per on preipo, pre ICO assets with no underlier. I think that is also tough. Then really you have to ask yourself, are you even listing a per because it's not really a derivative on anything. It's just kind of a contract that trades freely without being tethered to anything with the hope that one day it will settle at the price

## [18:39]

of some underlyer. So I think if you list a per on a stock long before its IPO, Silicon Valley company that's just raised at series A or series B, then you also have to kind of wonder about is this basically just manipulation. Is it effectively a security rather than a derivative at this point? Because the the settlement of the derivative is just so far and so unknown into the future. You know, you can list all these contracts, but you're going to come into problems with manipulation and then you know, people are going to be upset that their contract doesn't work as expected. And that's where it's best to kind of

## [19:09]

stay back. I think corresponding to this, all these things that I've spoken about right now, like onion futures, like random illquid commodities, stocks that are really really early and really far from the IPO, people even want to trade those, right? Like if people did, they would probably be markets for the spot themselves. So those really are manipulable and kind of not clear to me they would have product market fit even if you just kind of move them to a per side anyway. Well, you set me up really nicely here because we're going to spend the rest of this conversation trying to draw the line and distinction around how much

## [19:41]

liquidity is necessary for a per contract to work. And specifically, we're going to be talking about per equities where equities aren't trading necessarily 24/7. They're not trading over the weekend. But you are introducing QEX as a new exchange in which people will be able to trade PES on equities. So maybe first before we get into the rest of the conversation and discuss and push and prod on the limits of where this works and some of the design constraints we need to think about maybe you can just set the table with what is QFX what are you hoping to

## [20:12]

achieve QX is the first 247 trify only crypto-like centralized exchange on traditional assets so US equities indices commodities and FX we have been building it for around 9 months we have a solid team all from kind of traditional for HFD backgrounds and our aim is to bring all the efficiencies and trading UX experience improvements to the traditional assets world. We want trading both for institutions and retail

## [20:42]

on QEX to feel like it does on Binance or Hyperlquid, really easy to trade programmatically, very very good UX, very good capital efficiency. And we think the market in traditional is just so much bigger than in crypto because you know you have all these institutions and large companies that trade trfy for like real business reasons right it's not just for speculative reasons not just for profitm reasons and the markets are much more mature so that's us as QEX we launched uh early in December soft launch so we're just letting initial

## [21:13]

people on our wait list on but you can join our wait list qfx.comwaitlist get your place in line and yeah hopefully over the next couple of months we'll have everyone on that once we and grow from that. &gt;&gt; In our precall, you argued that if you didn't offer 24/7 markets, someone else would. And I guess my fundamental question is, is that something we should be aspiring to? Should we want 24/7 markets in equities or commodities or other markets where they don't currently

## [21:45]

exist? &gt;&gt; It's less about what we want and less about what the market wants. I guess if there's a large macroeconomic event back at at YC when we were writing the initial code for it there was like a huge spat between Trump and Elon on Twitter like Doge got shut down and you know all these things they haven't been friends since now what moves whenever such an event happens at the moment the only that's open and liquid and big is Bitcoin right and Bitcoin dropped like 7% that day I think and then the market opened down and that's a very reliable indicator by the way is like if Bitcoin

## [22:15]

moves more than a couple percent in one direction over the That's like a very reliable indicator now whether the US equities market is going to go open up or down versus the Friday close. So are we happy with that? Do we want this completely untethered unknown relatively useless asset to be the barometer of the macroeconomic situation in the world? Do we think that there is demand if people are moving Bitcoin, people are trading Bitcoin on news like this, do we think they would rather do it on equities which are more fundamentally tethered? Would they

## [22:46]

rather trade Tesla on this news? Would they rather trade XAI, let's say, on a pre-IPO hook? To me, it seems to be the case that people would rather do it that way. And I think when you have the ability for markets to be open continuously, so you know, going from 24/7 to continuous trading, you also allow the market to find its price as and when it should find its price. And that really improves capital efficiency on exchanges as well. So if you're a broker, right, Robin Hood, and you are

## [23:16]

long Tesla, let's say on leverage on margins, you borrow money from Robin Hood, I think you can go up to 3x level long on any US equity. The problem if I shut the market down over the weekend is that the market could open substantially up or substantially down on the Monday. And now basically Robin Hood is on the hook for your losses. If the market's open 24/7, then the price will have moved down or moved up through your liquidation price at some point. So there's a very smooth price action. Okay, it might go quite quickly, but in

## [23:47]

exchange terms, which can liquidate you in microsconds if it's matching is built properly, they can still liquidate you and your account could still end up without bad debt. You can still have some money saved. You can be liquidated well in time provided the risk controls are correct on the exchange side. And that would not happen on the Robin Hood case, right? like some risk manager, Robin Hood, would be like, "Oh god, all these guys are going to get liquidated. We're going to have to cover the cost of their losses." When Robin Hood covers these costs, those costs are passed straight back on to you. The lack of leverage is passed straight back onto you. Robin Hood doesn't want you to take leverage. Even though they can make

## [24:17]

money by lending you money in order to take leverage, there's too much risk at it for them. So, by having not even 217, but continuous markets, continuous price action, you're able to offer more capital efficiency because we can liquidate you smoothly in times of market stress, even if that's over the weekend. So you have the example of Bitcoin trading over the weekend, crypto being a 24/7 market and the world sort of using that as a risk barometer during certain weekend events. The reality is though it's not trading continuously. I mean it is trading continuously but

## [24:47]

liquidity and volatility are not continuous throughout the weekend. You still sort of have the US, Europe, Asia overlap cycle. And when we zoom out a little bit and we think about what's fundamentally driving markets, you still get earnings and macro data and central bank announcements and all of that is clustered still during weekdays. So weekends we still get this lack of fundamental news that is typically coming out. So I guess my question would be again pushing back like what are we

## [25:17]

actually pricing on weekends? Is this just sort of tail risk events? Are these geopolitical shocks that we're thinking about when we think about again the benefits of introducing weekends as being tradable periods? Is this purely just a capital efficiency unlock to your point about the ability for smooth unwinds versus sort of a discrete reopening or is there something more fundamental being priced that we can introduce to the market? It's not as discreet, I would argue, as

## [25:48]

the way you've characterized it. If you really look at market volatility and you look at market volume even during weekdays in US equity markets, by far the bulk of volume just happens at the open and closing auction, right? Like the the middle of the day is actually relatively dead. News events typically happen pre-open. Basically, all the kind of overnight execution orders just happen at the opening auction because least price impact basically on trading at that time. Liquidity is the highest and then things are pretty dead in the middle. Typically most companies don't announce or you know even kind of the reliable data sources don't announce

## [26:18]

during the weekday in the middle of the trading hours and then there's a closing auction. Certainly we shouldn't get rid of those opening and closing auctions. But if you kind of go into this line of thinking of you know let's just have markets open when we think there's activity. You should maybe have like an hour lunch break or maybe a 4-hour lunch break in the middle cuz usually nothing really happens and nothing's scheduled to happen. The question really is like a matter of demand. You know, we're seeing overnight markets. I mean, there's a wonderful ATS led by a great team called Blue Ocean. Their average daily volume is skyrocketing. A month ago, I talked

## [26:50]

to them and said it was $2 half billion dollars a day. I'm sure it's even more now. There's demand from Asia to trade those US markets as the world gets more globalized. those offmarket hours if something happens in the Asian markets that impacts let's say Korean or Japanese consumers and their ability to invest in US markets those things can also affect fundamental supply and demand on US markets so I think it's more about what people want and making sure that markets are there to price things when things do happen things do

## [27:21]

change if there's four weekends in a row which are dead for example so be it the same as you know you have periods quiet markets in August where everyone goes on holiday. It's not really a loss to anyone whereas it is a loss if markets are not there to price in an event immediately when it does happen. So creating per equities when they are live and liquid I won't call it trivial but seems like a fairly solved problem. It's an open question from a design perspective as to how per should behave during those

## [27:52]

periods where equities are trading with very thin liquidity or just outright not trading like over the weekend. Can you talk a little bit about how QEX is planning on solving this problem? How are you designing persei are you thinking about any sort of price band movements or any sort of how you're thinking about the funding rate over those periods? How are you designing this? &gt;&gt; Pretty much all traditional assets now trade 245. Even US equities is very

## [28:23]

active overnight session now. That section is growing. There's a percentage of kind of total volume and I imagine it will continue to grow as the world gets more globalized. Like I said, as people outside the US time zone interested in trading US equities and US commodities and other US products. The weekend is a tricky part. You have to think fundamentally as an exchange. What can go wrong for you? Everything basically boils down to two things. It boils down to lower liquidity over the weekends because of the lack of a market on the weekend. Now, I think that will change. It was the same with Bitcoin in the

## [28:53]

early days. Whenever you have a new market, the genesis of birth of a new market, nobody really knows how to quote prices on it. And then more and more takers come, more market makers come, it becomes easier to market make for those guys because there's already an active order book. Then maybe a few other exchanges lists the same product. Now people are able to ar and keep those markets in line. There's a consensus across other exchanges and other geos. So we're going to see the same pattern happen I think with weakened US equities and commodities and so on as happened with Bitcoin and has been solved for Bitcoin and it's not even a cold stock

## [29:24]

problem because Bitcoin in some sense does carry this kind of risk asset situation and there are a couple of slightly less liquid kind of we'll talk about this later but tokenized stock protocols that do run over the weekend at the moment. The other issue is lack of underly pricing, right? So how do you do funding when there's no underly pricing? So let's address those one by one. So lack of underly pricing means it's hard to compute a mark price basically for your product. We have ways of doing that which basically involves biasing the current mark price of the book to the last known price of the

## [29:56]

underlier with the kind of implicit assumption that moves away from the last known price generally should mean revert unless they're sustained in which case they are genuine moves and we don't pay funding over the weekend. The reason for that is simple. It's like when you're on the weekend, you're effectively running a spot market, right? You're running a market that is the fundamental carrier of the price of this instrument that you're trading. Nobody else is open right now. What's the corollery to that? Well, it's like asking New York Stock Exchange, hey, during opening hours, what funding do you pay? They don't need

## [30:27]

to pay funding because they are listing the underlying market and over the weekend the pups will become the underlying market just for a couple of days. So, we don't pay funding and we have like a sticky mark price. The other thing like risk control. So, liquidations happen. How do you deal with them? Well, liquidity will dry up over the weekend because it's early days. It's a new market. We have controls with the max position limits people can use. We have controls with how liquidations happen over the weekend. The mark price also feeds into that because it decides what price people get liquidated at. It's difficult for a manipulator. With the way we've constructed our mark price to go ahead

## [30:59]

and change it basically and kind of fires through the book and manipulate a load of people. It's early days. No one knows what the right answers are yet. It's all a mixture of kind of academic and heristic work. We think we have like a pretty good idea. We've thought very deeply about it. We're confident our approach is the right approach and nobody else is doing it the way we're doing it. Actually, most other exchanges have like a different model. It will it be interesting to see who's right. In our pre-call, you mentioned this idea of using price bands particularly during the weekend to prevent these sort of offmarket moves when the underlying is

## [31:29]

closed. The per can only go so far. How do you think about calibrating those bands so that they're wide enough to allow fundamental repricing but narrow enough to prevent any sort of manipulation or forced liquidations when especially as the exchange is just getting started and these per might themselves be fairly illquid. &gt;&gt; I think you hit it on the head. The calculus for us really is if we set them too wide it will be easy for people to

## [32:00]

manipulate the market. they could, you know, because the query will be thinner. It's not too expensive for them to just like skyrocket the mark price and liquidate a bunch of people. And if we set them too narrow, there's more of a gapping risk for us. You know, let's say there's like a fundamental 20% move at Palanteer over the weekend or in Tesla, you know, there's a spat between Elon and Trump again. Now, if we set the band at 5% and then we wait till Monday, a bunch of people who would have been liquidated on a 10% move are now getting liquidated, but they should have been liquidated 10% ago. that can lead to

## [32:31]

negative balances. We have ways to correct for that, but obviously leads to disorderly trading. We basically calibrate based on historical volatility. So, we know what moves happen to be. It's easier because you only have to worry about this over the weekend. And as you said, volatility is lower over the weekend. So, we basically calibrate for weekend volatility. And we adjust for special situations, adjust for things like dividends where we know there's going to be a price move. We adjust for things like stock splits and stock reverse stock splits, mergers, things like that. We can change those price bands with discretion. But yeah, generally you said you know weekend is a

## [33:02]

little bit boring right now and therefore this risk is also low and therefore we can keep the price bands relatively tight and prevent manipulative behavior which I think is a first order of business for us in the early days when liquidity is low. &gt;&gt; You said weekends are boring. Crypto markets are notorious for having these weekend liquidation candles where you get these sort of like cascading forced cells that create these huge downward wicks. Part of my hypothesis is there is you just have a lack of people at the desk and people aren't paying attention. Liquidity is a little thinner and things

## [33:33]

can spiral out of control. Maybe you can share a little bit about your liquidation engine or how you have it planned especially as it relates. You started talking about the mark price being sticky, how that impacts or potentially prevents these sort of runaway feedback loops. Maybe again tied into those price bands play a role &gt;&gt; when it comes to making exchange. People always ask like oh what about you know can we do per can we do per on equities per in the US 90% of our time in terms of kind of designing the business logic

## [34:03]

of the exchange was on the liquidation engine fundamentally your liquidation engine decides well the trust in the exchange right so like you know do people trust that they're just going to get wiped through an event that isn't their fault or is their fault or how badly they're going to get wiped and also allows you to set how much leverage you're willing to give people because if you do liquidation certain ways you might be able to give people more leverage and still achieve like the same number of liquidation. So the way we've done it and before I start about how we've done it exactly and what the design choices were there you sort of point out a lot of these kind of crypto liquidation

## [34:34]

wicks happen on kind of meme coins smaller coins. crypto has this problem of you know anyone can list a coin some would say problem some would say design choice I guess in the traditional world you don't really have this problem so it's a bit easier to control for that anyway onto liquidations and how we design for them ultimately what is the problem we're trying to solve here right so people are getting liquidated okay fine why is that happening it's because they've entered a position with a lot of leverage and now the position is moving against them so what do we need to do there's two invariants you need to

## [35:04]

follow as exchange one is uh as a futures exchange I should say. One is that the sum of everyone's position on every symbol should equal zero. So if somebody opens a contract, somebody has to be on the short side of the contract. Fine. And the other thing is that people's balances need to be above zero. You can't have bad debt in the system. Well, you can, but then the exchange has to pay up for it. Then you the exchange can get bankrupted because it has too much debt to pay out to one guy. So there has to be a way of reconciling this bad debt out. The way we designed our system and the way it works is

## [35:35]

basically there's two thresholds. Well, there's three thresholds. There's threshold to place an order and you need to have a minimum amount of margin before you place an order. If your position starts to go against you, there's a threshold where we start liquidating your position like we are acting on your behalf. So, nothing fancy goes on here. What we try and do is we try and close your orders. Having orders in the book consumes margin which saps away from the account equity you have to be able to hold your position. We try and net any trades that you may have against people who also need to be liquidated on the other side. Now, what

## [36:05]

that means is there's no impact on the order book. The trades happen at mid or a mark price. They're very fair. You are basically de-risking yourself in a losing market at mid price. You should be grateful, right? Like there's no reason you complain on that. We may also try and send IOC orders into the order book and d-risk you that way. This would just be like the same as you going in to your console and placing a market order to sell. those orders go in fair competition to all the market makers on the exchange. Incentivizes people to place orders in the exchange and not just kind of try and catch liquidations off the order book. We do all those

## [36:37]

things and we try and do them for as long as possible and we try and save you as much money as possible basically and close out your position, destroy. The second that your account balance is back in credit and like you can continue to maintain the positions and orders you have without us continuing to take these actions on behalf, we stop. What happens if your account balance gets really bad? There's another threshold called close out margin and this is when we've decided that we need to take urgent action because otherwise you have a chance of being in negative debt. So negative debt is the worst thing possible because now we have to take

## [37:08]

money from our reserve fund and use it to top up your position. So we need to close your position urgently. In these scenarios, it can very often be that there's no liquidity on the book because we already tried to close your position on the book and there was just no liquidity there. So the book could be very wide. That's not because of nefarious activity by market makers. That might just be because the market is very volatile. So we have pre-existing legal agreements with our market makers saying that basically they will get these fills and they will take them for a predetermined fee. They will get given

## [37:38]

the position and the way the fee gets calculated is they get given them in a spread versus the mid that is decided based on the amount of position that they're getting. If somebody needs to liquidate a huge position and a market maker's taking it on, they will get paid a more of a spread, which is fair. And they don't get paid a spread if their risk decreasing, by the way. So a market makers long 100 Teslas and somebody needs to sell 100 Tesla for liquidation, the market maker doesn't make any spread on that. They get closed at mid because it's risk decreasing for the market maker. We think that's fair. So the market makers get these liquidation

## [38:09]

fills. The fee or the spread on the trade is paid from the remaining balance of the user and then any balance after that goes into a reserve fund. The reserve fund can't be used by us. It can only be used to pay spreads or it can be used to top up the balance of accounts that have gone negative back to zero. So there's no bad debt in the system. And that's basically how the calculation works. we have this like backs stop of liquidity providers that are basically professional firms who are like you know even in crazy scenarios. They will take the other side for a fee and they're

## [38:41]

entitled to demand a larger fee than they could get kind of in nonvolatile times on the order book but there's really like a last resort and then just to kind of close the loop you could have scenarios where there's so much liquidation being done that the insurance fund gets depleted so there's not enough money to pay the fees for these designated market makers. The designated market makers could have reached their max position limits that they've set with us. they don't want to take any more risk on. That's a term that they'll insist on obviously because otherwise you don't want to end up in like an infinite position. And in that case, we do what crypto is called ADL and what the traditional world is called tearups. We basically say, okay, you are

## [39:13]

in a tough spot. Here is a trader who's on a ton of leverage and might even get liquidated very soon because of just how leveraged they are. So, we've decided to d-risk the whole system. We will tear up your losing contract with this winner's contract. Basically, on the other side, that's like a last resort. Obviously, the reason we have DLPs is so that poor retail who haven't signed any agreement to be liquidated don't end up in this position, but that's how we close the loop. So, it looks rather like a crypto liquidation waterfalls. I would say a big difference for us is we have these designated liquidity providers. They are

## [39:44]

kind of professional firms. They don't pull out basically and it's good for them to take the liquidation fills rather than some kind of like decentralized vault because they actually know what to do with the position. If you have a dumb market maker like you know osteium has OP it doesn't really know how to kind of it can get given a position at a huge spread versus the market and have made a lot of money but it doesn't really know how to get out of it. It's not monetizing the position effectively and we have a bunch of improvements like you know we try many more things to try and derisk our users before liquidating them. We don't pay any fees to liquidity

## [40:16]

providers if it's like a risk decreasing trade for them which I think every other crypto protocol does still. So it's really designed by you know I was in HFT I was in market making I was like what system would I want to see and what incentives do I want to see to make sure the market makers and the exchange are aligned and yeah that's how we built it basically &gt;&gt; maybe one of the least sexy topics to hit on here but I want to make sure we sort of talk about all the design elements of per is is the frequency with which funding should acrue and it seems like maybe a fairly straightforward like you can just choose whatever you want it could be continuous it could be every

## [40:46]

couple seconds hourly daily curious from your perspective though are micro structure or riskmanagement tradeoffs that exist among these potential choices for how frequently funding should occur. &gt;&gt; Yeah, exactly. So, it's like with all these how frequently or how big or how small or whatever questions, it's very instructive just to kind of think from what if it was 1 millisecond, what if it was like one year. So, funding period, what if it was really long? What if it took one year to agree? Basically, at the beginning of the year,

## [41:17]

if there's a big divergence in price, market maker might not be that happy about trying to correct it because they're like, "Well, what if this price discrepancy holds for a long period of time? I'm only going to get paid at the end of the year. I've locked up my capital for a year. And if it doesn't move in my direction, well, I get paid more funding, but I can't really cut the trade then cuz then I've cut the trade for a loss." On the other hand, if you pay like every second, let's say, every second means that even if there's like a small divergence of the price from the underlier, say like a huge wick happens

## [41:48]

in the exchange. Okay, there's a huge wick in the exchange and the price tanks and now there's like a huge difference between the mark price of the futures contract, the underlier. Now, that seems like it should pay like a very large amount of funding. But it's only been a second. Like the market will correct in itself very quickly. So it seems unfair to charge the market makers a lot of funding for moving the price down quickly when in reality it will just bounce back immediately because there was some kind of flash crash. So it's really about balancing these two things, giving the market makers enough leeway that they can kind of adjust their quotes in response to shocks in the

## [42:18]

market while not impacting the funding payment that they're kind of liable for or not liable for. also kind of being able to realize their profits and losses in good times so that they don't have capital tied up for ages and ages and ages trying to close like a basis trade. That's pretty much it. That's kind of the industry and so we are kind of converging around this kind of 1 hour window. Other design choice you have is kind of the clamp and the interest rate I guess. So crypto markets pay a one bit

## [42:49]

per 8 hour interest rate. Why is that done? Well, the answer is basically Arthur Hayes did it in BitMX back in the day and no one seemingly bothered to correct it. I think his rationale was if you look at like the rational price for a futures contract versus spot, it should be if you hold a futures contract for a long time, the spot for a long time, the cost of holding the spot should be compensated by the discount you get in the future, right? Or in this case, you have the funding rate to think about as well. I think back in those days, the borrow rate for Bitcoin difference with the cost of cash, capital in US dollars was like about

## [43:19]

10%. I guess cost of capital was about zero and bitcoin was about 10%. So they just like you know what it would be easier for market makers if we just hardcode this in. I think it's a terrible idea. You have in every other futures market in the world they do not hardcode in assumptions about the market. They don't have magic constants in the contract specification and we don't have it either. I think modern per designs exchange are slowly moving towards this. I think they're not doing it fast enough because they don't want to annoy the market makers and make them change their models. the all the new contract like USDC margin per buy

## [43:50]

listing they're all all zero you don't have this like one bit aberration I think on equities it's going to be tough as well for people to you know hyperlquid have launched with this one bit per 8 hour thing and people are telling me like hey you know S&amp;P only goes up 10% a year why am I paying 10% a year to hold a long position doesn't make any sense to me if because they've hardcoded right and the market will correct it what will happen is the pub will just trade at a discount and you'll get paid it back in funding but you don't want to make the market makers think like that right like there's no reason to And that's why we went for no bias in our funding formula.

## [44:20]

&gt;&gt; By the way, I love the way you answered that question. One of the ways I love to explore topics is go to the most extreme left scenario, go to the most extreme right scenario, figure out what happens at those extremes because it tells you a lot about the fundamental problem itself. I wanted to drill into more the per equity crossover problem here. in particular. You know, one of the first questions that comes up is when you're talking about equities, you have all sorts of corporate actions. You've got dividends, splits, mergers, spin-offs. There was a recent acquisition that

## [44:52]

happened of Walgreens, for example, where you got a special right distribution that was completely illquid. How do you end up incorporating all of that sort of information into a contract that never expires, but you're still going to capture all these weird idiosyncratic corporate events? &gt;&gt; We've not really mentioned the crypto side. I want to emphasize that per aren't really a crypto product. They just kind of are a product that got popularized by crypto because

## [45:23]

traditional exchanges wouldn't do it. But here we can look to crypto for an example. I'm happy to do that. all these events. I mean, a criticism that the SEC would say about crypto markets, a lot of them are just unregistered securities. And if they're unregistered securities, they can kind of be securities like things. What is a dividend? Well, airdrops happen in crypto. Airdrop is just a distribution of either cash or some other token from anyone who holds a coin on chain. They get this other thing as well in their wallet. How do ps account for that? Well, in the normal way, right? Like if you have a dividend on a stock future or an index future,

## [45:53]

let's say, which has dividends, the index just trades it at a discount to make up for the fact that there's some dividend yield being missed by the holder of the future that isn't missed by the holder of the underlying spot or the underlying stocks. All these events, you know, we have hard forks. You threw a bunch of words at me, so I want to throw some words back. You know, we have hard forks, soft forks, airdrops, token air drops, ICOs, like all these things exist in the crypto world and per are pretty resilient to all of them. And the answer is basically the same as what you see in like index futures market which is like you don't really have to do anything like the market makers will

## [46:24]

correct for it. All these things are basically future cash flows in some sense or another whether liquid cash or kind of a rights distribution or whatever that can be economically integrated into the relative under or over pricing of the future the market itself will correct for. It's not the job of the exchange to correct for things like this. One small issue is like whenever kind of lot size of the contract changes that's basically like a stock split or coins sometimes like do coin splits as well. So if you have let's say Nvidia's trading at 180 and

## [46:54]

then in a moment of madness they decide to split 10 to one and now they're $18. We would then see a change in the price of our contracts. Then we have to handle that. We have like a very good set kind of checklist that we go through where we change all the mid-max prices. We change the price bands. We basically close everyone out at the old price and then reopen them at the new price just divided by 10. So we can do that and that's pretty much the only case I can think of where the actual price of the thing changes but the economic value that people have in their account doesn't changes. All the other scenarios are they're up to the market makers.

## [47:25]

It's just our job to provide kind of the exchange and lots of examples of this in the past when Ethereum had it merge for example that was effectively a dividend right like Ethereum was distributing Ethereum Classic or Ethereum proof of work I should say Ethereum Classic something else to all the holders of Ethereum Ethereum proof of work people decided also had value that was basically money leaking out of Ethereum and Ethereum proof of work the per would not track Ethereum proof of work they would just track normal Ethereum and therefore they started trading at discount because if you held the per rather than the spot you wouldn't get this additional distribution

## [47:56]

In equities, the open and closing auctions risk sort of more discontinuous trading than the continuous trading you would typically see throughout the day. How do you incorporate these things like the auction prints into mark price and liquidation logic without letting a sort of like single jump distort everything? &gt;&gt; I would say Blue Ocean, which is kind of the biggest overnight exchange at the moment, the US trades right up to the US equity open. And so we basically use a pricing for that. Again, every exchange

## [48:26]

does auction slightly differently, but most large US equity exchanges do it in like a very sensible way where you get to see the indicative uncrossing price as the exchange kind of goes into its uncrossing phase. It's call phase basically as it's called. So it's not as discontinuous as you might think because basically it is still basically a central limit order book. It's just crossed and it uncrosses a specific price. Once it gets liquid, you have to place like a massive order going way through the market in order to move that uncrossing price up very fast. Rather

## [48:58]

than thinking of like exchanges dead, exchange dead, exchange dead open here. If you kind of track that auction indicative of uncrossing price, it is rather smooth. We don't do any special handling for it right now. We can see if something interesting comes up. And yeah, this could be something new because we don't really have auctions in crypto because the exchange are 24/7. you just kind of let the spot start to trade and then it just trades forever. &gt;&gt; The other thing you get with traditional exchanges are these limit up limit down bounds both with specific names as well

## [49:28]

as marketwide circuit breakers. How do you intend to or do you intend to mirror those constraints both in the trading as well as you know if things go limit up limit down are you going to suddenly be able to turn off funding when that market price freezes? Limit up, limit down is specific to kind of US national stock exchanges. The problem of how to set price bands for the underlier itself is quite difficult. And if you read the limit up, limit down rules, they are actually very intricate and you can tell

## [50:00]

every single kind of sub clause in those rules is like really designed for like a reason. I can imagine my head like some stock went crazy and then said, "Oh, actually we should do it this way." When you list a future or a derivatives contract, you are more in kind of the realm of what the CMU would call kind of price bands, upper bounds and lower bounds, limit up, limit down prices. And it's easier because you already have the underlying track basically. So we basically set price bands in proportion to the volatility, the historical volatility of the instrument around the

## [50:30]

last known underllayer price and we keep those price bands basically updating every 10 seconds or so in line with the underlay. Now if the underliers themselves go into a limit up limit down mode then that underlyer price gets frozen and our price bands also get frozen around that our prices can't trade arbitrarily low arbitrarily high compared to the underly during the weekend we set some fixed bands basically to make sure that the movements don't go too crazy. Earlier you mentioned this idea that equity markets and and maybe US equity markets have already sort of gone 245 and maybe

## [51:03]

they're on their way to 247. But even when we look at these 245 markets, even in the most liquid names, there's still a huge amount of fragmentation of liquidity that's available. So you can sort of talk about like that global no man's land time after New York closes and before Tokyo opens, you've got less liquidity there. Nvidia at 10:30 a.m. on the NASDAQ is very different than Nvidia in a dark pool at 1:30 a.m. So even if you have a mark price, there can be a

## [51:33]

huge liquidity difference. How do you think about designing again sort of a manipulation resistant mark price or something that really reflects fair value when that underlying liquidity profile can change so drastically throughout the day, but it is trading. It's not sort of a constant liquidity profile. We have a rather intricate mark price formula. This is one of those few examples where I would look to crypto. Crypto has the same kind of characteristics. It is a lot less liquid in the post New York. Asia time is a lot less liquid in weekend times. And I

## [52:05]

think mark price is something really interesting that has kind of converged through various. It's like the LLD rules, right? Like if you look at the way the SEC writes the rules, it's clear that there's been like a lot of bad events that have happened for them to reach this kind of conclusion rules and now like all the edge cases have been fixed. So we've adopted the same formula there. We've not innovated on the mark price formula and how we took it from major centralized crypto exchanges do it now. We basically incorporate both the last trade price, bid and offer on our exchange as well as the difference of

## [52:35]

that price in terms of basis versus the underly price and how that's changed over like a one minute EMA. So basically if our market or if the underlying market goes crazy there's protections in place. If both go crazy with there's still some historical look back with the EMAs. There's still protections in place and there is the price bands in place regardless. We don't really adjust our mark price calculation for the amount of liquidity in the underly or one of those inputs that we use into it. That's maybe something we could look into if it becomes unreliable. But at the same

## [53:06]

time, you know, it's like US equity markets are still I mean, if it can work for crypto like this, it will definitely work for US equity markets because I think as you very rightly said, there are different points of time in the day when things are more liquid than others. But I think it's reasonable to say that US equity markets are at least as liquid at all points of the time as kind of crypto markets are around the clock on like a 24/7 basis. If you take any point in the future, this is another one of those things like we're going to find out, right? We're going to find out how robust it is really in crypto. People

## [53:38]

don't have the privilege of being able to work with some of the liquidity assumptions that we have. They've really made these formulas work for like meme coins and things where liquidity can just vanish overnight and stay vanish for like a long period of time. We certainly expect our formulas to hold up and our methodology to hold up for more liquid traditional assets that we're offering. We've seen certain exchanges already offer tokenized spot. You've seen tokenized gold. You've seen tokenized equity. They've had the promise of 247 markets, but I guess I'll

## [54:09]

say they haven't really taken off. There hasn't been broad adoption of this tokenization process. Why do you think per will succeed when tokenization hasn't at solving this problem? &gt;&gt; There's a oneline answer which is leverage. Tokenization really refers to the process of taking the physical assets and kind of moving them onchain. Why would you want to move them on chain? I have no idea. I've written about this before. I think there's a lot of risks associated with it. Firstly, the creation redemption

## [54:39]

mechanism is typically not cheap. So, if you're an ETF trader, as I started out, you realize that creates like a bound that the token can trade in around the underlier around which you still can't arbitrage because if you tried to go, for example, buy the token, redeem it for the share, and then sell the share, you would end up paying so much in costs that you wouldn't be able to recover the kind of window that you've ended up in. So, they don't track the price they analyze super well. And they end up on a chain. I mean guys like L1's changing crypto like all the time. Like whatever's in vogue this cycle will be in vogue next cycle. If you are a kind

## [55:11]

of fundamental investor who wants to buy and hold the stock for a 10-year period, are you going to trust it to one chain? And there is a trust element because not only do you have to trust the chain and that won't get attacked, but also the custodian who is doing the off-chain work of taking these stocks and putting them on the chain. So I don't really see especially in a in a world where we are moving to 245 trading of the underly anyway how tokenized equities have per market fit. I don't really see the archetype of like the typical crypto user wanting to just invest a ton of

## [55:43]

money into these who couldn't just use per anyway and they're very capital efficient, right? They don't have leverage. You can trade pers with 1x leverage if you want to. There's a leverage slider on every exchange in the world. That already makes much more sense than trading it on chain, right? Like why would you pay those extra costs and then the 247 nature of things? Like I said, you already have 24/7 nature. Well, if you want to buy and hold a tokenized equity for like 10 years and it's a Sunday, you can wait a day, right? Whereas, if you're a per trader and you want to short the thing right now cuz you heard some news or

## [56:14]

you're reacting to something very quickly, you need the hedge in place, then you need the liquidity right now and we can offer liquidity. That's kind of my issue with tokenized stocks. I fear they're just kind of fragmenting traditional liquidity but without any real upside. You know, there's kind of stuff on the settlement side. You know, people saying they settle faster. That's better. But if you want to create or redeem, that's still a long settlement process. They only settle quickly if you want to buy them right now. And if you buy stocks on, let's say, Robin Hood, right? Like you still get the price that you paid at right now, even if it

## [56:45]

doesn't appear technically in your SEC regulated brokerage account until the next day, like you've still locked in the price. The settlement improvement on tokenization is more on the payment side, the stable coin side, right? Like if you open your account, you want to trade right now. You don't want to wait a day for your wire or your AC to hit the account. The actual stock trading side, you don't need that kind of improvement. So, I think per way more product market fit than tokenized equities. I think the tokenized equity thesis is a little bit dead. I think people, you know, are seeing limits to putting things on chain, right? Like

## [57:17]

there has to be some improvement. We've seen it with payment stable coins. I expect Circle and Co to continue growing and they've done a very good job so far. I don't really see it on the stock trading side. &gt;&gt; As you engage with regulators, where do you think their understanding is today with this idea of like continuous funding, no expiry instruments? Are they willing to adopt this new kind of instrument into the regulatory structure or are we still very early days of conversations? &gt;&gt; Yeah, absolutely. The issue as I said

## [57:48]

before is not really the perpetual. It's it's the liquidation cascade. And when people talk about per talking about two things correctly, they're talking about continuous funding, non-expiring futures, all the efficiencies that carries with it. Incorrectly, they're talking about 100x leverage long Nvidia. And that's really what they mean because even with expiring futures, I think that's more of an institutional use case is that, you know, somebody wants to be in a futures position for like a month or three months or something and then they don't want to basically roll their position. A lot of retail traders are kind of in and out of their position, especially those trading pers within a

## [58:20]

matter of hours if not days. So when it comes to leverage, it's about intermediation, right? Like in a US regulated intermediated market structure, if you trade via your broker, say it's Robin Hood, and you end up in negative balance, right? So your position moves against you so fast before you or Robin Hood can close it out, Robin Hood is on the hook for that money. They can try and compel you to pay it, but I don't know, maybe you don't have the money to pay it. Maybe it's not worth the legal cost to them suing you, right? They would have to take it to court at the end of the day if you refuse to cooperate. They're on

## [58:50]

the hook for the money. They're connected to a clearing house. The clearing house is personally on the hook if one of its clearing members, one of whom is going to be Robin Hood, goes bankrupt. So, they don't want Robin Hood to offer leverage either. And the connection between the clearing house and the brokerage is actually very weak. Like people don't realize this like the brokerage generally has like it generally posts variation margin to the clearing house once a day. So, what that means is it can't do auto liquidation, right? like if a liquidation happens or like it needs to post more collateral that is like an unusual thing for it to

## [59:20]

be able to do cuz these wires take a long time to settle. So that intermediation is causing the loss of capital efficiency and basically that is the tricky part for regulators to get over is like how do we combine these structures in a way that keeps protections for retail for institutions for users for people who don't want to be liquidated. How do we make sure we make markets that don't autodle leverage and how do we unlock those capital efficiencies? That's the tricky part to be honest. And the only people to try and convince the FDC of the merits of

## [59:51]

this argument were FTX way back in the day, right? So, we're talking 20 early 2021 here and they worked on the application for a while and then obviously things didn't go well for them and then before the the application could be completed, it was already kind of dead in the water. I think that's the unlock here. When people talk about perms exchanges, you what you're really talking about is a liquidation cascade and the integration of liquidation cascade and how quickly can we liquidate people who are not doing well to save the people who are doing well. Continuous futures, it's cool. It's what we thought we were building when we

## [1:00:22]

first started out with it. Turns out it's not the real thing. And if you try and build an exchange, like you'll realize what you spend 90% of your time thinking about is like liquidation and margin and leverage and how much position limit to offer. And that's also what the regulator spends that time thinking about. N one of the things I have noticed is that you have become very very active on Twitter lately and I was wondering before we close out with the traditional question. One I think everyone should go find you on Twitter so maybe you can promote your handle but two you know maybe you can give a little context as to what you've been sharing you've been

## [1:00:53]

sharing some insights on high frequency trading and marketmaking that I think are unique and I've actually been receiving some DMs about from people I know who are in the space going what's this guy doing? Why is he sharing all this? It's really fun stuff to read. So maybe you can talk a little bit about what you've been sharing and maybe why you've been sharing it. &gt;&gt; Yeah, sure. So I'm x.com/an. You can find my handle. It's just my first name. Why I've been sharing it. I think for a long time high frequency trading has been a very it still is like a very closed industry. It's very hard

## [1:01:23]

to even if you get a job at HFT firm, chances are you are not a quant or a trader, quant trader, or whatever they're called and you don't have access to kind of the money-making source. the machine is very siloed and it's very mystical. You know when I applied for these jobs 2020 I was studying at Cambridge if you Google Jane Street there was like one FT article about them like 5 years before that and they had a website and that was pretty much it and like if I went around university and you know people tell me like where you going to work after and I said the name of an HFT firm or I'm interviewing for this

## [1:01:54]

HFT firm they would have no idea unless they were also studying maths to be honest they would have no idea like what the hell this was. Fast forward five years. It's been five years since I graduated. Now everyone kind of knows about it, right? Like there's very high mind share and we are starting to see people I have a couple of friends who are leaving to kind of make their own startups as well. We're starting to see saturation like we do of all industries of talent and kind of competitiveness and everyone's chasing after the same party. I think we'll see a lot of people kind of pull back the curtain a little bit and I wanted to be one of the first to do that without sharing anything

## [1:02:25]

sensitive, without sharing any kind of things that could cost my previous employers money if I leaked them out in the open. I just want to give people an idea of how quants think and I think it's I think there's public interest for it right like you're seeing these people especially kind of younger people who kind of going into the job market and they're seeing these companies pay like double triple what big tech or like you know these kind of equivalent companies are paying and it's interesting you know I think a lot of people there's been a lot of kind of amateur quants especially with AI code gen become so easy they have these trading ideas and they're like okay how do I make them systematic which is the right way to think about it

## [1:02:56]

and they don't really know what approach to pursue And I want people to know like how to go about and pursue these strategies and how to make strategies both on kind of the alpha side, both on kind of the market microsstructure side. It's something I spend a lot of time thinking about. Well, not on the alpha side anymore, but like you know on the microsstructure side, you know, why do we have tick sizes the way we do like why do you this takes thought guys like you have you have to think about how to set these special limits like what how do you pull these numbers out of the net? I think I've seen a decent amount of engagement with cogn to kind of put stuff out. I have some of my kind of

## [1:03:28]

friends who've also left the HFT world recently also kind of showed interest in contributing. So maybe I'll kind of work with them as well. But I think I saw some accounts like this last cycle when I was like deep on crypto Twitter and I'm in touch with a lot of those guys. A lot of those guys kind of left they retired or whatever and you I want to continue the highquality content that I saw from them back in the day. Honestly, especially on Twitter, there is a lot of lowquality stuff. There's a lot of kind of generated stuff and you if you read it, you can see that this person doesn't really know what they're doing and yeah, it's kind of my way of giving back a

## [1:04:00]

little bit, I guess, to the community. &gt;&gt; Well, I want to end this with the same question I ask everyone this season, which is what are you currently obsessed with? And I have to imagine, you know, again, you're building a startup, building an exchange, probably don't have a lot of time for hobbies, but outside of work, what currently has your mind share? could be an idea, music, book, show, concept, you know, what has you really engaged at the moment? &gt;&gt; I'm a big music fan, electronic music fan. So, I've been learning how to like

## [1:04:31]

DJ well for the last year or so. We have a friend in my group who used to DJ at like raves like 10,000 people, illegal raves here in London. Is he's out of that community now, but we have a studio actually very close by that you can rent. He's been teaching me there. I actually got my own decks. They were like a birthday present on a Sunday evening when I have nothing else to do. I do that. But uh yeah, it's been a lot of fun. I played a lot of musical instruments when I was younger as well. It's a lot more effort to kind of stay practiced with that than is to like play some tunes on the deck. So, I wouldn't

## [1:05:03]

say I'm obsessed with it cuz I don't really have much time. That is what I spend most of my 3 three hours a week doing at the moment nowadays. Yeah. &gt;&gt; Well, let us know the next time you're going to uh DJ a live session on a Sunday evening. We'll all tune into the live stream. &gt;&gt; Yeah, maybe I should start broadcasting these on closure or something. &gt;&gt; An this has been a great conversation. I think really enlightening for anyone who's looking into equity per which I think very much have a chance to be the future of how a lot of this stuff is traded. So, I really appreciate you taking the time and best of luck with

## [1:05:34]

QEX. &gt;&gt; Thank you, Corey, for having me. It's been great to be part of this and very perceptive questions for sure. Much better than a lot of stuff that other people ask. Hope to do this again sometime.
