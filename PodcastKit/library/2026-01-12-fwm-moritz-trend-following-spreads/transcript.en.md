# Flirting with Models S7E25 — Moritz Heiden & Moritz Seibert: Trend-Following Spreads
**Source**: https://www.youtube.com/watch?v=Zi5_WrGMpVk  
**Speakers**: Corey Hoffstein × Moritz Heiden × Moritz Seibert  
**Caption source**: YouTube auto-captions (no manual subtitles)  
**Last timestamp**: 1:06:44  
**Chunks**: 129 (~30s each)  
**Total words**: ~12,293  

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content (Corey usually asks questions / introduces; guest gives detailed technical answers).

---

## [0:02]

All right, gentlemen. Are you ready? &gt;&gt; We are ready. &gt;&gt; Three, two, one, let's jam. Hello and welcome everyone. I'm Corey Hoffstein and this is Flirting with Models, the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy. Cory Hoffstein is the co-founder and chief investment officer of Newfound Research. Due to industry regulations, he will not discuss any of Newf Found Research's funds on this podcast. All opinions expressed by podcast

## [0:32]

participants are solely their own opinion and do not reflect the opinion of Newf Found Research. This podcast is forformational purposes only and should not be relied upon as a basis for investment decisions. Clients of Newfound Research may maintain positions and securities discussed in this podcast. For more information, visit thinknewfound.com. A few years ago, I sat down with Moret Sebert and Moritz Hayen of Tekkah Capital to talk about trend following at the edge of futures markets. Places where liquidity is thin, contracts are

## [1:04]

obscure, and capacity constraint is a feature, not a bug. Since then, despite strong performance, asset growth, and even winning industry awards, they made a very unindustry decision. They shut down their original fund. In its place, they launched a new global markets fund built to say small so they can trade calendar and product spreads, niche agricultural markets, and other idiosyncratic contracts at equal risk to more standard markets. In this conversation, we unpack that decision,

## [1:37]

explore how you systematize trend on markets where liquidity does not exist on screen, and go deep on why spreads represent a fundamentally different opportunity set than outright futures. We also talk about what's next from prediction and event markets to new ways of thinking about macro trends and alternative data. I hope you enjoy my conversation with Moritz and Moritz. Moritz and Moritz, thank you for coming back. Right before we hit record, we

## [2:07]

were talking about spending some time in Grand Cayman and I was saying I used to live there back in 2022. I think the last episode we recorded, I was still living in Grand Cayman because it was back in 2022. Season 5, episode 3 was released almost exactly three and a half years ago. So, it's been a long time since we've spoken on a channel like this. So, thank you guys for coming back. I'm excited to hear what's new and all the research you're working on and the new fund you're launching. So, thank you for joining me.

## [2:38]

&gt;&gt; Thank you, Corey. Thank you for reinviting us. And I can tell you, I've been just in the Cayman Islands 48 hours ago and it's great. Not much has changed. Back in Munich now where it's dark and gray and the weather is, you know what it's like in December. It's not the best. Hopefully the skiing season will be nice, but the Cayman Islands have been great. Good sunshine, good food, everything's good there. &gt;&gt; Absolutely. Well, as I mentioned, you guys have been on the show before and so I don't want to drag out an intro. Listeners, please go back. season five,

## [3:10]

episode three. You'll get a great background on both the Moritzes here, but a little bit of table setting. Can you for those who are newer, just give them a little bit of background, reintroduce yourselves, the quick version of who you are, what you do, how you trade. &gt;&gt; Yeah, maybe I'll start real quick and then the others can join in. So, the M&amp;M's, Moritz and Morettes, we've been working together since more than 10 years. started a project together two kwans I think in 2017 which became popular and kind of like served as the

## [3:41]

nucleus for many other initiatives that we started since the current gig is we started a hedge fund called Takahi Capital that's a systematic quantitative hedge fund based in the Cayman Islands which is why we talked about this beautiful country and that's been going since 2023 and we're having a real good time with it so let's just keep it short Moritz &gt;&gt; thanks for inviting us back and can't add anything to what Morets said, "Regarding our background, Morris has a background in investment banking and derivatives, and I have coming more from the fintech and asset management side of

## [4:11]

things. So, we always say I'm the smart and good-looking and he's just Moritz." &gt;&gt; Vince, when did we say that? We always say, "You're the smart one, I'm the goodlooking one." Now, you're getting both. Thanks. &gt;&gt; Sorry. So since it has been three and a half years, I'd love to maybe reflect a little bit on how your investment philosophy has evolved. I know we're going to dive into a lot of process in a little bit, but maybe taking a step back. Where have you changed your mind?

## [4:42]

Where have you gotten more resolute in your views? What's evolved over the last three and a half years for you? &gt;&gt; Couple of things, by the way, have not changed at all, Cory. And maybe we should start with these, which is our focus on robust and resilient trading strategies. We do want to avoid unnecessary complexities, keep things simple where we can essentially. And then there's a couple of things that I wouldn't say have conceptually changed, but things that we've added to the way that we trade. That includes first and foremost new markets. We run a fund that

## [5:13]

has a capacity cap. It's probably something that we'll touch on again later. The reason why we have that capacity cap is because we're trading some of the smaller and more obscure markets, if you will. Some of these things are harder to access. They're heavily brokered. And we believe that these markets are incredibly valuable inside a systematic trading portfolio. Think about California carbon emissions or oats or white mason power, things like that. These are markets that previously we had on our

## [5:44]

radar, but we didn't trade them. We now do. Another thing that we've changed which we believe is very important definitely to our investors but also to us is that we stopped charging management fees. We have one fund that's a fund that we're currently in the process of closing down. Not because it's been underperforming. Quite the contrary, it's ending on a high. We've just won the hedge fund Europe performance award for it in the macro and systematic CTA category. But that fund charges management fees and we've made the decision as a business to no

## [6:15]

longer charge any management fees. We think quite frankly all hedge funds should be doing that. If you're holding yourselves out as a firm that's capable of producing alpha, which is a tough enough job to begin with, I think you should demand and be compensated with an incentive fee or a performance fee and not with a management fee, which is essentially a servicing fee that you're getting regardless of your performance. It gets you all down the wrong trails. So, we don't charge any management fees anymore. We trade more strategies and we have higher volatility at least an

## [6:46]

expectation and that's another thing which maybe we can speak about this later is you know an observation clearly over the past 25 years is that the cross-section of realized volatilities across all hedge funds but CTAs also has essentially halfed what used to be 25 or 20% volatility is now 10 or in the 8 to 12 bracket and with the stuff that we trade with futures markets we have the inherent leverage rich. So, it's just much more capital efficient to amp up the V and work with clients so that they

