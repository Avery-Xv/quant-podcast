# Flirting with Models S6E7 — Michele Aghassi: Unintended Bets Everywhere
**Source**: https://www.youtube.com/watch?v=r-QaxJgF5kY  
**Speakers**: Corey Hoffstein × Michele Aghassi  
**Caption source**: YouTube auto-captions (no manual subtitles)  
**Last timestamp**: 54:26  
**Chunks**: 109 (~30s each)  
**Total words**: ~8,284  

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content (Corey usually asks questions / introduces; guest gives detailed technical answers).

---

## [0:00]

okay are you ready I'm ready all right three two one let's go hello and welcome everyone I'm Corey hoffstein and this is flirting with models the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy Corey hoffstein is the co-founder and chief investment officer of Newfound research due to Industry regulations he will not discuss any of Newfound research's funds on this podcast all

## [0:30]

opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of Newfound research this podcast is for informational purposes only and should not be relied upon as a basis for investment decisions clients of Newfound research May maintain positions and securities discussed in this podcast for more information visit thinknewfound.com episode I speak with Michelle Agassi principal at aqr Capital Management where she serves as a portfolio manager

## [1:00]

for the firm's Equity strategies the conversation spans three major points optimization the opportunity in emerging equities today and Factor investing while these are the headline topics the underlying theme of the conversation in my opinion is the idea of unintended bets more specifically how controlling for unintended bets whether through optimization or thoughtful consideration can sharpen your resolve and your conclusions whether it's the

## [1:30]

influence of China in Emerging Markets the influence of currency in foreign Equity returns or crowding effects and factors being aware of the potential for unintended bets can shape the how where and even the when of portfolio Construction please enjoy my conversation with Michelle Agassi [Music] Michelle welcome to the podcast thank you so much for joining me really excited to have you here well thank you for having me here I'm excited to be with you today

## [2:00]

let's begin at the beginning it's always typically the best place to start I guess with your background can you lay it out for the audience where you got started how you got interested in the industry and walk us forward until today sure so maybe I'll go backwards so I'm a partner at aqr I've been with the firm for 18 years I'm a portfolio manager for the full range of global stock selection strategies and that ranges in geography market capitalization long-only

## [2:30]

strategies hedge fund strategies I'm one of four Partners within the global stock selection team and we set the group's priorities and we critique and vet all research before any Innovations make it into our process those have to survive the challenging questions that we pose and ultimately get our seal of approval over the course of my career at aqr I've made some noteworthy contributions I led the development of our emerging Equity

## [3:00]

strategies these include you know large cap and small cap offerings long only as well as Market neutral capabilities and they've become an important part of aqr's lineup for a number of years I co-headed our research effort in the stock selection group and in my earliest years at aqr I redesigned our approach to portfolio optimization and that's where my academic background is so prior to joining a QR I had worked in the

## [3:30]

industry in quantitative Finance previous to joining aqr but right before I joined aqr I did a PhD in a field within applied math called operations research which centers around large-scale optimization problems I had really always been interested in finance I think largely because the problems are complex and difficult and they're not necessarily neat and tidy and they represent a very rich area you know in which you can apply mathematical tools

## [4:00]

and I find that I find that exciting I don't think I've ever had a guest give me their background backwards I think I prefer it that way going forward I'm gonna ask all my guests to give me their history in Reverse chronological order well let's start with some of the optimization work you've done we're going to touch on the different parts of your career we'll dive into Emerging Markets a little later but as you mentioned your academic training is in applied math and optimization and you started your career really focused on that optimization piece I wanted to start with maybe what is a

## [4:30]

simple but potentially difficult question which is why is optimization an area worth Focus why is it something that's important in the first place why are heuristic approaches not sufficient particularly when you look at the literature that suggests that so many of these naive approaches even something just as simple as say 1 over n are incredibly difficult to beat out of sample question certainly there are some very simple approaches out there and they can

## [5:00]

be appealing due to their Simplicity but one thing I would point out is that they're often compared apples to oranges to more complex approaches you know think about something like transaction costs um often the equal weighted approach that you mentioned you know it's hard as you mentioned some papers talk about it being hard to beat a one over n approach an equal weighted approach but often that approach is heralded in the context

## [5:30]

of its performance on paper gross of transaction costs and interestingly maybe not surprisingly it's transaction costs can be several times that of many other rules-based or factor-based methodologies or methodologies that use optimization so clearly one needs to look at performance net of transaction costs we don't live in a world without T costs but it's not just costs that are important there's also the question of constraints or requirements so a

