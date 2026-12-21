# Flirting with Models S6E2 — Jeff Yan: High Frequency Crypto Market Making & the Hyperliquid Exchange
**Source**: https://www.youtube.com/watch?v=HqCksxcX49w  
**Speakers**: Corey Hoffstein × Jeff Yan (Hyperliquid Founder, ex-HRT)  
**Caption source**: YouTube auto-captions (no manual subtitles)  
**Last timestamp**: 1:12:16  
**Chunks**: 140 (~30s each)  
**Total words**: ~13,751  

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content (Corey usually asks questions / introduces; guest gives detailed technical answers).

---

## [0:10]

hello and welcome everyone I'm Corey hoffstein and this is flirting with models the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy Corey hofstein is the co-founder and chief investment officer of Newfound research due to Industry regulations he will not discuss any of Newfound researches funds on this podcast all opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of Newfound research this podcast is for informational purposes only and should not be relied upon as a basis for investment decisions clients of Newfound

## [0:41]

research May maintain positions and securities discussed in this podcast for more information visit thinknewfound.com this episode is Jeff Yan founder of chameleon Trading Jeff began his career in high frequency trading at Hudson River but soon moved over to the world of crypto where he built one of the largest market making firms in the space after Jeff gets me up to speed with the basics of high frequency Market making we dive into some of the more esoteric

## [1:13]

components particularly with respect to centralized crypto exchanges these include infrastructure quarks adversarial algorithms and why hft p l might actually be predictive of medium-term price movements in the back half of the conversation Jeff explains the problems he sees with current decentralized exchanges and introduces hyper liquid a new decentralized trading platform built on its own blockchain to provide performant order book execution for Perpetual Futures please enjoy my

## [1:46]

conversation with Jeff Yan [Music] Jeff welcome to the show hitting it off early in the season with some crypto here we're gonna see how the audience responds but I think this is going to be a fun one because we're talking high frequency trading maybe even digging a little into the secrets of high frequency trading and then in the back half of the conversation going to be talking about protocol design which is a whole different new area of Quant thinking so really excited to have you on thank you for joining me great to be

## [2:16]

on koi thanks for having me let's start with the typical stuff for guests who maybe don't know who you are or haven't caught on to your quickly growing Twitter stream let's get into your background a bit My Story Probably sounds pretty similar for a lot of hft folks out there I graduated from Harvard the computer science and math went straight to Hudson River Trading which is one of the bigger market makers and tradify I work on U.S equities we've had a great time there it was the perfect environment when I joined it was about 150 people I know now it's a lot bigger

## [2:47]

can't say enough positive things learned so much got to work on the most interesting problems perfect mix of engineering and math this is like paradise for a Quant but 2018 came along and with it the crypto Mania of building smart contracts on ethereum read the yellow paper and it just clicked and I knew that this was going to be the future and so I left to build sort of an L2 exchange protocol it was in the format of a prediction Market because back then auger had found a good product Market fit but we were interested in the

## [3:19]

exchange technology so raise the money moved out to San Francisco to build this thing built a team but kind of shut it down after a few months because we realized it was not the right time a lot of regulatory uncertainty and really couldn't find users people barely knew how smart contracts worked really were interested in speculating on tokens and not really defy at the time so shut that down did a little soul searching traveled and ultimately decided I want to go back into trading because the day-to-day was a lot more

## [3:49]

interesting than struggling to find product Market fit so contemplating going back into the industry joining some company but thought maybe I would since I knew all this about crypto from building I would try to trade crypto first and so started as a bit of a side project but quickly saw the opportunity there and scaled it up really way faster than I thought was possible I was surprised by how inefficient the markets were so in heads down building that for maybe at this point almost three years I really seriously started early 2020

## [4:20]

which was great timing kind of got to grow with the market so as the market 10x even like 100x and volume we kind of grew With It ultimately our market share ended up being one of the biggest centralized exchange market makers and about a year ago we started looking at defy trading and sort of really reminiscent of when we started centralized exchange trading and that there were a ton of inefficiencies but in this case the protocols themselves were quite poorly designed and we also saw this demand for truly

## [4:51]

decentralized product after the whole FTX thing people were finally catching on to the not your keys not your coins counterparty risk that kind of stuff basically it clicked for us that this was not the right time to build the decentralized exchange and so we've been sort of at that for maybe a quarter a little more than that now and the hft stuff is still running in the back autopilot maintenance mode but we really focus and excited about building this decks at this point well a

## [5:21]

lot to unpack there and stuff we'll get into the conversation I'm excited to talk about learnings you had in the high frequency space and how that ultimately has influenced your design of this decks but I want to start with the basics of high frequency when I talk to people who are in high frequency trading it seems like one of the biggest decisions you have to make is this concept of making versus taking it seems to be a very clear Line in the Sand of it very differentiated strategies and what it

## [5:52]

takes to succeed with each of those types of strategies it's hoping maybe you could explain the differences and how those differences have implications on the choice of strategy design infrastructure and need and even the research process I've been thinking this is their first big decision that you need to make when you're starting hft and I think high level I will say there are more similarities and there are differences at the end of the day you are doing this very infrastructure intensive latency sensitive trading but in many regards

## [6:25]

they are opposites as well so the first big difference is that I would say making is more infrastructure heavy and taking is more stats math model heavy I think the best way to decide between the two is just what sort of work what sort of research are you inclined towards maybe like a concrete example like when you're Market making you're kind of at the whim of people coming in and picking you off you can't really afford to slip up you often have large implicit exposure by

## [6:55]

being levered up and having open orders over many instruments many price levels and if you screw up really that heavy tail is really going to be painful whereas you can have a strategy that takes once a day and it can be a really good strategy and it can be high frequency it could be news based it could be some sort of Niche signal but you have the luxury and because of that you have the luxury to be much smarter if your thing is slow most of the time doesn't trigger most of the time that's okay as long as when you do trade it's

## [7:26]

good but with making if you're doing well 99 of the time one percent of the time you're a little slow and can't keep up with the data or you're going to lose enough money during that one percent of the time to negate your p l from the other 99 that's the fundamental infrastructure versus model difference between the two is it too simplistic to say with taking you expect the market to move in the direction in which you're trading because you're willing to cross the bid ask spread and so you expect the market to keep moving versus making you're

## [7:56]

hoping the market doesn't move someone's crossing the spread to meet you and then you're hoping the market doesn't move so that you can then sell across the spread again is that a fair difference like one is hoping the market almost stays flat in the time frame of the trade and one is hoping there's a directional move yes exactly so with hft we like to Mark out to pretty short time Horizons but this is kind of true in general like no matter what frequency you're trading at the instant you take you're actually suffering a loss so you're marking to Mid your instant suffering loss and you're only going to be profitable on

## [8:28]

average if like you said over whatever her predictive Horizon you have the price on average compensates for that immediate loss plus fees was making the initial p l is the highest it will ever be you just made a spread but you're banking on that not being on average average selection and so necessarily when you make if you sort of average out markouts of your trades that p l will Decay over time but your hope is that it doesn't Decay past zero in our pre-call