## [7:20]

can size their portfolio appropriately. So, let's talk about the fund that you are shutting down, your global quantitative fund. From an outsers's perspective, you've had a really good run here. You had strong performance, stable asset growth. Correct me if I'm wrong, but you're tipping over that multi-year track record now that most allocators are looking for. As you mentioned, you recently won that with intelligence performance award in that in that systematic macro category. I think when people sort of are checking the boxes, this is when you're supposed

## [7:52]

to be taking off from an asset raising perspective and really hitting the gas. You guys, despite checking these boxes, are shutting it down, which I I think would cause a lot of allocators to sort of throw up their hands and ask why. And you started to mention here, but I'd really like to pull a little bit more on it. Your thinking behind this. This is from a pure asset management business perspective. You're sitting on what is ostensibly a valuable asset to continue growing. Why shut down that business? &gt;&gt; Yeah, it's definitely nice to close it on a high. That is something we have to

## [8:23]

mention. But nonetheless, we have to close it or we wanted to close it. I mean, that decision was taken mainly due to the construction. The new fund, the global markets fund that we already launched in June has different legal setup. So the old fund that is being closed down has its master fund in the US and the feeder fund in Cayman. And it turned out to be a little bit prohibitive to what we wanted to do with the fund. Given that we want to trade and also are already trading a lot of markets and alternative markets, the structure with having the master in the US is just not an advantage but rather

## [8:55]

disadvantage in that regard. and we wanted to move to this zero management fee setup that Morris mentioned only charging performance fee which is also something that would have required a remodeling of the old fund which has a performance and management fee as well. So overall we thought it's better than moving the old structure over into something renaming and doing that all again to rather launch something which also had the advantage that we actually could run these two funds in parallel and they are behaving differently even

## [9:27]

though they are trading some strategies composite. So the global markets fund is trading some strategies that we also run in the global quant fund but at a higher volatility. So people can already see okay there's a track record and it will be worthwhile going forward. So in our mind it's not so much giving up the few years that we already have now but rather as an advantage moving into something really new to give our clients the best experience how we imagine this should actually work. &gt;&gt; One of the ideas we've hit on in this

## [9:58]

podcast in the past is this idea that strategy and structure have to align for it to really work for investors. I think there's a really important lesson here and I don't want to gloss over it. Can you talk a little bit about that difference between the US feeder versus the Cayman feeder and what that allows and unlocks for you both from an investment perspective as well as perhaps from the allocators perspective. &gt;&gt; So what it does unlock from a market access perspective is access to more markets. A US master fund is essentially

## [10:29]

a US entity, a US person subject to CFTC regulation. And there are a couple of markets. It's actually not too small a list that you're not supposed to trade inside a US vehicle. Direct access, for instance, to onore China commodities is one of them. There's others you're not meant to trade. For instance, the AEX index, which is the Netherland equity index. Bunch of equity indices which the US thinks aren't properly diversified, so you're prevented from accessing them. So, the Caymans don't have any of that

## [11:01]

stuff. It's essentially a wide open field. I don't want to say that you can trade whatever it is you want. There's regulations there as well, but we're definitely not prevented from accessing these markets and we feel that they are Cory really the most important ingredients for the way that we trade because these things go in at the front. We feed these markets and these return streams to our trading systems. And the more of these we can get, the more independent ones we can get, orthogonal ones we can get, the greater the likelihood that we can crystallize the

## [11:33]

edge that we have with more precision and less noise over time. So, we're playing more hands at the blackjack table, if you will, independent blackjack tables. And that's a good thing for us. It's important for our portfolio to work, and we wouldn't want to miss out on these markets. So, that's really why we did it. and you can't get to these markets with a US master setup. &gt;&gt; One of the ideas that you mentioned with the new fund explicitly is this idea of capacity constraint and and correct me if I'm wrong, but I think you put a hard capacity of 500 million on the fund and

## [12:06]

you believe that allows you to trade these smaller markets like sunflower seeds and oats and canola and California carbon credits that you really have to cap capacity if you're going to continue to run those as a meaningful allocation within your fund. Can you maybe walk through for me why the edge you're harvesting structurally requires you to be small there? What is it about these markets? Can you talk about maybe the capacity of these markets or where the frictions lie? &gt;&gt; That's right. We do have this hard cap

## [12:38]

actually in the legal offering documents. The 500 million number is correct. And I must say that it's probably a number that might be too aggressive because this is not like science where you can say oh it's definitely 500 million like two a cent. It's a moving target. It depends on liquidity in the markets the markets that are available to us. But it also does by the way depend on position limits exchange position limits regulatory position limits. So the 500 million number is a I think reasonable

## [13:08]

and good guess, but we might actually close the fund at a 300 or 400 million level depending on how things develop. But yes, you're correct. So think about markets such as propane or you've mentioned canola and white mason, sunflower seeds, and some of these markets are brokered markets. You don't necessarily see the screen liquidity. You can find the ticker. You can type it into your front-end trading system, but it may show you nothing. That does not mean that these markets are illquid or

## [13:39]

that they do not trade. It's just, you know, the historical setup that these markets are brokered markets and that the commercials meet through tradition or evolution some of these brokers and that's how they trade. We can participate through these brokers and get access to these markets and we do. But in order to give these markets the same risk budget or punchiness, if you will, as the 10-year note and the S&amp;P 500, we need to have that cap in place because, you know, we can be a multi-billion dollar CTA and trade the

## [14:09]

10-year note and the NASDAQ and the DAX and the Boond and like all these markets and that wouldn't be a problem at all. But if you want to trade California carbon allowances and give it the same expected footprint and risk contribution and profit contribution as the 10-year note, you simply need to have that cap. We think it's fair to ourselves, but especially also to our investors. It's the best way that we can build that portfolio and we don't want to dilute it, but we want to trade all these markets because it does increase our

## [14:40]

participation in the fate lottery. If you see where I'm going with that, all these markets can have different and independent trends at different points in time. And we can't forecast which one it's going to be at some point. It's orange juice. By the way, we've had this great time with orange juice last year on the long side. We've had a great time with orange juice this year on the short side. It's obviously the precious metals markets which are very liquid and they've been star performance this year. I think with silver up more than 100% year to date, but who knows what's it going to be the next year. We want to have access to all of these and that's

## [15:12]