## [6:00]

portfolio may have certain constraints whether driven by significant preferences of the investor or whether driven by rules or regulations those constraints May relate to risk limits they may relate to limitations on exposures and particularly if you need to juggle a variety of such requirements simple heuristics are probably not going

## [6:30]

to cut it they're probably going to violate those requirements a lot of the time and you can try to adapt those heuristics to satisfy multiple requirements but often that attempt to adapt ends up looking like a game of whack-a-mole where you make one adjustment you know there's a step in the now broadened heuristic where you make an adjustment to try to satisfy One requirement and somehow in the process you end up throwing off kilter all of

## [7:00]

the other requirements and just sort of end up going around in circles so optimization is extremely useful in that it can juggle all of that simultaneously and over a potentially very large universe so it can juggle you know return and risk specific exposure requirements that might relate to country or industry among other things and of course it can also think about and plan for and build the portfolio cognizant of transaction costs

## [7:30]

for all those potential benefits optimization has a reputation of being particularly fragile how do you think about those trade-offs the potential benefits that optimization might bring versus the risks that it might accidentally introduce into the process it's a very good point you're absolutely right that optimization can indeed be fragile and it certainly has that reputation optimizers they're incredibly precise and Powerful machines and in contrast

## [8:00]

in finance there's usually an inherent lack of precision because we're often working with low accuracy predictions and unless you tell an Optimizer otherwise it thinks that all of the inputs are known with certainty basically it sort of assumes your psychic so as a result it makes sense that the outputs often end up being over fit to

## [8:30]

those inputs and that's essentially where the fragility comes from you basically you know if you're not telling the optimizer that there's uncertainty you've asked for the very best solution that's entirely tailored to those precise inputs so you're you're basically asking for overfitting you're asking for fragility and that can have a number of negative side effects on the portfolio the portfolio might become more concentrated than it should be

## [9:00]

essentially an exaggerated Distortion of your inputs or it can end up over trading on what is nothing more than meaningless Wiggles in the data from one period to the next and in addition it can take on significant extra risk in order to lock in an insignificant amount of extra return so certainly there are fragility issues and they can have very real consequences and

## [9:30]

these issues are not to be taken lightly but the good news is that there are effective ways of mitigating these unwanted behaviors you can formulate the problem in a way that is conscious of uncertainty whereas in contrast you know as we talked about fixing the shortcomings of heuristics tends to be much harder when there are many requirements at play we talked about that resulting game of whack-a-mole dealing with the fragility of optimization is actually one of the

## [10:00]

first challenges that I tackled at hqr I developed a proprietary optimization approach that directly deals with this uncertainty and I in doing that I drew on Concepts from my PhD dissertation which wasn't about Finance but was centered around the topic of robust optimization which is a field within optimization that focuses on how you handle uncertainty in a way that makes sense where you're not replacing Hefty

## [10:30]

assumptions about what you know by other Hefty assumptions about what you know it's actually thinking about what you don't know and it's thinking about how you deal with that uncertainty in a way that's computationally tractable sounds like some of the Alpha from this podcast will be to the listeners who can go dig up that PhD dissertation and give it a read so I want to transition now towards your work in Emerging Markets you recently authored a piece called re-emerging equities but before we get specifically

## [11:00]

into the nuances of the piece I'm gonna risk asking what is potentially in an overly large question because I think it applies to optimization I think it applies to thinking about different Regional markets and the question is when you're thinking about investing you specifically and perhaps more aqr large is the approach something that's Global or is it something that needs to be specifically tailored to the investment Universe you're working within you know how does the choice of that investment Universe impact the approach whether

## [11:30]

it's the optimization approach you have to take or perhaps some of the metrics you have to look at within that particular Universe right so when you look across different Equity universes whether different geographies large or small cap among other things I strongly believe we strongly believe at hqr that there are far more similarities than there are differences and that's true of the characteristics that predict future relative return it's also true about the General's overarching structure of the

## [12:00]

design choices for how to best build portfolios around these ideas and you know the empirics strongly support this notion that the similarities dominate the differences why is that intuitive well you know it makes sense intuitively because if you think about the characteristics for a minute you know which characteristics do well at predicting future relative return many of the characteristics that we consider and certainly other quantitative investors consider they're

## [12:30]

based on either behavioral biases those tend to be fairly universally applicable or they're based on some idea of being compensated for a risk and that also tends to be fairly universally applicable so there are a lot more similarities than differences but there can be differences and I'm not going to go into all of the different things that might drive differences some of those maybe are a little bit more intellectual property related but maybe I'll point out some of the more basic ones you know