## [8:59]

you mentioned that one of the most difficult aspects of scaling up your business was actually not on the research side but on the infrastructure side I saw on Twitter you said something to the effect of knowing how to normalize data isn't going to print you money but without it you definitely won't hoping you could talk about maybe some of the biggest lessons you learned in the infrastructure side of the equation and why you think it's so important so your question sort of has two parts and they're pretty tied there's the trading

## [9:30]

infrastructure and then there's the research infrastructure and so like data cleaning falls in the research it's more like statistical practices whereas trading infrastructure is like pretty unique high frequency trading and so both are super important the stat stuff as I guess more well known but probably worth emphasizing that it's the regime of noise sort of signal to noise in high frequency trading is orders of magnitude higher than most things people study in Academia and so filtering outliers is exponentially more

## [10:02]

important if you don't think about this stuff correctly if you really just ignore all the outliers then your model is going to be screwed over when the sort of Black Swan tail events do happen but if you don't filter them and normalize them correctly then dollars are going to basically determine your entire model concretely I think depending on what you're doing using things like percentiles can be a lot more robust than using the actual values but we are using actual values then are you throwing out the outliers are you clipping the outliers these kinds of things have very big effects

## [10:34]

on the infrastructure side I think the biggest lesson we learned sounds kind of silly but you really need to learn this firsthand you need to look at the data you might think you're super smart you have this great pipeline that will clean the data and give you the inputs you want your models but actually it's impossible to spend too much time looking at data like you're always going to learn something new and so when starting out it's just like write down all the raw stuff you're getting from the exchanges and just comb through it look for outliers sanity

## [11:04]

check things I think a super pretty crazy example of this is at some point some Exchange add some bug on there feed machines and flip the price and size fields on I forget if it was the bookstream or the trade stream but regardless it completely messed up our internal counting code imagine like bitcoin's price and size being flipped so 20K 0.1 being recorded at 0.120k

## [11:34]

and I super mentioned everything and I think a lot of firms probably shut down immediately or quickly recover an extraction alternative data source but things like that you really want to be close to the raw data because no matter what logic you write it's not going to be perfectly robust I guess another tip is really focus on timestamps so exchanges will often give you a bunch of time stamps with their data and it's kind of up to you to figure out exactly what they mean with each timestamp and this is important in terms of understanding the Black Box in terms of

## [12:06]

your latency like what are you measuring exactly and seeing if you're keeping up for example or if they're sending you garbage timestamps are a great way to distinguish between these different cases one of the things that I see discussed a lot among high frequency Traders is this concept of fair I know it's something you've written about a few times talking about making sure someone's trading around Fair what is fair how do you measure it why is it an

## [12:36]

important concept I think fair means something slightly different for every Trading berm it kind of speaks to the style of trading they're doing but at a high level what's in common is that fair sort of incorporates your modeling into a predicted price it's really useful abstraction because it splits this problem of writing a profitable strategy into two I would say a comparably difficult pieces depending on your strategy and that is the predicting the price piece

## [13:07]

and the executing your orders piece I guess this kind of goes back to the making versus taking questions you asked earlier but like making is heavier on the execution side whereas taking as heavier on the modeling side and so basically taking your spend almost all your time thinking about this fair price and I think what goes into it is really up to you as a Trader like what kinds of data do you think you have an edge processing over over the market like where are the markets inefficient I guess another thing is like there

## [13:37]

doesn't have to be one fair price you might have multiple fares as inputs to this more machine learning Style Trading you might have like a one second prediction and one day prediction and your execution strategy may use these in different ways the optimization problem can be different in p l space but I think when it's starting out you can get very far by just doing a clean cut and saying all right I'm gonna put my work into first just coming up with a number which is what I think I will trade around like I'll quote

## [14:09]

around this I'll use this number to cross the spread this will just be like my Oracle and then working around okay I have like this Oracle price it's given to me what's the best way I can execute around it and so could that be something as simple as you're looking at one exchange and you might say just throwing this example out there almost all the liquidities at binance I'm just going to assume the price at binance is fair and then if other exchanges are lagging that by milliseconds or seconds you might be using binance as fare and okay I can

## [14:40]

cross the spread at okx or something like that because there's you're expecting this catch up across a different exchange and then there's other maybe statistical ways of estimating fare where you're not taking truth from One exchange but you're trying to use other Market book related signals to come up with a fair is that a fair explanation or idea yeah that's the right idea so I think using the most liquid venue as the fair is a really good first approximation and I think before I started crypto I think

## [15:10]

way back in the day this was probably the best way to go about it because it were 10 arbitrages between the exchanges the problem was like how do you move money between them not like how do you predict the price and so this would have worked super well these days there's it's been an interesting trajectory where it's been splitting splintering of liquidity and then some sort of consolidation towards binance especially recently and so the thing you mentioned is probably a very good place to start it's like just use Finance is fair that being said I think you need to be careful when just using an external

## [15:41]

source as a fair yeah maybe okx is lacking couple milliseconds behind and maybe it's not it's not gonna be this simple these days but let's say there was just like an opportunity to close the art of each time binance moved because nobody was lifting orders on okx so you do that and it'll work most of the time but then it's crypto so okay X maybe okay they go into wallet maintenance and it's no longer possible to withdraw or deposit this coin at least between binance and KX and now suddenly you'll see the ARB can't be closed and the Market's diverged and if your Affair is just Finance price then you might get screwed

## [16:13]

so there's always subtle even in the super simple example it's never going to be as simple as okay here's a number that I pull from some feed and that's my fair but it's certainly a good first approximation that leads nicely into where I want to go next which was around the idiosyncrasies of crypto exchanges and just that historically reputationally they are notoriously unreliable from a technology standpoint you gave the example earlier of the dirty data where price and volume got

## [16:44]

swapped broken apis poor documentation not all the API endpoints are always documented some of them are hidden sometimes you can have different parameters that no one actually knows about I think you had a great Twitter example about that recently about being able to skip the risk engine or have a risk engine run in parallel stuff that is completely undocumented that is interesting examples of orthogonal alpha that doesn't necessarily have to do with price prediction around Fair how much Alpha is there in things like simply understanding the API better than

## [17:16]

your competitors or measuring the latency of endpoints correctly versus say more traditional statistical Alphas where you're trying to use the order book to guess pressure and Direction the Tweet you're referring to I think was one of my more popular ones which I still don't know whether it was an April Fool's joke by the way I guess April Fool's past so I'm allowed to say it was a joke but it's closer to reality than people think so I think the real joke is that it's actually kind of

## [17:48]

true I've been meaning to do a follow-up on that that's a good reminder I should go and tweet that after this podcast but I think your intuition is good I think when you work at a Quant company you start to develop preferences or maybe you come in with preference of what you want to work on like oh yeah I studied math so I'm just gonna make cool machine learning models and find signals and generate Alpha that's what matters because that's the hardest thing to do and I think that kind of attitude maybe works at a big company because people