why we do it. &gt;&gt; I want to talk a little bit more about these obscure markets because I do think it's a point of discussion among trend followers. I'm going to broadly categorize all trend followers here and I know you guys use trend as a meaningful component of the way you trade. You guys historically maybe trade a little bit more the more traditional form of trend following than the more what I'll call quantitative form of trend following that is in practice now where it's really vault targeting each position. You guys do a little bit differently. I think it's still an open question as to whether trend does or

## [15:42]

should work in all these smaller obscure markets. There are some people who have the view that actually trend can work better in these markets if you can get access to them. Curious how you think about systematically identifying which markets you believe will have these idiosyncratic trend factors that you can then go capture after tea costs after frictions. There's this plethora this fat tail of small markets. Where are you

## [16:12]

looking to hunt? How are you identifying where you should be allocating capital? &gt;&gt; Yeah, it's something we don't do purely systematically. So it's not like we are just taking the market, taking the data, throwing it into a back test and then selecting the stuff that produces a curve that goes upwards for example. That's definitely not how we approach it. We do it in a systematic way of a checklist way I would say. So we come across markets all the time. People talk about it, brokers talk about it, your brokers send you stuff about interesting markets which can also be very obscure

## [16:43]

sometimes. So we always first check basically is there any liquidity across the curve or is it in the front contract or is it in the back of the curve? How do we access that market? Can we trade it through our existing brokers? Do we have to sign an ISTAR? Can we trade it on screen actually or do we need a specialized broker for that? And then also how does it add to the current market? So of course for us it's more interesting to have markets that are truly uncorrelated with the current portfolio. So things that are not

## [17:14]

already in there. So we wouldn't add the 20th bond market or something. But rather for example in the commodity space of course there are a lot of markets like freight for example which is completely different to I don't know rape seed. So there's no correlation at all and there's also no macro shocks that might influence these two markets at the same time. So it's a great way to add them but it's more going down these checklists and in the end you have an interest in a certain market. We establish a relationship with the broker. We get data for the market. Of course, we need that. We need a

## [17:45]

sufficient amount of data. So, if it's just three months or something, we can't do anything with that. But once we have that and it checks all the things on the checklist, mainly liquidity. I would say this is a big first point. Then we can move ahead with the market. We do not intend to be completely alternative funnel. So like Floren C for example which trades 500 markets and not the big ones but rather only niche markets but we want to add the niche markets to the existing very liquid portfolio that we

## [18:17]

already have and by that actually create the diversification benefit that the investor gets in the end. &gt;&gt; Let me just quickly add something to this. I think it's important. So last year for instance and the year before we've been speaking about Coco and Coco has been driving the returns essentially for every longerterm trend following portfolio in these years 2023 2024. I would not put Coco in the alternative market category. It's a futures market on ice that's been around for a long

## [18:47]

time. There's another one traded in London that's been around for a long time. It's not the largest market in the world, but it's easily accessible. It's on screen. Everybody can put it in their portfolio if they want to. So that's not an alternative market, but it's been moving the needle quite a bit. And this year, silver and gold and platinum and platium are moving the needle. And these are not alternative markets either. So you just don't know where the returns are coming from. But there could be a year where it's TTF net gas or UK carbon

## [19:18]

allowances. Let's just say these are a little bit more alternative. or there are markets which traditionally have not been in the largest ETA's portfolios and that's also true for white maze or rape seed or matif weed or China carbon China commodity futures by trading these we just increase the vector of possibilities essentially now what I do not want to say and I know we've heard this before is to say that these markets trend better that they have better trending properties there's all sorts of

## [19:49]

reasons that one could argue that these lesser or these smaller markets with potentially greater commercial participation have more of a trending behavior to them. But when we put it into our quant machines, the statistical significance tests of that statement is fairly difficult to make. To be quite honest, it's far easier for us and I think more apt to say that all of these markets have the same expectation over time if we can trade for a long enough period of time and we simply cannot forecast where it's coming from. So

## [20:20]

we're spraying these bets in a as diverse manner as we possibly can. We're not like Gresham or Floren Court where we're simply and only focused on these alternative markets. And I think they have great funds and great business models because they can go out to their allocators or their clients say look we're giving you something that's truly different than say the stock 20 CTA index or like any of the largest ETAs that don't have that alternative markets portfolio. And it's true. So when something like Liberation Day happens early April, they may not be taking it

## [20:52]

on the chin. They may actually have a positive day on that day because they're not exposed to the S&amp;P 500, the JGB and Euro US dollar. But we have that exposure, but we also have on top the exposure to all the other things. I want to stick on liquidity for a moment. You mentioned that a lot of these markets have no on-screen liquidity. they're rely heavily on brokers, maybe a mix of both. Given that environment, how do you determine whether these markets that you're exploring are ultimately tradable

## [21:23]

before you start trading them? Both from a trend detection perspective. You mentioned you need all this historical data to measure these trends, but also from an actual practical execution perspective, both in te costs as well as where and how you have to post collateral and getting access to these markets. How do you make sure that this is all before you start live trading something that you have high confidence is going to be additive to the portfolio? &gt;&gt; Very good point. And let's separate that into two parts. First, it starts with collaboration and an ongoing dialogue

## [21:54]

with a broker that we're going to be using or with actually multiple brokers that we might be using to access a market. That's not just, you know, one brokerage firm giving you access to say California carbon allowances. There's a few firms doing that. You want to have a chat with them or with all of them and collect market information and background and they're able to share data and they're able to share things with you verbally on a team's call or on a couple of teams calls that are important like how do you trade them? When do you have the liquidity? When is

## [22:24]

most liquidity coming in? Is there an end of day auctioning process? Some of these things you just have to know and write down and then we ask that they share that information on an ongoing basis with us and they usually do because they want our business and this is how we learn step by step you move closer to the basket. At some point, Corey, you have an understanding for, okay, this is the liquidity. This is what's being reported. This is how we could be trading it. You have to give it a test trade. Nobody's forcing you to immediately go in full size into

## [22:55]

California carbon allowances or any of these other markets that I've mentioned. Trade a few lots, see how it works. See if they can actually give it up, do a block trade, report it to the exchange, and put it down to your clearing firm at the end of the day. And that all these processes are working. And if it does, do this for a while. It's kind of like trial and error. Hopefully, there's no error and there's just learning and trial. And then you become more confident with what it is that you're doing. And you can increase the risk budget. So there's these markets that I've just mentioned where you're using a broker, you're agreeing on a trade, but

## [23:27]