## [13:00]

you might have differences in data availability you might have legal or structural differences between markets on the topic of data availability it's certainly not uncommon for novel data sources to become available in the U.S first and on the one hand that might be a limitation it might be just that a limitation for xus on the other hand it might actually inspire Innovation right necessity is the mother

## [13:30]

of all invention it might Inspire Innovation toward how to find alternate ways to capture that same idea but in the absence of whatever that special U.S only data source is and as an example that's opposite in spirit related to regulation you know there may be instances in which a higher degree of Regulation say in the U.S or in developed markets May render some types of information less helpful in

## [14:00]

those more regulated environments and that may actually present more of an opportunity outside of those markets but to put it succinctly our approach intentionally tends to be a global one with some variation reflecting nuances between these different universes you know I think that it makes intuitive sense that the similarities would dominate the differences and certainly the empirics are strongly supportive of that you recently authored a piece titled re-emerging equities where you argue

## [14:30]

that the expected premium for emerging markets over developed markets is generally generationally wide today so it's hoping you could lay it out for me why are you so excited about emerging markets today yeah there are a couple reasons to be very excited about emerging markets today the first relates to what you mentioned which is regarding the asset class itself and its return expectations the second relates to an opportunity for

## [15:00]

Alpha regarding the asset class itself we estimate that emerging equities are poised to outperform developed equities by more than usual by more than we've predicted over the last 25 years and I should caveat here that it is very difficult to predict returns for asset classes that being said yield-based methodologies do demonstrate some predictive ability over a five to ten

## [15:30]

year Horizon and if you take that methodology that's where you get that emerging equities over the next five to ten years we expect will do better than develop markets by a degree that's greater than what we've seen as that prediction over the last 25 years so the asset class itself looks especially attractive now relative to developed markets and before I get to the alpha potential you know let me just take an aside to talk a bit about the risk

## [16:00]

profile which I think is important and I also want to mention one other thing which is ironically anecdotal evidence suggests that many institutional investors May currently be underweight emerging equities relative to developed markets and you know maybe that's intuitive in that probably there's been some degree of performance chasing over the last decade certainly developed markets particularly the U.S outperformed emerging markets meaningfully and it happened to be

## [16:30]

driven really just by multiples expansion in developed markets particularly the US I mentioned risk profile as something you want to consider in the context of this predicted premium you know you might wonder whether that premium is coming with a catch in the way of risk and of course historically emerging equities have been far riskier than developed equities but they've actually

## [17:00]

in the last five to ten years become much less risky than they once were in fact over the last five years they've realized about the same level of volatility as developed markets and that occurrence is not something sudden basically the realized volatility level has been trending down for some time in emerging equities in addition they've become somewhat more diversifying of developed markets in the last decade empirically than they were in the previous decades so we think that they

## [17:30]

are poised to outperform by more than usual and the risk profile has become more attractive in the sense that lower risk and a somewhat higher degree of diversification now we're not just excited about emerging equities because of the expectation for the asset class itself there's a second reason why we're very excited and that's that we also see a particularly attractive opportunity for active investing in the space cheap

## [18:00]

companies and emerging equities have become far too cheap versus their same industry expensive peers and that's been true in a way that is not justified by things like recent and predicted earnings cash flows dividends so there's a dislocation and if history is any guide these types of dislocations tend to correct

## [18:30]

and that correction tends to bring handsome returns to active value investing so we think not only that the asset class looks more attractive than usual generationally attractive we also think that now is an especially good time for active investing in emerging equities whenever you talk about Emerging Markets it's hard not to talk about the big hanging idiosyncratic risk that is China China's come to compose a huge part of emerging market indices

## [19:00]

though somewhat ironically we could say the same thing about U.S equities and Global stocks but particularly in China I think people perceive more regulatory risk or just other risks that perhaps aren't similar to the way U.S dominates Global equities if you were to look at this opportunity with and perhaps without China included within the set how does that impact the results how are the conclusions impacted if you ignore China sure well the answer there is is very

## [19:30]

simple removing China affects the results very very little we've actually done the same analyzes that I described just a moment ago using an emerging ex-china Universe instead and the conclusions are the same the numbers that you get are very very similar that being said like you mentioned China is the largest weight by far of any of the countries in Emerging Markets when you look at common emerging indices and although yes certainly the U.S dominates developed markets by far more as you