## [18:20]

are so specialized but if you're trying to run hft on your own then you're not going to get anywhere that attitude so the sort of dirty work that you're mentioning understanding the API as well seeing what's missing in the documentation measuring latencies this kind of stuff is super important my mental model for high frequency trading is or really just like things in life is that it's like a product of many numbers so as a Quant you know I still want to be quantitative about it it's

## [18:50]

not additive your efforts into different bins are additive in those bins you might make your model a little bit better maybe you like spend 10x time in it like make 10x stuff Delta there but at the end of the day it's the product so it's like infrastructure times model for example as a concrete example if your infrastructure is at one and your modeling is at ten then where you're going to spend your unit of work like obviously you can mathematically see you should always work on the thing that is smallest and the tough thing about hfp is like it's kind of hard to know what

## [19:20]

these things are in the formula for like animals playing together when we started we thought it would be modeling work but it's important to sort of have this meta-analysis of like wait am I actually doing the most important things and you quickly realize that it's not obvious and there's a lot of Edge and just like knowing what to work on third to work is super important it's always about getting the lowest hanging fruit the 80 20 principle I think especially during when things are going well it's easy to fall into the Trap of like all right I got the basics down like let me go

## [19:51]

let me go do some like cool machine learning research and do the Innovative stuff and we fell into this trap as well not that there isn't any Alpha there but it's a lot of work for like diminishing returns and so when you're on a small team and there are still a lot of opportunities and your strategy is doing well it's always good to like actually ask yourself and be honest don't be convinced by what the data tells you you need to work for those who are keen on starting out in high frequency trading and crypto you've recommended that they either just

## [20:22]

go make markets on binance and focus on Alpha generation which I sort of interpreted as taking not making or picking some long tail exchange and trying to figure out the infrastructure quirks around that long tail exchange and that's a good source of edge can you elaborate on why you think these are the two best Avenues and how the approaches differ it's a bit like the bell curve Meme and you just don't want to be that guy in the middle in this case if you view the velcrove as

## [20:52]

like the exchanges then the big problem is the middle exchanges maybe say like no rank two through seven or something you have a lot less volume in binance but about the same level of competitiveness and toxic flow and the flow can be worse than binance because at least Finance as we know the reason your volume is so high is that they have complete Stranglehold over retail volume I don't know how they do it but they do that's just the numbers speak for themselves and so you don't get that padding that like nice mix of toxic and

## [21:23]

Retail flow the big hft firms have all onboarded the top I don't know how many like let's say top 15 they've definitely onboarded and so they're going to be trading full capacity taker strategies and you're not going to get much juice there so if you're willing to like challenge yourself to do that super scalable large centralized exchange trading strategies they just start with finance and it will generalize as well as it does and there's no point in studying in the middle but the other thing you mentioned is again you can also be like super left the bell curve there's no

## [21:55]

shame in just like finding a super small opportunity something that is overlooked by the big players or just doesn't have enough capacity for it to be worth their time and I think Niche infrastructure is a super good example of this exchanges are written by people so just like in with dexes the protocol designs can be just outright dumb you can see this to a lesser extent on a lot of how smaller centralized exchanges goes to write their Tech and if you're the only one who has this insight into how that works then that can be a strategy

## [22:27]

infrastructure is actually like often a big source for Alpha and there's not such a clean line between the two and in this case you have a problem it's not really a problem but like you might be concerned oh this doesn't generalize like okay I understand how attack on this random small exchange works that's not to help me on finance and yes that's true but I think people undervalue just having something that works live that should just be everyone's number one priority and it really shouldn't matter how small I

## [22:57]

guess there's sort of a floor on like how small it can yeah unless you're looking at like super weird things if you're training someone a volume like you're gonna make some money and if that is high sharp distant and robust to sort of tail events then you've got something that 99 people don't and yeah did maybe the exact strategy doesn't generalize but in my experience you get the Reps in for the full research Loop like putting things into production you learn so much during that that then even just scrapping it and going for binance at that point will be just orders of magnitude easier and also like often

## [23:29]

little things like yeah maybe the tech isn't like exactly the same on other exchanges but you start to notice these principles and you start to get this Fountain of or just like endless stream of ideas from other things that already work and those types of ideas tend to be way better than things you just out of there I think there's a lot of value to both coaches I'd say if you're not sure then start with the small stuff often and then start with the big stuff honestly just try both you use this very toxic flow and you define what toxic

## [24:00]

flow is for people who've never heard that phrase before it's basically informed flow so a mental model for how I saw crypto grow up was when I came in it was already a little bit late so I can only imagine projecting back in time what it looked like but even when I came in it was quite a lot of retail and there were big players playing but the balance was still that there was not enough liquidity for what retail is demanding and so retail flow is like what you want to Target the super obvious things are like you just write

## [24:31]

generic maker strategies that post liquidity like we talked about earlier with making versus taking if retail comes in and trades against your making orders you're going to keep most of that spread that they crossed you just do that and it makes money and so that's a strong sign that flows by and large retail but over time you see like people notice this they put up their microstrategies and then when there's more liquidity from the makers it suddenly makes sense for people to run taker strategies and spreads get smaller people compete to capture this really good retail flow and then the

## [25:02]

takers suddenly come in and start picking off bad maker orders this is just how markets evolve there's a lot of value that the takers provide as well it's not clear that the makeup orders are all market makers and they take orders are retail it's a bit of a mix and so the best Market is just in my opinion it's just one where people are free to trade but from the Maker's perspective these takers are super annoying like they used to have this super easy strategy where you just like put orders out and like every time we got hit you made a little bit of money but all of a sudden this like one percent tale of Trades you're getting you're losing 10

## [25:32]

basis points on and that always love one basis point you're collecting from all the retails something like that a bit of a mental model so yeah the toxic flow is basically these figures and it kind of depends on who you're asking whether the flow is toxic so it depends on the strategy you're running but there's this General split between retail and sophisticated while talking about sophisticated flow that I'm I'm sure any high frequency Trader would consider toxic is the idea of sort of an adverse algorithm that

## [26:03]

tricks your algorithm so crypto is was is in many ways still just the wild west and there is a degree of explicit Market manipulation that would likely be considered illegal in most traditional markets and it will be used against you to trick and exploit any of your automated high frequency trading strategies I would love to know how much you ran across this kind of adversarial Behavior maybe you can share an example of an experience you had in the wild and

## [26:36]

having run high frequency trading strategies how you think about protecting yourself from it it is indeed the wild west I think the positive way to look at crypto is it's also an experiment your perspective matters a lot so Regulators will obviously latch on to this oh they don't follow our carefully researched Securities laws but defy proponents will say these Securities laws really are probably the result of a lot of lobbying and human judgment and maybe

## [27:08]