you're putting it through the clearing house, through your clearing firm, through your FCM, and it's essentially just to give up to them. And then there's other markets where that does not work in that way. And these are the markets where you need an IST agreement or some other counterparty to give you the exposure. That is a little bit more tricky because now you're leaving the standardized futures markets universe if you will because you're adding another counterparty to which you actually have exposure. There's operational complexities, legal complexities that go along with that. Now these things luckily and we've hired our own legal

## [23:57]

counsel to help us with all of that experience in exactly that field like negotiating agreements you know looking at CSA what type of collateral do we post where's our counterparty located in what currencies can we post margin how frequently is that margin or the cash and the collateral exchange back to us both ways so this is a negotiation and that is not just oh we're accepting you eat what you get you know you go back and forth and back and forth and back and forth on these things and you get to a point where you like the pricing and you like the legal setup. We also like the risk setup so that you're not

## [24:29]

exposed to some weird counterparties. And these things are still marked based on settlement prices, but they don't show up on your futures statement anymore because it's an OTC transaction. So you have to import these trades and the marks through a different source, put them into a system. So there's also a bit of a technological lift that we need to do because we're now accessing different price sources and the reconciliation needs to work with these systems. But it's all doable. I mean, obviously, I can't prove that, but simply because of the fact that this is

## [25:00]

a bit more work and more complex from a technological point of view, from an operational flows point of view, from a legal perspective, from an operational perspective than say clicking away with your FCM trading front end. That's probably one of the reasons why not everybody's doing it. I've been trading based on IST agreements for a long long time in my life and one essentially reads like the other. They're all a little different. They're negotiated, but I wouldn't be shying away from them. So, a big part of

## [25:31]

the new fund is trend following on spreads. So, we've been talking about these idiosyncratic markets, but spreads are these synthetic markets that you can create, whether it's calendar spreads or product spreads or or substitution spreads. And before we go deeper talking about the expansion and adoption of spread trend trading and what you do, can you just at a high level explain what these different spreads are and how they actually capture something fundamentally different than trend, the opportunity for trend in the outright

## [26:02]

futures contracts themselves. &gt;&gt; So let's start with an overview. I think that's probably helpful in order to make things a little bit clearer. So when we talk about spreads, there's different types of spreads that exist. So, let's break them down. There's calendar spreads. There's substitution spreads. There's location or geographical spreads. There's product and crossmarket spreads, processing margin spreads, and everything else that is a synthetic spread or a basket that you synthetically create because you're putting things together. Let's go through it. A calendar spread is simply the same market. Think of natural gas.

## [26:35]

And it's one maturity versus another maturity of exactly the same market. So, just a time spread. A substitution spread is something that's different. That would be for instance heating oil versus London gas oil or you're substituting Arabica coffee versus robusta coffee or soybean oil versus palm oil in Malaysia. These would be classical substitution spreads. Location spreads or geographical spreads. Think about London copper on the LME versus Comx US copper or European wheat versus

## [27:06]

US wheat in Chicago or Brent oil versus Dubai oil, things like that. Then thirdly, product and cross market spreads. That's more like these things are not exactly connected anymore. Think about boon futures versus the 10-year note. That would be a product spread. They're both fixed income instruments, but one is in Germany, the other one's in the US, or the S&amp;P 500 versus the NASDAQ index, equity indices, both in the US, but kind of different things. Processing margin, that's maybe people

## [27:37]

have heard about crack spreads in the petroleum markets or clean and dirty spark spreads. So, how do you generate electricity? By burning gas, crush spreads from soybeans to soybean oil and soybean meal, these type of things. but also raw brown sugar in the US versus white sugar in London. That's also a processing margin or a processing step that takes place to get from brown sugar to white sugar. And then what's fully undefined is synthetic markets. People

## [28:08]

use the term synthetic markets sometimes as if it were to mean a specific thing, but it can really mean anything you want it to mean or any basket that you're creating. If you're creating a basket of stocks versus another basket of stocks, that's essentially a synthetic market that you're creating because it only exists for you and it doesn't exist anywhere else. And the way you create these synthetic market spreads is also undefined. You can take one contract minus another or you could divide one contract by another like a currency.

## [28:38]

That actually becomes incredibly complex when you think about it. It sounds very easy at the front. you're not just taking one minus the other. In the case of a calendar spread, it is actually quite easy. But if you deduct say bone futures from the S&amp;P 500, that's a different currency. That's a different point value. That's a different maturity cycle. It's no longer the same thing. So that's not so trivial. And by the way, it's nothing that we do. It's an area of research for us. These synthetic markets, I know there are some CTAs out

## [29:10]

there that trade these markets probably successfully. though we're looking at that but we're not currently trading them but the other more classical spreads that I've mentioned location time substitution these are things that we do and I think and I guess Moritz as well these things are important because they have trends at different points in time relative to the outright contract a WTI spread position be that a calendar

## [29:42]

spread or a crack spread can have very very different trends relative to say the front contract of that underlying market itself and capturing and participating in these trends is something that's very valuable to us. I guess we'll speak about some of the details later because it can get you into all sorts of interesting combinatorics and combinations of long and short spreads at different points in time and on the curve. But all of these things are diversifying elements in the way that we trade. And as you know,

## [30:12]

Cory, or I think you agree, diversification is really the thing that we're getting for free. I truly believe that the machine, our computers do not care whether they're calculating an additional spread or an outright market. It's just, you know, the code runs. And whether you run it on a 100 markets or 100 spreads or 200 things, it doesn't really matter. But if we can get an ever so small diversification benefit for our portfolio, then I think we should at least aim to harvest that because expectation it will make our risk adjusted returns better.

## [30:44]

&gt;&gt; Well, let's talk about calendar spreads and synthetics at least conceptually they just both have extreme combinotaurics to them. Let's maybe focus practically on the calendar spreads because that's what you actually do. But when you're talking about markets with monthly experies, you can have dozens if not hundreds of different permutations of spreads you can create that can represent very different things, right? When we're talking about a products that have different seasonal cycles, some spreads may capture cross-seasonal effects and some may not.

## [31:15]

And those can be again very different fundamental risk drivers and they can all have very different liquidity as well. How do you think about which spreads you should be trading? How is the machine determining which ones to consider and which ones to issue and how do you avoid that risk of handcrafting versus say letting the machine overfit? So the main thing there is really the liquidity filter that I mentioned before which gets away a lot of the permutations essentially because if you do not look only at the curve for

## [31:46]

contracts but also at liquidity and where liquidity sits for example not only for getting into the trade but also getting out of the trade which is important then you can narrow down the number of tradable combinations to quite an extent already. So you might strip it down by 70% maybe and have 30% of the combinations that are in there but still we have them in the portfolio. They are not forced to take a position. I think that's an important puck. So we are looking at different strategies on these different spreads and then we would take