## [20:00]

mentioned China does pose some unique risks whether with respect to geopolitical tensions whether with respect to government regulation or crackdowns on certain industries you know I will say I think there was a lot more rhetoric there than there was actual action there was some action but far more rhetoric there have also been regulatory frictions coming from the Chinese government as well as from the US actually imposed on U.S and investors the thing that's tricky here is that no

## [20:30]

one knows if or when any of these issues will give rise to larger problems and given how broad how liquid the Chinese Equity Market is particularly for a tracking error conscious investor it's tough to shun China not knowing if or when that might be the right thing to do there's obviously an opportunity cost in the meantime or a potential opportunity cost in the meantime and certainly you know the other thing I would say here is

## [21:00]

that these issues these frictions if they were to become a bigger problem in all likelihood they wouldn't just be an issue for China I mean when you think about geopolitical tensions for example if those were to inflame further it would cause massive Global Supply Chain disruptions potentially so it wouldn't just affect China it would affect the U.S it would affect other developed markets the good news is that many of these frictions have appeared to if not

## [21:30]

de-escalate then at least decelerate in the last year or so and I think the big picture takeaway in terms of what investors should do is that certainly an investor will want to understand their investment manager's philosophy and approach on such issues how does that investment manager deal with these types of risks in the piece you note that emerging countries GDP is actually outgrown developed countries GDP but GDP growth

## [22:00]

doesn't necessarily translate into earnings growth doesn't that challenge your conclusions potentially about the future expected return advantage of emerging equities over developed equities very good point GDP growth does not necessarily translate into corporate earnings growth and to be fair emerging equities have over the past decade or so lagged developed markets particularly the U.S on corporate earnings growth despite the fact that they've beaten

## [22:30]

developed markets on GDP growth but the important Point here is that our asset class performance expectations are not based on aggressive earnings or earnings growth assumptions they're not based on the rate of GDP growth that we've seen in Computing those return expectations we assume only a 50 basis point annual real earnings growth Advantage for emerging equities over developed markets

## [23:00]

we would actually come come to similar return premium conclusions if we dropped that growth Advantage down to zero meaning if we assumed that Emerging Market companies were not going to grow their earnings any more quickly than develop Market companies so we're making a very conservative assumption about growth and in addition the starting level of earnings that we're considering in this analysis and that's the level to which

## [23:30]

that growth that very conservative growth rate is applied that starting level of earnings is itself another quite conservative assumption we are using a trailing 10-year average earnings in this analysis rather than something forward-looking rather than something with a shorter trailing window and so the return premium that we derive or that we compute is estimated based on and in spite of that last decade of emerging

## [24:00]

Equity earnings being disappointing so the results that we come to are in no way dependent on a close relationship with GDP growth and corporate earnings growth you alluded to this point in one of your answers a little bit earlier but on our pre-call you really explicitly said that there are more similarities than differences between developed and Emerging Markets I was hoping maybe you could pull on that thread a little bit talk about some of the similarities that

## [24:30]

listeners may find surprising and then conversely some of the differences that remain critically important to be accounted for sure so like we talked about a little while ago Theory and empirics both support that there are far greater similarities and differences and we talked about why that's intuitive given that you know a lot of those ideas are based on either behavioral bias or risk-based explanations I have to say we're not really surprised by the

## [25:00]

similarities it's a little hard to imagine why anyone should be but you know as far as as differences I would say those tend to be more at the level of beneficial to consider rather than critically important I'll give some examples that are maybe more obvious we talked a little bit about some before having to do with data availability and regulation let me maybe give a couple more fairly obvious less intellectual property related examples

## [25:30]

think about something pretty basic which is that there's a higher degree of event risk in emerging markets and amongst emerging countries than in developed markets so you want to ask yourself how do you account for that in the approach that you take as another example there's a broader range of growth and interest rate differentials among emerging countries than develop Market countries and that can skew potentially some of the preferences or views that you form if you ignore those

## [26:00]

differences and at a more nitty-gritty level there are also accounting standard Divergence in Emerging Markets less than it used to be but you know it's sort of really not an issue in developed markets but still somewhat present and you also want to think about how you deal with that like I said though I don't know that any of these is going to result in something night and day whether you take it into account versus not but it is beneficial to think about these sorts of things among some other differences that we won't go into today we've talked quite a

## [26:30]