crypto is an opportunity to look at a more libertarian experiment what do we actually eat to regulate and I don't know the truth is somewhere in between those two I think I'm not a regulator a policy maker but that's my philosophical thoughts on that but yeah certainly like from a practical perspective if you you don't pay attention to these manipulative extractive strategies then you're gonna have a hard time doing crypto a shift it's also not that the exchanges don't want to regulate it but it's not clear which bodies regulate which exchanges certainly is not clear to me and I think

## [27:40]

a lot of these laws are country maybe that's a bit of why this happened and it's just hard to run an exchange so they've got other things to worry about so concrete examples I think spoofing is a really big one and by spoofing I don't really know the technical definitions I think there are many terms in U.S Securities and Futures laws but I just mean broadly when I say spoofing is just you see it very clearly on the order books and the resulting price graphs it's like people place these massive orders that they clearly

## [28:10]

don't want to get executed in some sense like if they were executed they would be unhappy hard to prove intent but it's very clear these orders are not get filled they're to give the impression that there is demand on that side of the book and as a result if there's some algo that is looking at the liquidity on the order book as a signal for where the price will go then hopefully tricking these maybe to place orders on the side that they want and then depending on what trickery is accomplished in the spoofing algorithm can then either place

## [28:42]

making orders that get aggressed into or even aggress against passive orders that are placed mistakenly I guess I mean that's a super common example another one is like I don't know if this is like really Market manipulation but there are certainly these bump and dump circles for fun I sort of like joined a few never participated just it was a lurker and man these things are quite something and I think they've been cleaned up a lot recently which is cool but back in the day they would generate crazy volume it would just basically be like some Insider announcing some coin and then

## [29:13]

all is done retail I have no idea where they find these people but they managed to convince a lot of people just like buy at once and then the Insiders like sell into that and imagine hft like you might think that's okay but it's actually surprisingly tricky to navigate because there's such a strong perversion effect that you can kind of be tricked those are two concrete examples I guess in terms of like dealing with them then it goes back to the earlier question you had about infrastructure versus model versus strategy like what do you work on and I view this as another

## [29:43]

category miscellaneous random stuff that comes up that you just need to do risk management perhaps risk management yeah Special scenarios I don't know it's really like if you don't do this and you do everything else perfectly depending on the regime we're in and what you're trading this could make or break your average piano I think when we first saw this it was pretty scary because I guess we were lucky when we first started maybe the symbols we were trading on initially just were pretty hard to manipulate or

## [30:16]

people haven't gotten around to it yet anyway like we just completely did not pursue this problem and naively built in ignorance of it and got to a point where things are going well add this p l and then once we battle for these tricks it was very dramatic you could lose a day's worth of p l in a minute if you don't tune your strategies they will do dumb things and sometimes automated trading is the dumbest trading because it's some simple State machine that has no human discretion it will just do what it's

## [30:47]

programmed to do our approach was just to be pretty practical about it you could sit back and analyze it try to come up with bottles to predict whether there's manipulation going on but in one of our big edges at least turning out was that we just moved super fast and you didn't really care for like the proper way to do things was very much like ground in the data so for us it was like okay this is happening it's not happening that much so let's just shut it off when we lose money in a

## [31:18]

specific pattern and this is something you can code up in like an hour get out in production and I was like the 80 20 back then and yeah like you're missing out on some opportunities but it frees up your time to start scaling out and working on the things that actually are like 10x multiplies here in p l and not really worry about this oh maybe this five percent of the time you're like shut off you're losing something that you could have been making or something so there's a bit of a judgment call there let's concentrate off of like what's the best thing to be working on since then we've had a lot more time to work on things and so we do

## [31:50]

have more complicated models now of predicting these regimes and like figuring out what's going on and instead of during these very discreet actions rather like having a continuous adjustment to the strategies and so at this point yeah I think we have a pretty good understanding of how these manipulators operate and detecting them but again I think for people starting out 80 20 principle is super important do you find that that sort of Market manipulation spoofing is more prevalent in sort of the fatter tale of exchanges

## [32:20]

with the fatter tale of coins or is that something that you will still see even on binance with Bitcoin and ethereum it's pretty rare for Bitcoin and ethereum on any exchange because there's just a lot more liquidity and I would say it's more about the asset and less about the exchange so I've seen it on almost all exchanges people do different things on different exchanges and control they're like different people but they all follow the same patterns there's some sweet spot of liquidity I guess there's like really no on the token then it may be not worth

## [32:53]

doing but some sort of pale asset that has some volume going on so you can kind of like trick the Algos like the album sort of expects some amount of volume and some amount of trading but you can kind of trick them to make some bad trades I'm a believer that the way we see the market is often influenced by The Horizon over which we trade it you as a high frequency Trader I think probably have a different perspective of the way markets work given your intuition around microstructure versus say someone like me who operates at a longer tail time Horizon that might focus on more fundamental drivers of

## [33:25]

returns over the long run you had a tweet where you said one mental model for markets is a viscous fluid docks to the system play out as damped oscillations in the price Discovery process I thought that was a really interesting idea I was hoping you could talk about that a little bit expand upon what you meant with that quote I'm a big believer as well in the fundamental understanding of things it was kind of like the math and physics upbringing I had it's like if I don't understand it then I find it hard to

## [33:56]

innovate on this sort of black box and so I like to just come up with these mental analogies sort of metaphors for how things work if it is viscous fluid model maybe the right question is like why does hft even make money and you ask retail often they view it as a predatory thing uh they're front running with us or like I don't know hunting our stops or whatever but I'm not saying that hft is doing God's work or anything

## [34:27]

but I think that it's providing a needed service to these markets so in terms of these like shocks to the system our model is like outside of Market structure an abstract price moves as these like external factors that are essentially random for our purposes maybe somebody just needs to buy a lot and like demands of liquidity now maybe there's a news event moving the actual fair value of this token and so some people are gonna like trade that but

## [34:58]

this demand kind of just comes out of nowhere and often buy them leave it's the book it's like a pretty PVP scenario so there's a lot of urgency for people to execute and it's often it can be a cycle like some people might be trading off momentum or like trades can trigger other trades and there's a lot of unstable equilibria but it'll be like a big shock and then people come in and almost have this like discussion about what the actual fare is and so the first

## [35:28]

move would be the biggest and then often maybe they'll say oh like we overshot some will come in and like trade that mean reversion maybe it's like a medium frequency Trader or maybe it's a high frequency Trader who like just knows like oh five seconds from now the fair price and then someone else might say oh no no this is like a much bigger deal then we're gonna start tee-wopping until the price hits 20 increase or something Elon adding Doge to Twitter is like a real thing and like you guys are wrong and so like they'll like go pick off the like mean reversion Traders and so there's almost like this big discussion slash

## [35:59]

battle going on between the different actors but the key characteristic is like the moves get smaller and smaller right people are kind of voting with their money and like more or less people get into the positions that they want to get into and then there's sort of this like dollar weighted averaging going on and the price settles at the fair like that's kind of how markets work within all this chaos hft is like the Mandate is to like Buy Low and sell high if you think about that just like the squiggly line that's like moving up and down all over the place you may Shifty on average buys when the squiggly line is low and salesman School line is high then the