## [32:16]

the one which has the clearest signal for example the best performance over a long-term allocation or one with most breakouts for example. So looking at it from different angles taking the one which is the one with the best or most promising signal and then we would run our systems on those. Some important things are we not doubling up on the spread. So we are really not pyramiding into them. So if one signal says go along this spread and there's another one as well, we would not add to that

## [32:47]

spread because those spreads can be very explosive, right? So risk management and position sizing extremely important for them. And then we also have very often effect that actually we can be long a spread in the front of the curve and maybe we are shorter spread in the back of the curve. So there are some cancelelling out effects as well that we are trading and it actually happens quite a lot. So that creates of course a completely different profile. For example, in WTI, you can be long a short

## [33:17]

dated contract and then short a longer dated contract in the one spread and then you have another spread on which trades the back of the curve with a inverse position essentially to something you're trading in the front which gives you a completely different exposure than just being long one of the spreads. that has been adding to all of the systems but it is not having maybe 300 permutations and forcing your system to be invested at all the times in all of the spreads. So, if you're modeling a continuous calendar spread, something

## [33:47]

like front month verse six-month contract, in a lot of commodities, you can risk crossing seasons, and that can create a risk that if you're naive about doing this, you can be totally unaware that you've got very different risk profiles coming in and out of what is driving the spread. How do you think about managing this risk? &gt;&gt; We do it in advance. So we're extremely aware of seasonality in a in energies in some of the softs and livestock as well. We don't avoid them. So we don't for

## [34:19]

instance say that we'll never trade the March April net gas spread which is some people call it the widowmaker winter summer spread. If there is this big cold spell at the end of March in the US that spread can be extremely explosive. We don't say oh only because of that we're not trading that. I don't think that would be the right approach, but we give it a different risk budget because these things can exhibit more volatility, more punchiness, more like boom, all of a sudden you're waking up and the thing just gaps and there's no way for you to get out. So they have a risk budget that

## [34:50]

is commensurate with that risk which is another way of saying that we would probably size that spread smaller than let's just say a July September net gas spread or a June September net gas spread which can also move quite a bit but it doesn't have that very specific weather risk at the end of the winter season in the US and the seasonalities are all different they're different in the X they're different in the energies they're different by every market so you have to research search that stuff and figure out which it is that you want to

## [35:21]

trade and how much of it you want to trade. But we do trade them and we do trade them long and short by the way. It's not just that we're putting on carry spreads and we always short a front contract and we're long something that's further down the curve. Quite the contrary. I mean especially at the moment we do have quite some exposure in long spreads at the shorter end of the curve. WTI is a great example and maybe you've seen the futures curve of WTI which has this strange looking shape of a backwardation at the front end for the

## [35:52]

next couple of months still even though that backwardation has been coming down and then a contango suggesting an excess of capacity an access of of supply further down the road. So we're actually long spreads at the front and short at the back and they're moving quite differently. So yes, seasonality to answer your question is important. And we're not naive to that. We're actually very cognizant of these things. &gt;&gt; I just want to ask a clarifying question here because there's a couple ways these calendar spreads can be implemented.

## [36:22]

Going back to that NAC gas example, you could have a constant March, April calendar spread that you're constantly tracking. And as you move through March and April, it now represents a very different time horizon that's being forecasted versus you could have a continuous front month or second month that rolls through March and April. Can you talk maybe a little bit about how you guys think about which one of these you do or if both or the trade-offs between designing these? &gt;&gt; Thanks for reminding me on the question because you've actually mentioned

## [36:53]

constant maturity at the outset of your question. Constant maturity spreads is actually not something that we do. But let me break that down. what that actually is. So you can create a constant maturity spread simply through a linear interpolation between maturities by moving and adjusting quantities in contracts say periodically daily if you will so that it will always represent a 1 month or a 3month essentially exposure. By the way, the constant maturity commodity index or CMCI, which I believe is a commodity index created by UBS something like 20

## [37:24]

years ago did do exactly that as one of the earlier versions of an enhanced exposure to commodity indices relative to say what was still then the most popular one, the Goldman Sachs commodity index, like the traditional original version. And then people were moving into more like enhanced 2.0 versions of that with liquidity profiles more distributed over time. and the CMCI was one iteration of that. It essentially worked that way with a linear interpolation. Now, if you're a bank sitting on a diverse trading book with flows coming in every day, going in,

## [37:56]

going out, a lot of netting effects, creating these constant maturity exposures is something that's relatively easy to do because it's just a little bit of an adjustment on their book. They're probably members of the exchange. to have lower transaction costs so they can you know adjust the deltas in ever so tiny quantities to get that exposure right for us that would be a much more costly exercise to do. We would essentially suffer from excessive transaction costs by adjusting the two

## [38:29]

legs on a daily basis or every second day only to keep a constant maturity profile. So that's one reason. The other reason is we don't actually want to do it because rolling these threats and keeping that constant material exposure as you suggested Corey moves you through time and it also moves you through seasons. It moves you into different parts of the year and that's actually no longer the same spread that we were targeting when we got into the position. When we're getting into a position of

## [38:59]

say we're long June, short December WTI of next year, then there's a reason why we're long that spread, it's because we've observed exactly that spread and not a constant maturity six-month version of WTI calendar spreads. But we wanted exactly that. I can't tell you the reason why that one's moving, but apparently it has moved and our systems got interested in it. So that's the one we want to have and we want to stay exposed to it and not roll it. So what that also means and I think that's very

## [39:30]

important to understand is that these positions as long as you're talking about a calendar spread in our case they have a time ticking on them. There's like a clock running down as a countdown and that countdown is driven by the shorter dated lag of that spread. At some point, in my example, the June 26 WTI contract will go into expiration and it's no longer tradable. That is when the physics take over, the reality sets in, the thing becomes deliverable. We

## [40:00]

need to be out of the position because we're not a commercial trading house. And that is like time stop the end of that spread. It will likely happen much earlier than the very end of that exposure, but that's it. And then we call it quits. we'll look at a different spread and hopefully that one has worked. And if not, as you know, we are very good at taking small losses, many of them, never a big loss. So, it can be a small loss, no big deal, but hopefully at some point it'll be a big big winning trade. &gt;&gt; That was really valuable explanation and

## [40:32]

it leads me into my next question and I want to stick with this Nat Gas March April example just because it makes these questions a little bit more concrete. But let's use 2026 as an example. As you move through 2026, March, April, the NAP gas spread, you will then have to look to 2027 after we move through April next year. And liquidity and participation and even just general pricing of that spread may be incredibly thin. And so my question to you is how do you measure when a