bit about sort of the opportunity the asset class level you briefly touched upon the opportunity maybe it what I'll say is the alpha level I want to dive into that a little bit more deeply because the paper highlights the opportunity specifically for Value investing within Emerging Markets I was hoping you could discuss how you think about measuring this opportunity and why we should have conviction that the opportunity today isn't the result of just say measurement noise or some unintended bet but there really is a

## [27:00]

real broad opportunity for Value investing this is a very important question and you want to you want to be quite certain that you've examined this and sort of played Devil's Advocate in trying to look for drivers related to noise or or measurement issues so this is something we've taken very seriously you know over time the attractiveness of value investing can vary and we measure that attractiveness through something that we

## [27:30]

call the value spread and it's basically asking the question how much bigger than usual is the discrepancy between cheap companies price multiples and expensive companies price multiples and to be more precise we look at that at a version of that that is essentially country and Industry neutral so how different are multiples when looking within the same country and same industry at cheap versus expensive

## [28:00]

that discrepancy that value spread is at notably historically elevated levels so it suggests a very attractive tactical opportunity for what is actually also a strategically very beneficial investment approach value investing but how do we know this opportunity is real and not a mirage that's an important question we gain confidence that it's not a mirage by looking at a number of things

## [28:30]

and I'll highlight a few of them here first the fundamentals of cheap companies are not worse than usual in fact if anything they are somewhat better than usual think about the growth advantage that expensive companies typically enjoy over their cheaper peer counterparts of course that growth Advantage tends to be positive right expensive companies do tend to grow faster than cheap companies that's part of the reason why the

## [29:00]

opposite of value is often referred to as growth even though technically speaking the opposite of cheap is expensive not growth there is a growth Advantage but it's actually been smaller than usual lately meaning that cheaper you know same country same industry peers have actually kept pace better with their expensive counterparts on growth than they typically do second thing that I would highlight is that for today's prices to be justified

## [29:30]

you can actually back out what type of a growth Advantage you'd need to see over the next five years so take it as if those prices are Justified what would be the rate at which you'd need to see expensive companies outgrowing their same industry peer cheap counterparts that growth advantage that is implied by today's prices being justified is an amount that is double the maximum growth Advantage we have ever seen

## [30:00]

in emerging markets and that maximum that we've ever seen is about double itself the long-term historical average which happens to be about the same as what analysts are predicting today so could something like that happen for a handful of stocks that turn out to be unicorns yes absolutely but it's it's highly unlikely that we would see a growth advantage that's four times the

## [30:30]

long-term average two times more than the largest we've ever seen for a highly Diversified basket of many expensive stocks versus their cheap same industry peers I think that's a very compelling point I should also mention that we've looked at intangibles on this topic that the question of intangibles often arises basically is this all driven by intangibles or failing to account for intangibles and the answer there too is no you basically get the same results if

## [31:00]

you take out intangibles heavy Industries and just look at the remaining Universe if you use measures of value that are adjusted for intangibles you basically come to the same conclusions taking the investment opportunity set a little more Global backing away from Emerging Markets a little over a decade ago you co-authored a paper titled avoiding unintended country bets in global Equity portfolios and I think this is a really critically important area this idea of unintended bets has been something I focused heavily on in my

## [31:30]

career and I think when you start talking about moving from your domestic bias to International markets these unintended bets are everywhere so maybe you could talk a little bit about what are some of the unintended bets that you think are the most important why they're important and how people can think about dealing with them in the investment process sure so I would Define unintended bets as essentially accidental exposures that you might take on when building a model or when building a portfolio and by the

## [32:00]

way this is relevant probably even more so for discretionary managers as it is for quants you're trying to capture a and you accidentally get a bunch of B mixed in with it these unintended exposures are important to be aware of because they contribute or can even dominate a portfolio's risk and they might not be compensated they could even introduce potentially a headwind into performance so in that paper we

## [32:30]

specifically looked at this from the angle of unintended country exposures you know think of an investor seeking to focus solely on stock picking imagine that investor Compares stocks on basic characteristics without regard to Country membership this approach of ignoring country membership can produce a portfolio that's dominated by country risk rather than by idiosyncratic stock risk which is you know supposedly what this

## [33:00]

investor was focusing on and in fact the extent of that country risk domination can vary pretty wildly over time in addition in the paper we explored the conclusion that the country exposures that fall out of this process can look very different from what you'd get if you were more intentionally directly comparing the countries themselves so how to deal with unintended exposures

## [33:30]

well the first step is to Define what's intended versus not and the second step is being able to measure how much of what you're getting is intended versus not more specifically you need to think about in what context are certain characteristics informative versus not and there are lots of examples of this but I'll give one example you know if you think about differences in legal systems between two countries might drive a tendency toward Equity offerings