## [36:30]

market impact of hft average is to smooth out this squiggly line and that is good for everyone it makes the price snap to the fair price much faster and it sort of ensures that it's as close to Fair as possible along its trajectory and so it's sort of like the better the hft is that's like the more liquidity there is on your Market the more like viscous this fluid is I don't know how full this mental model is but that was what the Tweet was about

## [37:01]

you asked me whether I thought hft p l was positively auto-correlated I could probably come up with some arguments as to why it would be I could see it being regime dependent I could see it particularly on the left tail once you start incurring losses I could see it simply just being a case where that owl go for whatever reason was no longer Printing and so once you start to lose money you would continue to lose money you performed an interesting study where

## [37:31]

you looked at your p l not being autocorrelated to itself but as an input to a predictive model on mid-frequency prices of the things you were trading and if you asked me whether I thought your hft p l would be predictive in any way of the prices of the things you were trading I would say maybe not unless they were taker strategies all in the same direction I wouldn't expect particularly like a maker strategy that to be predictive you found there actually was some signal there that actually your own

## [38:02]

p l on the hft side was a meaningful predictor of mid frequency price movements explain that to me this was one of our crazy ideas so I think I mentioned earlier that it's almost always better to work off of something that already works it's just a lot your hit rate's going to be a lot higher I'd have this base to scale off of but we definitely leave room for the one-off crazy Explorations and sometimes they pay off so this was one of our more

## [38:33]

successful hobby projects or something we didn't have strong priors going into the study the motivation mainly was hey we have more Capital than we can deploy The High Frequency strategies we've onboarded kind of exchanges those are a constant Factor scaling it's like diminishing returns because the exchanges get smaller and smaller and so maybe we can get into this whole like mid frequency that's like the Golden Goose you know sharp three sharp four strategies that have NX

## [39:04]

100x the capacity of hft like sounds great so that was initial motivation but we're generally pretty strong Believers in efficient markets basically yeah we have all this Edge in hft but give us some Market data I don't know like daily returns whatever and ask us to predict daily returns and like we don't know where to start so with that humility this crazy idea was a way to kind of get a foothold into medium frequency trading often like if you can just get some data source that is useful that people don't have

## [39:35]

that itself can be a trading strategy and not to like send satellites to go look at parking lots or whatever like the classic examples are but what data do we have it's like well we have our hft p l and like obviously that's private to us and obviously that's not random you just look at graphs like it's very interesting and if you think about it like what is it correlated with going back to the discussion about toxic versus retail flow it's pretty correlated with the retail flow I guess your prior to generals like if you can segment some actors in The like

## [40:09]

market and like figure out what they're doing then that's a very good signal in general like prior that I think is predictive of something the direction is like less obvious so we kind of went in with just saying like Okay we have this thing it's called this other thing about the retail flow and like yeah like that's probably correlated with the and why don't we just work through it and analyze it that was like the motivation so we did this analysis we basically regress like various p l based features with Delta p l like

## [40:40]

the derivative of the p l against kind of like a wide range of mid frequency price units we're also like just not sure how the mid frequency work goes so we kind of cast a wide now okay like maybe speaking for five minute returns we can actually scale it out to like hours that was the whole study we happen to have this data because we have a dashboard and it like reports all the pmls of all of our strategies so we could also slice it on Exchange on strategy on symbol so we did all these things it's really noisy so I think there are

## [41:12]

techniques to deal with this obviously we wouldn't regress onecoin's p l and try to like predict that coins mid frequency movements I think it's like way too much noise we basically just did an 80 20 on this and like yeah we did some bucketing some binning like following our priors to not overfit too much and by and large found this pretty interesting effect which I think is counterintuitive to everyone I've talked to about this which is that our hft p l whether it's maker or taker it doesn't actually matter is negatively correlated with returns in crypto

## [41:44]

this effect is like pretty strong but if you zoom in on like actually trying to count so we were like super excited when we saw this by the way we were like holy let's just play we'll just run Nation if you get a loss we'll just trade me frequency like things are gonna be great it was a very strong effect I remember the exact numbers but like tens of Aces points I'm like maybe an hour two hour Horizon it was like very high capacity and so the problem is if you actually look the signal only triggers to tell you to shore there's not like a reverse effect I guess like maybe they would be but we don't run our

## [42:14]

strategies or like between the strategies to not lose money so it's like you make money all right short and what are you short right like you short like the Futures but if you actually look into doing it so there's this one effect which is like funding rates when this happens a lot of sophisticated people are shorting and I don't think everyone is using the same signal but this is just in general Alpha is super correlated with other Alpha like people can be looking at like totally different things but at the end of the day Alpha's like super correlated and so I think people are smart and they're making the right trades so

## [42:46]

there's a funding rate and then there's this like other thing where like the symbols that perform like absolutely best sound like outliers like extreme success we obviously look at those as in any study and these were the things that are very hard to short the net effect is still interesting because like we accumulate inventory when we're trading and you can buy a stimulatory you can sort of like internalize between your strategies different firms think about this differently but there's obviously something you can do even if you didn't do that you could just bias your strategy is when this is like absolutely

## [43:17]

strongest to like bias to not holding inventory and like this will have a positive effect but it's not like a Surefire like obvious trade you can make in isolation I think there's something there with the Futures but I think it was not compelling enough to really look into it and make a standalone strategy around that which is why I think it's like the closest thing to Alpha that this is the kind of stuff that's like shareable on Twitter I guess but I think depending on your set of strategies and what you're running this could actually be like

## [43:48]

super actionable Alpha I was gonna say I love this idea that it might not be an actionable alpha in the sense that if you actually went to short the Futures it might actually be priced into the funding rate of the futures but biasing your inventory is another way to actually Implement that Alpha in a way that can have a meaningful impact on your p l it reminds me and the frequency I trade DFA for example they don't trade momentum specifically but when they go to buy value stocks they're going to screen out the ones with really

## [44:19]

low momentum that they're not explicitly incorporating momentum as a factor but they're waiting for that negative momentum which occurs at a totally different time Horizon do a bait before they buy their value stocks totally different set of factors but similar idea of taking a theoretically orthogonal Alpha signal not trading it explicitly but incorporating it into the way you're trading to add some marginal Edge marginal Improvement to what you're

## [44:49]

doing I love that concept I was going to add on to that I think that's a really interesting example that I hadn't heard of but I've heard of some crazy stories like some manual traders who swing large size so I seem to know what they're doing we'll say things like oh yeah in crypto when the 50-day moving average crosses whatever like that's what I it's like I have a signal that's not technical analysis but when that happens that's when I trigger and I haven't looked at that in particular but it reminded me a lot of that it's like waiting for some other thing that you think is pretty good about it some

## [45:20]