## [41:02]

particular spread has enough activity to support even formulating a trend and then trading on it? &gt;&gt; Very good point. And that is something that is actually predetermined, pre-selected, and not something that the machine is checking on every day. It's something that is a result of your research process of how these spreads trade. And it's actually an ongoing and continuous process. So, we're not stopping on this and only looking at net gas spreads once. We're in touch with these markets pretty much every day. We're updating our systems. We compare

## [41:34]

our life trading performance to the theoretical performance of the system. All of these are touch points where we revisit the things that we have previously researched. So in your example, the March April 2027 net gas spread is nothing that we'd be trading today. That spread does exist. You can find it. It's a listed spread. You can also probably find the 2028 March April spread already and maybe already the 2029. But like you say, if you're trading that market, it's kind of like you're the only one. you're not

## [42:05]

moving the right like there's probably somebody giving you a price but bid offer is going to be relatively wide. There's just not much going on if anything. We don't get exposure to these spreads at that point in time but it will be something that moves into our window in the early summer of 2026. So say June July is actually a period where yes we'll be starting to have a look at March April net gas but not only March April net gas all other applicable

## [42:36]

combinations in net gas calendar spreads at that point in time this is probably also important the adjacent contracts when you think about for instance July August net gas that's a pretty boring spread usually I mean there can always be something with LG or geographical event or something like that that causes that exact spread to move. But it's not a seasonal spread. It's in the middle of the summer, so probably not much is going to happen with that. But if you have more distance between these

## [43:06]

maturities, say July versus January, well, that's already a seasonal spread there. One's a summer contract, the other one's a winter contract. So, it's probably driven by the January contract in that example. simply because the fact that there's also more time between these maturities, you will have more movement. There's going to be more stuff going on that's more interesting to our systems. Going back to the potential combinatorics, if you don't really have a fundamental view as to which specific spreads should be traded for some sort

## [43:37]

of seasonal risk premium reason or liquidity risk premium reason, how do you choose within the system which product spreads are getting traded at any given time? they were pre-selected. They have kind of like a window, they need to be in that window, which is not a scientific exercise. We've decided what that window is for every market. And if a spread is within that window, it does get analyzed by our system and we will take a position. If our system tells us, hey, this thing is

## [44:08]

interesting, you should be long or this thing is interesting, you should be short because of signal strength and the number of signals that we're getting on the thing. And that's essentially it. Then we put the position on. As Morris was saying earlier, it's then important to not lose sight of the risk management and the sizing of these things because they can be very erratic, very explosive at times. It's risk management first and we need to take the returns that the markets then give us based on the position that we've established. But with these spreads, we want to on the

## [44:38]

side of caution and not have the same exposure to a seasonal spread, for instance, net gas, as you mentioned, as we would have to say just an outright long exposure in WTI, which is much more easy for us to get out if something goes wrong. Obviously, it can gap as well, but the propensity of WTI, yeah, sure, nothing's impossible. But for that thing, gapping say $30 by next Monday is much less likely than for net gas March, April to do an explosive move. Let's talk about the riskmanagement side

## [45:10]

because as you've mentioned, these spreads can have much lower volatility. Again, depending upon the combination, but also very dependent on where it is in the life cycle of the spread. I would imagine, and correct me if I'm wrong, if you're looking at March, April today, it's likely going to be a much more volatile spread and then it will get increasingly volatile as we approach sort of event horizon versus how it was 6 months ago where you're probably pricing on seasonal averages versus seasonal specifics and idioyncrasy. So

## [45:42]

talk to me about how you think about sizing these both outright relative to the other futures markets you trade as well as perhaps over time as they risk getting more and more volatile. &gt;&gt; So we don't have the time component that you mentioned in the sense that we're modeling that a spread becomes more volatile as it approaches first notice day or expiration which by the way is correct. A good example of this, I mean everybody can do this. Have a look at just front month spreads. So the first contract versus the second contract and essentially any market where the front

## [46:12]

dated leg goes into first notice or into last trading day, the end of the month for energy markets or whatever date it is for cocoa and sugar and see what happens. You may have very orderly spread behavior until say 10 days before that first notice day is there and then all of a sudden because you know there's commercial participation somebody needs to get out of the market or somebody needs to get a hold of the physical commodity and these things can become extremely volatile and sometimes on the

## [46:43]

last or the penultimate trading day you have massive moves in the spread which are unforcastable. So that's just one thing where we say just no point for the way that we trade or what it is that we're targeting in terms of our return participation to be participating in essentially the roll of the dice or the flip of a coin in the last three trading days of a calendar spread because it could really go either direction. So that's one of the reasons why we don't model that because we don't really have the exposure at that point in time

## [47:14]

anymore. But then to your question like how do we size it relative to the outright markets it's simply a different risk budget. So when you think about okay we're giving an outright market a risk participation or risk budget of X basis points of our closed trade equity for a spread it could be half of that X basis points on our closed trade equity because it could be that it just exhibits twice the amount of fall or risk and could cause a lot of damage to the portfolio if it does. No, obviously

## [47:45]

if it doesn't do that with the benefit of hindsight, you would always say, "Oh, I should have sized this much larger. We would have been so much more different than other CTAs, uncorrelated to our peers, better performance, all these other things." But honestly, Curry, that doesn't really matter. If you're always comparing yourself to your next peer, you're driving yourself crazy. I think you need to forge your own path. And the most important thing of that path is that we're still around in 30, 40, 50 years when we retire. in trading, the big traders, the reckless traders, the ones that take big positions. Yes, there

## [48:16]

are some great ones out there, but there's also so many ones that we never hear about because their funds are no longer around and their accounts have blown up. That's the most important thing that that doesn't happen. We're very aware of that and that's why we're careful with these spreads. We don't want to avoid them because they're great. They add to our portfolio, but they're different type of kid, different type of baby in our portfolio that misbehaves and screams at at times. As we've touched on a number of times here, these spreads have different life

## [48:47]

cycles. You can create spreads that cross seasons and move across seasons. They roll towards convergence, for lack of a better phrase. There's sort of almost like a time, a theta element to how they behave. How do you model or respect that life cycle? So the system doesn't end up holding spreads that never really move. You have to have an expectation that these spreads are going to move enough. I can imagine there might be certain spreads, they never embed that risk premium or they never capture that volatility. How do you make sure you're actually identifying spreads that do have the potential to have those

## [49:19]