## [34:00]

in one and debt offerings in another and if that's the case levels of corporate leverage might not be comparable from one country to another so you need to think about what information is relevant where looking at differences in leverage within a country at individual stocks within an industry inside that country that may be very informative but looking at levels of Leverage from one country to another or between a stock that belongs to one

## [34:30]

country and a stock that belongs to another country might be less informative so you have to ask yourself what information is relevant where and then how can you build your model and portfolio so that you avoid using the right kind of information in the wrong place in other words what kinds of opinions are giving rise to what kinds of tilts and in our investment process we try to build things in a modular way so that we're only pairing the right kinds of information with the right

## [35:00]

kinds of potential tilts well on that threat of the right kinds of information when it comes to investing internationally I think one of the unintended bets that can creep in that's particularly complicated is the idea of currency for example I think there's a broad open question as to what currency even matters is it the currency the stock is listed in or the currency of the trading partners of the underlying firm whether it's where expenses are generated or revenues generated I'd love

## [35:30]

to get your thoughts on this problem it's a great question and the answer is that it's both currencies that matter clearly there's a mechanical link between the currency in which the shares are denominated and the value of those shares to an investor with a different home currency on the other hand there's an economic exposure to currencies of trading partners the more the trading partners currency depreciates the less of your goods they can afford and

## [36:00]

conversely the more the trading partners currency appreciates the more of your goods they can afford so we think about this problem by thinking about it modularly we can predict the currency returns separately from the local FX returns to the stock or basket of stocks and this this not only makes the problem more manageable but it also helps with avoiding unintended bets like we talked about using the right information in the wrong places so I want to sort of round out the end

## [36:30]

of this conversation with the discussion of factors which aqr has certainly been on the Forefront both vocally in the public sphere discussing factors but also academically more recently Cliff has been incredibly vocal about the opportunity and value we talked about the opportunity and value in Emerging Markets but just more broadly globally as well as in the US I think Cliff termed it the everything bubble is is the phrase he's been using so we've we've actually if you look at the value spread come back a bit from Peak levels

## [37:00]

in 2020 but it certainly hasn't been a smooth or straight ride back how do you think about sizing a bet on something like value where you're at these extreme levels but the recovery could be incredibly volatile recoveries of any kind tend to be Rocky right I mean stock market recovery is certainly an example of that and value recoveries are no different as you said value has made up meaningful ground from its 2020 lows when measured by

## [37:30]

returns to the factor or at least our version of value and yet when we look at what is now cheap and now expensive I should mention and stress that there is still a historical opportunity here there's still plenty of dislocation correction left to go as far as how we think about sizing a tactical bet on value it's important to keep in mind that that rockiness is a part of the recovery package so to speak to take

## [38:00]

advantage of this correction you need to be willing to write out those bumps but at the end of the day how you size that bet you know of course it's an important question and the answer is as much judgment and experience as it is science so of course there's the science that we talked about of measuring just how wide value spreads are how large is that dislocation but judgment also has to come into play for at least a couple of reasons we just

## [38:30]

don't have a lot of past similar observations to allow the data to decide for us you know we have the tech bubble and to some extent the value dislocation around the GFC also is another observation but I would say the comparison there is not as close so we just don't have that many observations can't let the data determine the decision for us of how to size it also has to depend the sizing of that

## [39:00]

tactical bet has to depend on context how you size that in a levered hedge fund will be entirely different from what a benchmark relative traditional long-only investor can stomach who might have quite a limited tracking error appetite so you want to size it in a way that doesn't prevent the investors sticking with it because of course if you throw in the towel too early you forego the benefit of that correction being at the Forefront of the factor space I know aqr has a lot of

## [39:30]

conversations and receives a lot of feedback on factors which led you to co-author a new paper called fact fiction and Factor investing where you provide evidence for some of the facts and against some of the fictions that frequently arise in the conversations you're having in the paper one of the things you address is the the idea that quote this time is different as it relates to the poor recent performance of many factors not just with inequities but in a multi-asset landscape as well

## [40:00]

so the open question would be is this time really different you know why or why not how is that impacting your outlook the world is always changing and in that sense this time is always different but that's not really the right question the right question isn't is this time different the right question is is this time different enough for it to matter and the answer there is no this debate

## [40:30]