conditional signal to change yeah fascinating stuff one of the things you've mentioned we've been talking a lot about centralized exchanges we haven't really talked about on-chain strategies or decentralized exchanges all that much you mentioned one of your favorite discontinued on-chain strategies was trading rfqs I was hoping you could explain what that was why it was a strategy that you loved and that worked so well and then why you discontinued it this was about

## [45:51]

half a year ago I think when we were in the middle of expanded defy we had heard a lot of the best opportunities were starting to move on chain and centralized exchange trading was kind of hitting and like you know diminishing returns volumes are pretty low and so we're like okay let's just spend more time looking at D5 and I think back then rfqs were a bit of a fad and Doug from Croc swap has written some interesting threads about this lately I tend to agree with Doug that it's not a good design and I

## [46:22]

think it's trying to take something that works in Trad five but not really applying it well to defy so I guess for context for listeners rfqs stand for a request for quotation I believe the idea is good it's like well let's try to filter out this toxic flow that figures hate so much let's try to have retail interact directly with makers so the retail will come in and say hey I'm retail give me a quote and then they may go give them a quote usually inside the bbo or certainly like for the size of

## [46:52]

retail wants maybe better than if the retail were to hit the book directly and then the retail gets the quote and for B5 it's like a signed payload that you broadcast to some smart contract which then verifies it and then does the one transfer between them we tell them the market maker it's just like OTC but this protocol built around it I guess yeah this might sound good and it happens a lot in traffic I think Jane Street like does a lot of this kind of stuff and I think it's really good you want to be on this other video flow

## [47:22]

you're providing retail great service by like giving the bigger size not getting front run by HMT student Theory but in D5 it's just obviously a dumb idea because how do you prove that your retail everything's Anonymous and you're not kyc'd and so it's proof of concept for this we basically just span up this simple python script that just like asks for quotes from these market makers and they recording us you know like five basis points away of quotes are valid for like 60 seconds 90 seconds or something so most of the time it's like pretty good

## [47:53]

for the market maker to get that filled but they're pointing like 100k in size or something like that and we're just like okay look we'll just wait until the price moves and the price obviously moves like crypto is really volatile and when it moved we're like okay well we'll just like broadcast this transaction like what are you gonna do about it and it seems like super high sharp you can do even better you don't even have to like wait the price moves the trigger it's basically a free option and the option has time value as well so you literally just wait until the options are much expire and then you just decide if you want trade it or not so that makes it like even more consistently

## [48:24]

good and so I mean we just did this and then I guess this is we were not the first ones to do this or maybe we were but the market makers react and they say okay like we're going to stop quoting you because you are making us lose money and so you're clearly not retail and and they just start to like give you super wide quotes there's like not Pokey at all then you just switch accounts you just like find a new wallet and like do it again and fundamentally I think there's like nothing wrong with this strategy I guess a little sort of a concern I have is like the main value we're adding when running this strategy is that we're

## [48:55]

showing the world we're proving that this rfps microstructure is dumb there should be like an intellectual reallocation of capital towards working on something that makes more sense and maybe like we sort of accomplished that I think now our views are like the makers have last look instead of the retail I mean like you said we sort of like stopped running this strategy but I think that has been an evolution I do think that once you do that though there's like the whole benefit of cues like it goes away and like you can see the discussion on Twitter threads but it's a hard problem to improve upon Central limit order book and I just

## [49:26]

don't think I refuse to do it uh and I guess this is a good example of just us trying things in defy just realizing how immature the space is and I call the protocol is just like have not file things through and this is like a nice segue into like us basically deciding like hey maybe we're actually the best people to build something that is actually going to service retail and like create a platform like decentralized prices Discovery let's take that segue because that's where I wanted to go next and talk about your newest project so you're continuing to

## [49:57]

run the high frequency book but you've pivoted a lot of your intellectual horsepower towards this project hyper liquid what is it why are you building it that's right we're basically building it because when trading on defy we were perplexed there's a ton of retail flow even the defy winter of mid-2022. there's a ton of retail flow and they're using these like absolutely horrendous protocols they're paying a ton of gas

## [50:27]

because the l1s suck and they're using these protocols where the design also sucks for example rfqs it was amazing trust that people actually want to use this stuff and you can kind of see it in the data but the man is there and so we actually started exploring this I don't remember exactly when FTX happened in this timeline but it was certainly before fgx collapse but not that much before then when FDX blew up I think the narrative obviously shifted dramatically towards oh there's this whole counterparty risk thing like not your keys not your coins this kind of stuff that used to be a meme was all

## [50:58]

of a sudden top of people's mind and that just solidified our conviction that this was like something we need to build and so what to build I think we actually struggled with that a decent amount we kind of wanted to figure out what people actually wanted and what was not being serviced while in the market so there are a ton of uniswap clones Innovations or Integrations sort of like aggregators different curves different formulas different adjustments you can make to make aim anything work and so we're not strong Believers in

## [51:30]

amms like I think there's just a lot of dumb liquidity that is being provided due to this false misleading Narrative of like impermanent loss and or like yield farming and sort of remnants of that and so we're not really strong Believers in that anyway and even if that were the thing that the market was demanding there are so many people trying to service that what are we going to add by like building one we kind of look towards centralized exchanges and say like what do people want where does price Discovery happen what is liquidity it's all in perps perps are just like actually ingenious Innovation I think it was

## [52:02]

actually invented in chat by popularized by crypto and let's see who's doing that in a decentralized way basically no one I mean dydx's order book essentialized and oh they're the closest you can get they have some fractions we basically thought like why don't we build this so I think the pitch for Traders is you like Finance you like buy bit you like something that's centralized that you'd rather not have to trust there will be this thing hyper liquid there is this thing hyper liquid recently launched in Clips Alpha it gives you the same experience maybe liquidity is not there

## [52:34]

yet but like fundamentally nothing boring just the same liquidity tight spreads instant confirmations Epsilon gas basically like gas to the extent of like preventing DDOS but like the chain itself can handle tens of thousands of orders per second without an issue everything's transparent everything's on chain like everything is a transaction that is basically the vision and we're targeting defy to start because it's hard to do to like make that educational pitch and I think a lot of people are trying to do it educating people that

## [53:04]

hey you can actually there's this new way to like you don't need a custodian a blockchain a smart contract you can't be your custody and it's like that is like a hard thing to sell like not really our Edge and doing but there are these people who want to do it today and like that's where parking you're basically showing them hey like out of all the D5 protocols most of them are not serious most of them are just phones are something that like sort of works like a Band-Aid solution maybe it's based on a local price whatever good for djang gamblers but not good for serious traders who want real liquidity hyper liquid it stands out because it is built with that in mind we had to innovate a lot on with tech to make this

## [53:36]

happen and so we were heads down building for a good part of a quarter we really wanted to make it work through some smart contracts like I think we were kind of sold on the dydx model of like trustless off chain matching but like trustless settlement but I think upon further thinking it's just pretty flawed the system's only as decentralized as its weakest component as its most centralized component and so we basically decided this was not acceptable this was not actually at a scale to division we actually want and so back saying okay we need to be fully decentralized that leaves us very little