outlier moves that you can capture? &gt;&gt; It will be essentially like a trend following system. So think about September October WTI or September October heating oil. That's a very boring spread. Most of the time our system will go through it. But I wouldn't recall one instance where we actually had exposure to that thing because it's kind of like oh you have a one month distance between these two things and in all likelihood it hasn't moved very much. So our system will just

## [49:50]

say look I mean there's nothing there's no breakout. there's just no trend in that thing should just forget about it. It's not going to get selected. But something that's further apart will have potentially some breakout to the upside or to the downside and maybe quite a few of these across different time frames and that's when it becomes interesting. So this is how we go about these things. And it's not just the calendar stuff. It's the other spreads that I've mentioned as well with the exception of the synthetic markets which we currently do not trade because we find them very

## [50:22]

easy to talk about and very difficult actually to practically implement with all the different ways that you could possibly do this. But this is how we go about this. We feed it to the system. If it does produce the signals then we want to have a position and if not then we drop it. Another question on the risk management of the spreads, especially where you're doing these very specific calendar spreads for the longerdated spreads in particular. Let's just use it as example a June December spread. As

## [50:54]

you approach June, in most cases that I'm aware of, the beta of that front month contract will go up sometimes much more than the back month contract. And so you're rolling towards expiration, you risk that that spread actually ends up looking much more like the outright front month contract and the betas become very mismatched versus how they would have looked 6 months prior. How do you think about managing the ratio of that spread to make sure it doesn't just

## [51:25]

become outright beta? &gt;&gt; Yes, very good point. You're absolutely correct. If you got into say the June December WTI spread 26 in April of next year, which is one month before the June contract expires in May of 2026, then yes, I mean that is very much going to be connected to the WTI front price movement at that point in time. No guarantee, but the beta will be relatively high. There's people that

## [51:57]

then will create a either volatility adjusted spread, some ratio spread, or they use some like combination that increases the quantity of the back month relative to the front month so that there's more like of a beta netting effect happening between these two contracts. So this is something that we don't do. We don't actually get into that spread if it doesn't have a certain life expectancy still available. We're really not interested in putting on a spread in a trend following trading system that has 12 days to live or something like that. the trading costs would be too high. With our long-term

## [52:29]

approach, the profit expectation would be too small. The risk of getting stopped out on a bad move would be too big. So, we don't do that. So, we have exposure in general. I don't want to rule it out. There could be some extremely crazy move where we may actually get interested in that spread. But in general, we have exposure to some things that have three, four, maybe 5 months to run, but things that are already liquid. And with these, you could think about a beta adjustment of

## [53:00]

one leg to the other or a volatility adjustment of one leg to another or a notional adjustment of one leg to the other because the prices of these contracts will be different. WTI one year down the road is trading at a higher price than WTI, the front contract right now. So you're actually trading more US dollar notional with that for dated contract. That's also not something that we do. We trade the same number of contracts on each leg. So this creates a notional mismatch if the curve isn't horizontal. That creates a

## [53:33]

volatility mismatch because the volatility of these two contracts isn't going to be exactly the same. That creates a beta mismatch because the beta of these two contracts isn't exactly the same. So we could be accused of well you're not hedged but what's the point? We don't want to be hedged. We want to be participating in the spread as it has been presented to ourselves or as it has presented itself to us through the data as a onetoone unit spread and we want to

## [54:03]

follow along as this happens. There's no correct way of doing that correct in quotation marks. All of these approaches that I've just described, one of them can work better at one point in time and the other one works better at another point in time. And over time, over long long periods, and we've tested this, they kind of come out at the same end. Sometimes you underperform a little bit with the constant unit sizing. Sometimes we outperform a little bit with that constant unit sizing, but in the

## [54:33]

direction we'll be on the same path. It's one thing as I mentioned in the beginning where the avoidance of complexities is actually a good thing. It's very easy to torture your mind and your brain with the perfect sizing of spread combinations and you will definitely find something in the data that will tell you oh you should exactly be doing this. You might also be very easily fooling yourself playing around with these things. So aams razer keep it simple. We find it much more important to diversify across many markets, not

## [55:03]

just spreads, but the outright markets and just keep going with them. &gt;&gt; I want to change gears a little bit here now to talk about some of the new frontiers of the research that you all have been working on. I know as you've been setting up this fund, you've been very focused on smaller idiosyncratic outright markets, all these different types of spreads that you can trade. I know you've also been exploring prediction markets as they've become more popular and much more liquid and could actually support potentially some trading. So these prediction and event

## [55:34]

markets that have become very popular on paper at first view they seem like they could be highly diversifying compared to other markets you could trade. Do you find that they have the potential to be compatible with trend following? &gt;&gt; That's correct. We are looking at them but more out of interest and less from a trend following perspective. They can be highly diversifying looking at for example sports betting in general. There's probably nothing in your portfolio that is anyway related to the

## [56:05]

sports betting space. But there also of course other ones where for example you're betting on presidential elections or even on cryptocurrency moves directly where there's some correlation to the existing portfolio. But let's focus on the potentially uncorrelated ones. Why do we don't trade them? I mean they first of all are still a pretty small market overall. So it would be tough to size them in a meaningful way for the existing portfolio and even getting them into the portfolio. But the main thing actually from a trend following perspective for us is that they just

## [56:36]

don't offer the right risk profile. So what we are doing in trend is always betting on strength. So something keeps on rising we are getting into the market something is falling we are shorting that market. But in prediction market it's completely the opposite. If something is rising kind of like the odds are rising from 20 40 60 cents and I'm getting in my potential win shrinks actually from initially 80 cents to win on the dollar to then in the end maybe only 40 cents to win and that's very important for trend following. We need this unlimited upside for something

## [57:08]

where we want to be in that market. So we want to have controlled downside, small downside, unlimited upside potentially, which is by the way also some argument some trend followers make for not shorting assets or stocks that are very close to zero. So for example, you wouldn't short a penny stock because it also has a very adverse risk profile. You're basically shorting something which can at best go to zero. So you're not making a lot of profit. And the same thing also applies for the prediction markets. If your max payout is $1 on the

## [57:39]

bet that you are taking, there's of course a lot of other things, the market itself is very young. If you've played around with it, you will find out that also the resolution of these bets, how an agreement is reached is sometimes a little bit murky. So last year especially like I think it was last week there was already again an incident where actually the way the prediction market polyark resolved one of the bets was questionable at best. So there was a ongoing bet on I think the declassification of classified material

## [58:12]