you know of course this time around it was about value and whether it's broken because the world has somehow changed certainly the idea that assets should converge to a fair price that there is some notion of fair price whether you can measure it or not and that assets should converge to that fair price that's a pretty timeless idea and I think quite a theoretically correct idea it's never going to make sense to overpay for something that's worth far less

## [41:00]

so the question becomes whether your proxies for fair value have somehow become obsolete that's basically what is this time different getting at no proxy is perfect and by the way that's why you want to use multiple proxies but what we observed with values struggles in the Years leading up to and including 2020. doesn't seem to have anything to do with imperfection based on what the empirics tell us you know imagine for a moment imagine that you had perfect foresight

## [41:30]

and that you invested in favor of cheap price to earnings companies and against expensive price to earnings companies like I talked about before let's say you do this in a country neutral and industry-neutral way but you're making those preference decisions based on versions of PE that are using an e in earnings with perfect foresight of what those earnings are going to be

## [42:00]

that perfect foresight strategy of course totally unrealistic but I'm using this to come to a point of course it works smashingly well most of the time but it actually lost money during two distinct periods guess which two the first was the tech bubble in recent decades and the second was the recent value drawdown and I think that that simple thought experiment using that totally unrealistic perfect foresight strategy

## [42:30]

provides fairly compelling evidence that this value drawdown wasn't about metrics becoming outdated it was about a sentiment driven shift in Market preferences and you can think about it from a different angle we touched on this in passing a little while ago one claim that's been put out there is that value metrics have become outdated because of intangibles you know first of all

## [43:00]

if what you're comparing is cheap versus expensive within industry accounting for intangibles is going to be far less of an issue perhaps still an issue but certainly far far less of an issue than if you're comparing across Industries but we can actually let the empirics speak for themselves accounting for intangibles and we use some measures of value that adjust for intangibles those intangibles adjustments wouldn't

## [43:30]

have allowed you to avoid the recent drawdown in value number one and they don't explain away how wide value spreads are today number two making those adjustments does add some value over the long run to Performance so you know it makes sense to include them in an assessment of cheap versus expensive but it wouldn't have really changed history as far as the drawdown and it wouldn't change the forward-looking opportunity so bottom line yes the world is always

## [44:00]

changing and that's part of the reason why you want to continue to innovate but hopefully that Innovation isn't your only line of defense you also ideally want to use factors that are robust to changes in the world but we don't think this time was different enough it's a very convenient excuse or explanation as to why one sees negative performance but it just doesn't line up with the fact pattern in terms of that drawdown and

## [44:30]

the dislocation that we see today one of the big pushbacks you often get with factors particularly given the decay in Factor performance over the last five years is that they simply became crowded aqr was too good at promoting Factor allocations among institutional and Retail investors and that they've become too crowded and and the performance has been crowded out now this is almost immediately contradicted by your last answer where you talk about that it was a sentiment driven shift in

## [45:00]

value but maybe we can talk about the factors at large how do you think about trying to measure whether a factor is or is not crowded how do we know that this performance hasn't been simply crowded out right these investment themes value momentum carry defensive they've been known about for some time and there are actually a variety of ways of measuring their crowdedness and that can fluctuate Through Time one way of measuring we

## [45:30]

think probably one of the better ways is actually a method that we already discussed which is looking at Value spreads so if you think for a moment just to make it simple let's think about the factor as having a long side and a short side if your factors alongside is more expensive than usual so I'm talking here about a market neutral Factor you know obviously if we're in a long only Benchmark relative context you could just think about overweights and underweights but anyway if your factors long side is more expensive than usual

## [46:00]

in a price multiple sense and if the short side is too cheap that would suggest crowding right there are too many people that like the same long side that you like and that's pushed up prices the opposite would suggest a lack of crowding so if your factors Longs are cheaper than usual versus your shorts when we measure things in this way we don't see meaningful levels of crowding in any of the investment themes that I mentioned a

## [46:30]

moment ago and for what it's worth value was actually one of the less crowded than usual factors during its period of struggle and leading into its period of of struggle now still you might wonder why is it that the factors aren't more crowded if they're so known and they're so effective first of all the behavioral biases on which these factors are based those are extremely widespread entrenched persistent human beings just

## [47:00]

aren't becoming more rational enough to get rid of the sizable other side that allows these factors to persist and in addition these factors are far from a free lunch right I mean they can go through we've lived through this they can go through protracted periods a very difficult performance like we saw in recent years with value and that

## [47:30]