## [54:07]

Choice like we need to build our own blockchain I kind of just did it we're very much of like a no-nonsense don't take things for granted attitude and so people say it's hard to build l1's but we kind of just said okay like well let's find some consensus protocol and John henryman not great honestly supplies it works but it's been battle tested and so we took it and it's built on half of it and it's gotten us to where we are today can you talk a little bit more about that because I know deciding to build your own L1 is a key differentiator between what you're doing

## [54:38]

with Hyper liquid and other dexes and is a crucial component to your approach first let's make the Assumption some folks listening have no idea what an L1 is you're gonna just explain what an L1 is and then second again why was that such an important critical decision for you L1 I think was like this whole narrative a lot of the big Investments Solana Avalanche Etc this is like the whole like L1 principle but really it's quite simple L1 is just a blockchain it's usually contrasted with smart

## [55:10]

contract based approaches where you take another L1 whether that's ethereum Solana and build your exchange as a smart contract that the L1 executes that's what it is the reason it's so important I think it's just weird incentive thing going on where people want to build on an L1 because you get the BC slash funds and it almost have a lot of tokens and you get that kind of backing and the pr and so it's

## [55:40]

sort of like a safer bet obviously like the l1s are really trying to get people to build on them because the no one has a general purpose smart contract based L1 has no value unless people are building on it so there's bias towards defaulting to Smart contracts whereas if you look at Cosmos chains which are all built on tendermint no one's really like incentivized to be pushing those no value actually a cruise at least now there's no value that accrues to Adam for example I think they're like starting to come up with ways to do this but it's fundamentally like a

## [56:11]

self-sovereign system and so just keep that in mind in terms of assessment between the two you hear my personal opinion like having tried both is that it's hard for me to imagine building a good exchange from a contract platform certainly for derivatives certainly if you want to run an order book which I thought earlier is a good model and so maybe like some validation for this idea is that dydx which is probably the front runner is pivoting to building their own blockchain five years later

## [56:42]

I think for them it was maybe some sort of legal pressures I can only speculate there but the current thing that they're running is obviously not decentralized and everybody knows this and I guess they will sunset that when they're ready but from our perspective l1s are the way to build good exchange maybe it's a Concrete example if you're running a smart contract exchange you sort of constrained by how the smart contract protocol works so on ethereum

## [57:14]

transactions must be triggered by a user action so then if you want to do these things these very basic operations on a Perpetual exchange such as distribute funding every eight hours this is a mechanism by which the price is pushed towards the spot price that's like a super hard thing to design if you're trying to build a border Book on an L1 let's say like 100 000 outstanding positions the number of storage slot updates you need to make on ethereum like that doesn't fit into a block and

## [57:46]

so look you have to design a protocol around like who does this use probably like some auction to like figure out is like privileged people who are allowed to trigger funding who gets the credit there's got to be some fee to them because they're paying gas it's not Atomic there'll be this weird thing where like you get funding out approximately every eight hours but depending on how many people they are it might be like three minutes later like it's like how are you going to run trading strategy around that this is like a super basic operation like all exchanges need this it's trivial like you just bake it into the consensus protocol itself you just say like all right when you're producing

## [58:17]

new block you're gonna execute arbitrary code so if this block is a new multiple of like eight hours since I'm zero let's just trigger this thing and like do the thing and it's just like so much simpler and so I think like running an exchange is a lot closer to building an L1 than it is to writing some simple smart contract now you're talking about perps I want to go back a little bit to the traditional way in which these centralized exchanges currently operate

## [58:48]

which is via liquidity pools at different fee tiers so someone who wants to provide liquidity might put in I don't know ethereum and Bitcoin for the ethereum Bitcoin pair and they might offer liquidity at a one basis point fee tier or a five basis point or a 30 or a 100 I think is how high they go but there are these very specific buckets I can't for example offer liquidity at a 15 basis point here this is a very very different model than the order book

## [59:18]

model one in which you are intimately familiar with through your high frequency trading days why do you think the order book model that you're adopting for hyper liquid is inherently better than this B tier structure that current decentralized exchanges operate on the feature thing is interesting if you look at the amms there slowly trying to progress towards being an order book a lot of defies a little frustrating it's like Reinventing the wheel maybe there'll be some Innovations

## [59:49]

along the way but fundamentally the liquidity pool model it's both ingenious scam so it was born out of necessity if you're in like 2018 or whenever unisoft was built it's not feasible to do anything other than a few simple arithmetic operations one or two storage updates per transaction the users there's a tolerance how much gas they're willing to pay and so it was born out of necessity it's like computational constraint and so they like kind of managed to get it to work by basically

## [1:00:21]

tricking people into providing liquidity to the pool I think impermanent loss was like a super good marketing Ploy borderline I feel like unethical I don't know I think these people are smart people I find it hard to believe that they didn't know what they were doing but I think tricking people to say hey like you put your stuff here you're not trading you're not like posting liquidity you're just depositing into this like yield thing and yeah you might have some loss but like don't worry it's impermanent it's definitely questionable and I mean I think people working out for

## [1:00:52]

this now you just model the prices of random walk there used to be a lot of controversy around this I don't really know why it's like super obvious as a Trader you just are these pools and make a ton of money it's a super competitive trade now but like it's a really good trade and like who's providing this liquidity it's not professional market makers like an order book it's a bunch of retail that maybe put their funds down like literally like forgot they put it there and it's just like this negative EV over time you're just suffering they throw on this like yield farming stuff to incentivize liquidity and then maybe the yield farming thing like dries up within the retail like forgets that

## [1:01:23]

their liquidity is still there like I don't really know but it's not a sustainable model and like people might say oh the volumes are pretty high maybe it works but it's because of this sort of ingenious marketing scheme over time I expect the liquidity just to be like trending downwards and when it actually hits the equilibrium you're just going to find the liquid needs to be so bad that the fees pay for the adverse selection relative to The Recoil flow and that level of liquidity if you do the math is awful and that's the fundamental like argument for why these pool based things don't work in

## [1:01:53]

evolution of that is GMX or all the GMX clones where instead of having this constant curve they use an oracle price they have all these tricks and sort of limits and things like that to get the Oracle price to be relatively accurate when trades come in but even then you start to see these pretty famous cases of people manipulating the price on centralized exchanges and then trading on GMX against the manipulated Oracle price and might be all this stuff as Band-Aid Solutions I think the tech is finally out of place in I guess like L1 consensus or this

## [1:02:25]

kind of a general area of research where you can just like not make these sacrifices you can have your cake and eat it you can be decentralized and run an order book which is from what I can tell empirically speaking the only way people have found to encourage real price Discovery real markets one of the potential problems with having your own L1 is it requires people to bridge money on and off the L1 from some sort of Fiat on-ramp or

## [1:02:57]