on alien existence in that space. So the bet was basically will the Trump administration declassify classified documents until the end of 25 and the bet was trading at probably 1 cent or something heavily leaned towards no nothing got declassified but then someone proposed a resolution to the market and said actually yes in September there was some declassification of classified documents. Someone else disagreed on how these prediction markets work. the community cannot agree on a correct

## [58:42]

resolution of the bet then the token holders of another token basically involved in the process the so-called Yuma token and these are sometimes big whales who have also in the past skewed the results towards their favor there was another incident this year with a Ukraine mineral bet in I think it was March 25 where that actually happened where some of these Yuma token holders had a big position in the underlying betting market and then foster resolution in his favor. So there are

## [59:13]

just situations where you are basically introducing or you at the will of secondary effects which you can't control. So I would never add this to the portfolio to be honest because at that moment it's not about the better being right but it's just about how easy is this market to be manipulated. Who is the own token holder? there's an risk for example of the 51% attack similar to Bitcoin in these Yuma tokens and it opens up a whole range of different questions. So, I personally like playing

## [59:43]

around with them more from a VC perspective. Maybe buying the two cent option on some extreme outlier move, which can be interesting, but from the trend perspective, I think it's just too early and too ripe for manipulation to really include them. And of course, the whole payout thing is just not something we are looking for. &gt;&gt; And importantly, the exchanges, we want to trade stuff. We're regulated by the CFTC and whatnot by Baffin and we want to stay with markets that have a

## [1:00:14]

transparent and objective pricing where an exchange where there's a settlement price and where we can trade through clearing houses. That's important. We don't want to connect to any of these betting exchanges. But as Morris was saying, it's kind of interesting that that stuff is coming up. It's becoming more and more popular. I think especially in the US betting on whatever the next game of the Dodgers there's a market for that stuff now. Wherever there's markets is intriguing but it also needs to be something that is

## [1:00:45]

practical for our fund. &gt;&gt; Well I know they'll have hit peak saturation when there's an academic paper that comes out that talks about the resolution complexity risk premium. &gt;&gt; Exactly. &gt;&gt; That's when they'll have made it. I know you're also working another area that other quants have looked as well is outside of price trends looking at economic trend models and this is something you've been applying what's called case-based reasoning to to try to map today's macro environment to historically similar patterns. Love to get a sense from you what are you learning from your explorations in that

## [1:01:16]

direction? &gt;&gt; That's a totally different topic. This is something you can apply to actually the the universe of futures we are already trading and that's why it was so interesting. There was two papers actually one in 2017 by AQR and then a follow-up paper in 25 I think where AQR introduced so-called macro momentum. So instead of looking at price momentum they looked at underlying macro variables and matched scenarios to what was happening if yields go down usually stocks go up. That's kind of the rule.

## [1:01:47]

And then based on that rule, if I define a trend by that way and say I'm going long stock markets, once yields go down, what happens? Do I get positive performance over time? And they actually in the 2017 paper already demonstrated that it worked in the back test 25. They really revisited it like a true out of sample, which made it more interesting. Kept the rules the same and it still worked. And that's when it popped up on my screen and I thought I could play a little bit around with a rule book thing. not feeding it as very strict

## [1:02:18]

investment rule book but rather this case based decision theory which essentially looks at historical scenarios that happen and also includes price for example. So it can include any macro variable but also price variables also draw downs and volatility and says okay in that scenario in the past what happened next over a certain amount of time what was the probability based on what we are seeing today that we are ending up in a given path essentially so it's a very lean AI framework comes from

## [1:02:49]

the machine learning space and of course we tried it out in our universe and essentially was surprising that it was capturing trends as well so very similar to the AQR paper had a low correlation to our price based models. So it was not the same trends but something different but on the other hand it also didn't make its way into our model suit at the moment. So everything we are currently trading is completely price based. That's also for a reason because one of the things and one of the takeaways from these models is always even if you're

## [1:03:20]

looking at very clean data which is put together by a statistical bureau like CPI or unemployment then you have the problem that from time to time of course you have a lack in the data so you have to look at a real-time data so the historical corrections have to be included and then on the other hand there are some instances where actually the data is just not there. The advantage of the model that we have been using is that it does not really care. So if there's no data there, it can stay out of the market. It will just say

## [1:03:51]

there's no big confidence behind my decision to go long or short. So I'm just staying away. But in general it creates some complications if kind of like like this year CPI data isn't released or never released at all or it's released two months behind schedule something like that because if we are going forward 2 years maybe we have to correct for that and at this point in time for example we could not take a decision based on for example CPI so it might be that until September CPI was the most important factor in the macro model driving the trend telling me to go

## [1:04:23]

long one market and short the other and then suddenly I'm lacking a data point. So what do I do now? So that's one of the complications in general just with alternative data. I think it's also another lesson and that's also transferring to all our existing models that we should never force a model to be in a position because if there's just a lot of uncertainty around the inputs for example or there's just no trend there then why force the model to be in a trend at all? I mean having no position on in one of the markets is a position

## [1:04:55]

as well. &gt;&gt; All right gentlemen we have come to the end of the episode and I am asking my guest this season all the same question to finish the episode which is outside of everything we just discussed outside of work. What is something that you are currently obsessed with? Could be an idea. It could be a piece of music. It could be literature some art. It could be something you're working on with your hands, just something that you are currently obsessed with.

## [1:05:26]

&gt;&gt; My obsessions, Cory, haven't changed. I'm obsessed by the same things, which is really like playing tennis. I'm looking forward to the skiing season here. That gives me a lot of energy, a lot of joy. Playing a tennis tournament on Thursday this week. So, we're putting on all that work. We're looking at data. We're trading. We have this life as quants as you do. And the release valve for me is well the family, the dog, kids, but also sports and that's especially records. So that's what I love. &gt;&gt; So for me, I'm still a big tea head. So

## [1:05:58]

tea drinking and taking some downtime is very important. But then also health has probably more entered the space also through tea, but also nutrition itself. So I'm also going more to the gym again, which is good. So I'm always interested in that. Not tennis. That's something where I'm staying away from. I played once with Moritz and he was chasing me around the court. So, I'm not doing that again. I rather challenge him to a bench press challenge or something like that. Pull-ups. That's okay. &gt;&gt; I wish I had your nutrition. I mean, I can tell you I'm very good on the

## [1:06:29]

Christmas cookies and the gummy bears and all that type of crap, but keeps you awake. &gt;&gt; This is the season for the seasonal bulk. &gt;&gt; Well, gentlemen, thank you so much for joining me. Really enjoyed this and hopefully we won't go another three and a half years between the next one. &gt;&gt; Thank you, Cory. Thank you.