potential pain itself actually keeps many investors away and and serves as a barrier if you will to crowding in the paper one of the things you suggested that the factors tend to work well across a variety of macroeconomic conditions but there's been a decent amount of literature written and and many investors would passionately claim that the factors actually work well in different conditions that for example we know that momentum tends to

## [48:00]

crash during a recession and that we should actually be potentially timing our Factor exposure can you sort of reconcile this for me there's obviously passionate people on on both sides of the debate are both conclusions right is one clearly wrong why not try to time our Factor exposure based on macroeconomic conditions yeah you're right momentum does suffer in distinct environments I would frame it more as momentum tends to crash in

## [48:30]

sudden and Stark reversals those don't necessarily line up with recessionary periods but sort of getting at the broader question of how is it that both sides can be right one side maybe saying that the factors tend to work well across many macroeconomic conditions and the other saying know that there's actually some degree of specificity there well factors go by the same name but can be implemented in very different ways that can look very different so you know what

## [49:00]

exposures are you neutralizing to what unintended bets are you allowing or not allowing to creep in are you constructing value in a way that is industry neutral or are you not making that neutralization and potentially allowing value to become dominated by comparisons of cheap versus expensive industry to Industry if you think about a market non-neutral industry non-neutral version of value just as an example that's probably going

## [49:30]

to have a much bigger exposure to the business cycle than a market neutral industry neutral version and as we show in the paper more risk managed versions of these factors so this is what I'm trying to motivate here more risk managed versions of these factors tend to vary in performance across macro environments far less than the stock market and bond market and

## [50:00]

what we see is that Factor performance tends to be positive in all those macro environments the variation in how positive is reasonably minimal now timing can sometimes be worthwhile but when deciding if or how much to time one needs to consider a few things first of all timing based on Market or macroeconomic conditions has a high hurdle because you have to be right twice you

## [50:30]

have to be right about the relationship between the factors performance and the contemporaneous conditions and you also have to be right in your prediction of those conditions so that's a high hurdle to get both of those things right the other thing one wants to consider is that timing is inherently a lower breath exercise right you're basically comparing only two things now versus usually

## [51:00]

and the fewer things that you have to compare generally the lower the return potential certainly cross-sectional comparisons by contrast tend to offer far more breadth you know if you're looking Across the Universe of individual stocks within Emerging Markets let's say or developed markets you're talking about multiple hundred or possibly even multiple thousand things that you can compare lastly I would point out that any type of timing

## [51:30]

incurs an opportunity cost or at least a potential opportunity cost the more you tilt Factor weights the more you're potentially sacrificing diversification in the process if you don't tilt that much this is maybe less of an issue but if you're tilting a lot if you're swinging those weights around a lot you're possibly sacrificing meaningful diversification and that opportunity costs that loss of diversification should be weighed so big picture timing

## [52:00]

is difficult sometimes it's worth it certainly we think in massive dislocations like we see now in value it makes sense to meaningfully lean into that opportunity Michelle last question of the podcast for you it's the same question I'm asking every guest and this season it's that the cover art that I'm generating is inspired by tarot cards and I'm having each guest pick a tarot card where the imagery or the keywords

## [52:30]

resonate with them you chose the card the Sun and I was wondering what Drew you to that cart sure I have to admit I know very very little about tarot cards haven't had much exposure to them I chose the sun card first just instinctively I found the Aesthetics appealing but when I clicked through and read some of the description I found that the apparent meaning behind that card is actually quite relevant to finance and Quant investing and you know maybe as an aside

## [53:00]

I guess in tarot card reading or palm reading probably there's some degree to which the descriptions are so Universal that the person on the other side of the table thinks like oh yes yes that speaks to my life so maybe maybe this is a coincidence but anyway I did find that the description has some relevance to finance and Quant Investing For example the card apparently relates to the contrasting ideas of on the one hand optimism and confidence and on the other hand excessive enthusiasm and unrealistic expectations

## [53:30]

and you know to me the excessive enthusiasm and unrealistic expectations spoke to what we were discussing a bit earlier about expensive stocks being mispriced relative to their cheap counterparts in a way that implicitly assumes a growth differential that is far larger than anything we've ever seen the card also contrasts confidence with overconfidence I think it refers to it as conceitedness but anyway you can

## [54:00]

think about that as confidence versus overconfidence and that too resonated in terms of some of the behavioral biases that we seek to profit from so anyway it was a nice picture and and when I clicked through some of the description to me seemed relevant to finance and Quant investing well thank you so much for joining me this has been really fantastic it was a pleasure it was fun thanks Corey [Music]