another chain which I could see potentially being a risk to price Discovery the price discovery on the platform might not be as efficient because money moving on and off the platform is inherently speed limited by this bridging component I'm curious as to your thoughts there do you see that being a potential risk in operating this as your own L1 or do you think that that's a non-issue is definitely an issue in crypto in general

## [1:03:28]

not even just in D5 because even if you're trading on centralized exchange when you're doing arbs you're withdrawals and deposits are on the blockchains and so if things are congested and you still have this issue but we're focusing on purpose to start like I said it's because it's the 80 20 here in terms of opportunity almost all the volumes and purpose and the nice thing about purpose is you can start with another 80 20 which is like let's just margin them with usdc and call it a day and not that hard to add a couple more stables in there to diversify across stable coin risk but by and large

## [1:03:59]

people like pretty willing to get on board with this model it's like all right I deposit my ufcc into this bridge or chain or contract or whatever and then this lets me express my opinion on a large class of crypto assets that's pretty cool so in times of high volatility and practice Discovery you can basically just as long as you have the collateral you can express your opinion arbit in that sense it's on our spot Barb is a statistical thing you're just trying to harvest the funding rate at a profitable

## [1:04:29]

spread between spa and purpose but like you can do that trade without moving the spot or the uscc around at least the purple egg you can do on hyperlink that being said I think like the Virginia is like an interesting concern in general and I think there's a lot of interesting throw Omni chain technology coming out these days we've integrated with some and we're always looking for more and we're happy to basically be supporting the people pushing that Frontier we've got a lot on our plates so we're not really doing the like multi-chain Innovation stuff but the

## [1:05:00]

ultimate goal which it really is just like a technological limitation at this point which is being solved in many ways the ultimate goal is you have your assets on any Source chain or pretty agnostic just send it to this trustless bridge decentralized bridge protocol and then it will serve as collateral on hyper liquid now even writing your own custom L1 my expectation is that you'd still be operating at speeds that are orders of magnitude slower than most of the major crypto centralized exchanges

## [1:05:30]

as well as traditional Finance exchanges do you think faster is always better or is there an Ultimate limit to the benefit can you get 99.9 of the way with an order book speed that's still orders of magnitude slower than what you see at something like binance nowadays you can even today if you try hyper liquid from the UI or from the python SDK or whatever the raw API you'll see what

## [1:06:00]

they can see is maybe 100 milliseconds maybe 300. it's like not super deterministic because of the blocks being produced but and you might say oh that's terrible that's like 10x the finance latency order entry latencies but Lane doesn't work like that it's not like fees it's not linear and certainly for a user like for retail which is the most important segment that you have to cater to First human reaction can't really differentiate between 100 milliseconds in 10 seconds if they can they don't care it's like they just want something that's immediate prices don't move that

## [1:06:33]

much in like 100 milliseconds versus 10. for all intents and purposes is zero so this is where like latency incurred by block times is basically solved by running custom L1 now if you look at ethereum and other blockchains yeah like more than 10 seconds like that is obviously a huge hit to user experience and prices move a lot in 10 seconds these are that we said there's diminishing returns where they can see in that regard in terms of like the order book speed I guess like the thing you really care about is TPS and that

## [1:07:03]

stands for transactions per second and I guess completely for a decks you care about orders cancels Etc per second and yes there's going to be an order of magnitude difference here between running a decentralized exchange and create somewhere like Finance that being said I also think this doesn't matter because computers just get exponentially better anyway and even now they're like at a point where they're good enough so I don't know the exact numbers on finances matching engine but let's say it does a million dollars per second

## [1:07:33]

and let's say like we write our L1 it's really performant as 100 000 orders per second it's not like minus is 10x better there it's hard to evaluate this but you can very easily design a protocol that Taps out at 100 000 transactions per second that is a great protocol and is sufficient for Price discovery on the assets that are listed and sure like during the insane volatility spikes this thing maybe reorders will be a couple blocks delayed or like 10 blocks delayed

## [1:08:04]

to hit the chain but it's not like this stuff doesn't happen on centralized changes either it's like yes it's an order of magnitude but it's in the direction that doesn't suffer an order of magnitude cost but if you look at the non-l1 chains and yeah they do maybe like 10 transactions per second then yeah I think the difference between 10 and 100 000 is a huge deal I think some people take different views on this it's not only a TPS thing it's also like an engineering thing uidx is really into the idea of off-chain order books I think even with V4 the plan is we're

## [1:08:37]

going to let validators run their books but only have settlement on chain and I guess like in theory you can get maybe an order of magnitude TPS boost there but I think what you're giving up is pretty expensive this increased opportunity for MAV and this it's just like ambiguity about what truth is like the source of truth because order books in my mind are part of the state and having that be off chain it's a little bit hard to reason

## [1:09:08]

about and I think just you take the couple order magnitude hits here and there but the thing you're building is so much robust and resilient and the transparency you get I think like far outweighs the costs and I guess I will say also that we have looked a lot into the latest research on consensus because we expect when it comes to it that is going to be the limiting factor and there's a lot of really cool stuff henryman's pretty old like the idea I believe is 10 years old I don't actually know the birth of the idea but at least

## [1:09:39]

10 years and people have thought a lot about this problem since then the only issue is that the modern consensus Protocols are not quite production ready so we ended up going with tendermint for now but building everything else from scratch so not relying on the cosmos SDK but writing in a very performant way in Rust what we've done the research and we will continue to keep tabs on this and for us it's very easy to swap out tournament for any consensus protocol that is production ready that we deem is better

## [1:10:09]

and we expect like a 10x at least a 10x Improvement there when the time comes we're pretty optimistic about the tech stack how much we're building and the proof of concept is there the benchmarking looks good you wouldn't be doing the marketing and use access from push if we didn't think the platform could support this exchange well Jeff we've come to the end here long time listeners in my podcast will know that one of the things I do is completely change my cover art every season and the cover art this season is

## [1:10:40]

inspired by tarot cards and I'm letting each guest pick the tarot card that speaks to them you picked the Chariot which will be the design of your cover art which you've yet to see but will be available soon the last question on the episode is why did you pick that card so there's like positive versions and negative versions control willpower success action determination all very positive things I think it speaks strongly to how we go

## [1:11:11]

about doing things I think it sets us apart from a lot of projects or teams in the space we shoot for something that is pretty unreasonable yes most people can you build finance a fully decentralized way not sacrifice anything the party say maybe in five years or something but we don't make assumptions we push ourselves do research from first principles and ship things and so it's sort of like willpower action determination that's how we do

## [1:11:41]

things and it's part of the game for trading it's like you gotta like winning just as much as you want make money if you just have one of those you're not going to succeed in trading and now that we're building something bigger and it's even more important we have this it's like Vision it's like people need this thing and nobody's building it and so it's partly is because it's just really hard to build and our team is like The Chariot like we're just gonna go do it I love it well Jeff this has been fantastic I really appreciate your time and best of luck with Hyper liquid

## [1:12:13]

thanks Corey it was great talking to you appreciate it foreign
