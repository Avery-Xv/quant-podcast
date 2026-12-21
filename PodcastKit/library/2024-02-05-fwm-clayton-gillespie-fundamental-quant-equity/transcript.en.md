# Flirting with Models S7E5 — Clayton Gillespie: A Fundamental View of Quant Equity
**Source**: https://www.youtube.com/watch?v=cMUzuRzC6GM
**Speakers**: Corey Hoffstein × Clayton Gillespie
**Caption source**: YouTube auto-captions (no manual subtitles)
**Last timestamp**: 0:55:39

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content.

---

## [0:00]

you ready I'm ready all right three two one Let's Jam hello and welcome everyone I'm Corey hoffstein and this is flirting with models the podcast that pulls back the curtain to discover the human factor behind the quantitative [Music] strategy Cory hoffstein is the co-founder and chief investment officer of Newfound research due to Industry regulations he will not discuss any of new found research's funds on this

## [0:30]

podcast all opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of Newfound research this podcast is for informational purposes only and should not be relied upon as a basis for investment decisions clients of Newfound research May maintain positions and securities discussed in this podcast for more information visit think newf found.com [Music] my guest this episode is Clayton Gillespie VP at Deutsche Bank where he works in Quant equity research for the

## [1:00]

qis team Clayton began his career at credit SS H where he got his hands dirty in extracting fundamental information this formative experience dramatically impacted how he views how fundamentals should be incorporated into quantitative Equity strategies today at DB he strives to improve quantitative Equity strategies by anchoring them with a strong fundamental understanding we discuss how fundamental and statistical interpretations can be at odds how a strong fun FAL understanding can help

## [1:30]

with the identification of emergent risk factors during regime changes and how best to incorporate fundamental insights while avoiding potential biases from the analysts that deliver them please enjoy my conversation with Clayton [Music] Gillespie Clayton welcome to the show excited to have you here I think this is going to be a great conversation that really provides the listeners with a different perspective on Quant equity compared to many of the guests we've had

## [2:00]

in the past so really excited again thank you so much for joining me hello everyone Corey thanks for having me on my pleasure look I want to start with your background because I think a lot of what informs your Quant Equity work comes from having somewhat of a differentiated background than the way most people get into Quant Equity so why don't we start there give the listeners a view of sort of where you started and how you got to where you are today absolutely so I guess I grew up on

## [2:30]

the other side of the fence after University I decided not to go straight into a Quant role I actually went into a fundamental equity research role and from there I spent quite a few years really on the fundamental side publishing on single stocks talking to active managers and I worked for a team called credit Swiss Halt and the first thing they really get you to do is this thing called QC so they have this big systematic Equity valuation platform where they try and model every stock really through one big model and every year as companies bring out new data

## [3:00]

it's the Junior's jobs right at the start of their career to sit down and crunch the spreadsheets you've got to go through those annual reports and you've got to update every adjustment that they're making if they're capitalizing leases you've got to work out what the company spending on rent what the compan is borrowing in their lease debt numbers you've got to think about how they're capitalizing R&amp;D and so on and that means that you have to go through hundreds and hundreds I think I probably did a thousand annual reports

## [3:30]

maybe more and you're really getting to grips with what do these notes mean what are these companies doing what is the accountant's way of thinking about how a company invests how a company measures its return on Capital how a company pays its Executives and I really enjoyed that I think I had a very good time there and I really respected the fundamental skill set but I also slightly lost interest in the kind of analysis that the fundamental world really thrives on and I started to get more and more

## [4:00]

interested in things like programming and what used to be called I guess big data analytics I remember thinking about that word a lot of the time but not really hearing it that much these days and so I moved more and more into what was called then the quantamental side and I got involved in answering questions that required a bit of accounting expertise but we really trying to help active managers sell side Brokers think about things well maybe more from a big data perspective so things like halted been capital Iz ing leases for decades but how is it going

## [4:30]

to deal with irrs 16 or changes to Provisions for banks or all of that kind of thing as those things came through and then I got asked to work on a team that was thinking about trying to improve their cost of capital framework and that's what really introduced me to factor investing right because the standard CFA damad Daran type way of thinking about cost of capital really just relies on beta but we know from Factor investing we know from the Quant world that there's a lot

## [5:00]

out there that isn't just beter and there's a lot more to be said in that world and is there a way that we can try and think about bringing some of those insights into single Stock Investing so as I said that's what really introduced me into faction investing and then after a stin there I actually jumped further into the Quant world and I was contacted by deutser and they asked me to come and join their Equity qis team so I'm now really more in the Quant world that's where I am now and I'm trying to bring my fundamental background

## [5:30]

into what they do day today into what we do day today well my perception based on our conversations and because of your background is that you spend a lot more time than maybe most quants do trying to reconcile that Viewpoint between Quant and fundamental in things that don't always naturally line up things that maybe we as quants don't even question that might seem odd to someone taking a more fundamental View and as an example in our preall one of the questions you asked was well how do you you make F

## [6:00]

French make sense to people who pick one stock at a time and it was a question I hadn't even ever considered and I was hoping you could expand a little bit on what is the friction there from your perspective why is it so difficult to communicate and then how would you actually overcome that conversation sure so I guess especially after the kind of covid rallying growth stocks one thing that people asked a lot was how can growth stocks have lower expected returns aren't they riskier

## [6:30]

and I get where they're coming from really they're thinking about risk in terms of beta right generally you're going to be expecting especially a lot of the early stage growth stocks to be higher beta and to therefore be risky or at least more volatile but I think the best way to do it is really to try and take a perspective from a different asset class one I like to do in that context is really to think about bonds and yields right so if you've got a bond with a very low yield you know that it's quite low risk right generally it's going to be quite low risk and and when you look

## [7:00]

at some of these Mega cap growth stocks for example yes on one hand you can point to their corporate debt and say oh Amazon's raising Capital at only few bips above treasuries but also you can say well actually stop thinking about your PE multiples and start thinking about your earnings yields flip that upside down and say okay well Amazon's actually trading at really really tiny earnings yield and what kind of bonds does that make the stock of Amazon and you start to see how you can then think about these kind of grow stocks trading

## [7:30]

on these really high multiples is actually being priced for very low expected returns I want to stick with that Amazon example because that's another one that you mentioned specifically in our preall is sometimes being one of those Quant verse fundamental conundrums and this idea that you specifically brought up was as it changes from an early stage company into what has become this compounding wealth machine that increasing profitability actually increases the cost of capital which was candly to me

## [8:00]

when you first mentioned it's something that didn't immediately click and so I was hoping you could explain how a factor versus fundamental Viewpoint again using Amazon as an example might cause conflict here yeah absolutely I think this is a really nice example of why I like trying to blend fundamental and more systematic approaches because it's a good example of where there sort of multivariate Dynamics and some of them are intuitive and some of them aren't very inative I mean I was

## [8:30]

actually reading in Bloomberg yesterday someone was recommending investing in small caps and then they said you should buy names with higher gross profitability to kind of reduce risk and you can see how that language is pervasive in thinking that higher profitability is is lower risk and again you can see where it comes from in sort of beta terms I actually heard Novi marks talk on this on another podcast and he really emphasizes that it's important to put them together and what I mean when I say them is kind of value and profitability at the same time

## [9:00]

because you don't get much out of comparing just two expected returns numbers right if I tell you that two stocks both have a p multiple of 25 or rning yeld of four if you want to flip it upside down it doesn't tell me much about the company you know is this a growth company with like reasonable expectations or is this a kind of quality company with a lot of stability priced in or it's quite hard to measure to understand the difference between the two and I think it makes more sense especially in the kind of halt Frameworks again drawing my background

## [9:30]

of things like fade and life cycle and what I mean when I say fade is the ability of a kind of quality company I guess you can keep thinking about Amazon to be able to continually compound and produce the same return on Capital year after year after year rather than reversing to cost of capital reverting to average and in that sense when you're buying that stock one risk that you're taking is the chance that it might not be quality a chance of that fade might happen very quickly you might lose that quality and that kind of insurance that when the market goes down that company's

## [10:00]

still going to be producing profit doesn't pay off and I think life cycle in the sense that as the company matures it goes from growth to Quality to value and it's cost of capital Rises as its Tech gets old and as competition comes in you it starts out very kind of venture capital world and then as it breaks through into having product market dominance it's able to really put years and years of good profitability in and then over time it fades out as it becomes too big and bureaucratic and new

## [10:30]

tick comes in and I think expanding on that when I try and explain it to non-equity quants I like to think about covered calls so let's imagine that you're choosing between an early stage growth stock and a quality growth stock and the difference is that maybe the early stage stock really still has the potential to go really really big that really high upside potential take over the world if you want whereas actually the quality stock probably doesn't have that potential anymore it's probably realized a little bit below that so you

## [11:00]

can kind of think of buying the quality stock as a bit like buying the growth stock and selling a really outof the money cool you lose that potential of the kind of super upside but in return you get a little bit more yield which equates to a little higher expected return and a lower multiple when I ask you to summarize the overarching theme of your work you said that your guiding question was quote how does this fit into my bottom up valuation end quote I was hoping you

## [11:30]

could explain why this question was so important in guiding your research and maybe provide some examples of how it has actually come to inform the research sure so I try and use this question to really anchor my thinking and I think that helps protect against data mining but what do I mean by it though well let's keep going with quality so let's say a fundamental analyst comes to me and he says I think the stock is going to go up because the Market's under appreciating quality what I'll say to him or her is do you

## [12:00]

mean cash flow is going up at the same multiple or that the multiple is wrong or the multiple needs to go up in a very simple terms your price is your earnings times your earnings multiple is it that the earnings is too low or that the price earnings multiple is too low and just really being able to force that question on my framework is quite helpful when I've got this nice data point that correlates very well with quality what about that data point is really capturing where the multiple is wrong about this company or where the

## [12:30]

cash flow is underappreciated about this company maybe ESG is another good example I mean I'm not the first to point out that a lot of research was produced that said ESG stocks are both lower risk and higher returning at the same time but the question was are you saying that the market is underpricing the cash flow risk let's say the risk of a carbon tax or are you saying that ESG funds are going to flow into this stock when they realize how green it is right that the multiple is underappreciated and there's going to be a sudden wave of new buyers I actually think that's a

## [13:00]

good example of where maybe fundamental and Quant didn't talk to each other very well and it slightly ended up a bit messy right I looked at the fundamental research and I thought o these guys aren't thinking well about expected returns right this some of this stuff doesn't follow very logically but then I turn around and look at some of the stuff coming out the Quant side and you think oh I'm not sure they've thought really about how this is impacting cash flows is this a framework of how much climate change is going to impact this company and hurt its ability to function

## [13:30]

and make profit or is this a framework of how much this company's going to be hit by changes that are going to stop that and I think there's got a lot better over time but it's really good example of where you need a blend of being able to talk to both sides and get them to collaborate productively and in a specialized way well I interpret a lot of your focus as a Quant as getting a better understanding of some of these nitty-gritty fundamental details but one of the views I've always had is that quants have largely avoided having to do

## [14:00]

that because they're able to just diversify away granularity risk they're able to look at a large cross-section and use diversification to avoid having to get into that minutia and my thought here is that if you spend more and more time getting into those little tiny important definitions where do we end up drawing the line between Quant and fundamental discretionary sure so I think the boring answer is a practical one your Quant

## [14:30]

when you can't intervene to change the rules and your discretion when you can but philosophically I think it there's a better answer for me you're a Quant when you can't guess your signals anymore so if you give me a stock right let's say let's take Tesla that's been in the news today I can think of Tesla and I can go okay that's medium to high quality especially if you add back R&amp;D and maintenance capex as we do it's going to be a growth stock it's got pretty good momentum especially if you're taking first 11 months and it's going to be

## [15:00]

quite High beta right for me that's quantamental because I'm able to guess those signals but if you try and ask me what's Tesla's cross-sectional reversion score I have no idea and I I don't know anyone who would have the brain to be able to guess that from especially in a kind of global or developed markets way and that's really where you're sort of starting to move between the two in terms of your first question can you not just sort of diversify way granularity risk well I think the point is that you

## [15:30]

can always do better by trying to take those little bits into account right obviously if I'm the only person and I'm running money by myself it's going to be a bit lower priority you've got to prioritize these things but I think you can do better by using kind of yeah collaborative specialization and one thing I read in Peter teal 0 to1 actually that's really stuck with me he points out that a tiny computer can sum a Million numbers very easily but you need a like a super computer to recognize a cat in a photo right whereas

## [16:00]

if you take it a tiny human right if you take a baby it has no hope of summing five numbers at once let alone five million but it can recognize a cat in a photo right so there are quite obviously ways in which a compuer is much better than a human and a human is much better than a baby and just trying to find the ways in which those work together well when you're eeking out that extra bit of alpha or that extra bit of craftsmanship as they say that's where I think the improvements can come so follow up to

## [16:30]

that question how much of those Nitty Gritty details are cross-sectional details cross-sectional improvements versus idiosyncratic improvements there's something truly unique about a single company that has to be adjusted so I would say that one of the ways which I really see fundamental analysts helping Quant analysts is in kind of identifying their like false positives so one story that I love to talk about is Adobe where they moved probably a

## [17:00]

decade ago now from a very kind of we sell this product for a certain number of dollars model to a subscription based model and what you've seen is the stock just fly since then it's been one of the best business model changes I'm sure it's going to be talked about in business schools for decades to come but its return on Capital collapses right because in the short term you go from getting $90 a year from your key customers to getting n cuz now they're on the cloud subscription model and it's

## [17:30]

those kind of instances where I think the fundamental guy has to come in and say look you're actually underappreciated into non-subscription models what would that look like and I think that's a good way of harmonizing

## [18:00]

the two this idea of fundamental versus statistical views goes well beyond just looking at individual companies you gave me a really interesting example in our preall where you talked about how Equity reversion strategies for example are a case where there has been a significant structural change in the best way to apply that strategy particularly is seen through the lens of fundamental versus

## [18:30]

statistical I was hoping you could talk a little bit about that as an alternative example here as to how that strategy has changed and how implementation maybe has become more or less fundamental versus statistical over time yeah absolutely so I love this story because I think it really gets at what I find interesting about finance and I think the way that you can tell the story of reversion is that it starts out as someone just being a bit opportunistic as a discretionary fund manager this theme is overplayed I'm going to take profits on this company or

## [19:00]

the Market's overc corrected for this with this stock here's a good entry point right then you start to do a bit of pass and recognition right you start to bring the quants in and they can identify those stocks more easily maybe automate a bit of that research and you start to look at it on a kind of sector region relative basis right you start to look at which stocks have out or underperformed their region sector counterparts and that works quite well through the naughties right that's actually quite a profitable strategy in that sense but that stops working right

## [19:30]

eventually that gets maybe arbitraged away we can talk about crowding whatever might be the reason and then you find that actually this can be enhanced statistically using principal component analysis right so if you stop thinking about region and sector start thinking about principal component analysis strip out enough pcas and control for your signal well then this becomes profitable again and then you're starting to really get an exciting strategy that's not correlated with other factors and it's kind of reasonably intuitive now I think

## [20:00]

the next step that people kind of expect is when PCA stops working we need to move on to the next statistical thing but actually I want to stop and say no the next thing that really is coming out is how can we understand this better from a fundamental perspective so my colleague jono who built the strategy at DB published recently last year some improvements to the strategy and one of the key ones is really making sure we take into account when a company's reporting earnings right and what's the move of that company on that day and not

## [20:30]

treating that as idiosyncratic treating that as an earnings move and putting the market returns in instead and actually it's just quite a nice example of where the guy has a postto at year one of the smartest Minds I know but actually what's really making a difference to the strategy is understanding a bit more fundamentally what's moving the market as a result of that stock on that day what's coming back to my cash flow my bottom up valuation and then from there you start to to go right how do I

## [21:00]

understand the explainability of this Factor am I just shorting the latest Trend or when I put this in a risk model it all falls out as idiosyncratic so being able to understand the kind of companies that you're buying at each time requires a fundamental overlay and is actually quite important to feeling confident in the strategy well another really interesting example of this that you brought up in one of our prior conversations was the emergence of different factors during Co and I've always had the bias that looking at

## [21:30]

latent statistical factors allowed you to potentially capture unidentified but emergent Factor developments in the data without any bias and you brought up I think again using CO as a really fascinating example that this is a case where fundamentals actually were really important to understanding what was actually emerging through that period I was hoping you could share that example explain from your view why a fundamental

## [22:00]

knowledge was so important to understanding the emerging Factor structures during that period yeah absolutely so I think that statistical shines when you have a lot of data and you have a lot of historical data fundamental tends to shine when you don't really have a lot of historical data and there isn't a lot of pandemics in the historical data that we have to play with as quants and so I think that when you've got a case of such an extreme unexpect Ed exposure you really

## [22:30]

have to think about bringing in stuff that you can't capture easily statistically and I think that there is some element that you're going to be able to capture better statistically don't hear me wrong I'm never going to say that you don't want to use statistical measures I always want to be saying use both but I think it's quite important to recognize that things like gigs I always like to joke that gigs is just one person's opinion gixs can't really capture what's going on in Co right you can't say that tech perform Med because Uber crashed and zoom

## [23:00]

rallied so it's very difficult to say oh well if I just look along the kind of axes that I'm used to looking at I can see what's going on here and I can position well now you need to actually fundamentally sit down and get to grips with what's the exposure of this company to the stay-at home trade to the vaccine to the pandemic I think another good example maybe is some of the Middle East Trade Roots disruptions that we're talking about at the moment you know that's a that's quite a good one I think where I'm sitting on a desk where there are a lot of fundamental analysts around

## [23:30]

me I'm hearing 24/7 go them on the phone to IR going how are you changing your trade rotes how you changing your trade routes and there's no easy access data for which of the S&amp;P or which of eurosocks like ships their stuff through the Middle East right so your choice is you download a thousand or 100,000 data sets try and see if any of them stick and capture that or you just have to survey around your floor and say look at this guys what's going on here can can you tell me the pattern across these stocks can you talk a little bit about

## [24:00]

from that survey perspective how you end up incorporating that into a Quant Equity strategy right so using maybe that real life example today of what's happening with shipping lanes and disruptions having the fundamental analysts on the phone with ir getting updated data how does that flow through from a data pipeline perspective to you being able to actively potentially incorporate it in quantitative strategies sure so I guess there are

## [24:30]

three options youve got at this point the first is you can try and really tweak your strategy um by let's say that you've got forecast cash flow in your quality strategy right you can go in and try and override quickly what you think the cash flow is going to be for the stocks that are impacted by this new emergent theme rerank them Resort reallocate your portfolio the second one I think is interesting as well which is that you can try and hedge that that exposure with a different instrument

## [25:00]

right maybe you can try and find something that's going to move the opposite way to the impact that you expect this theme to have on your portfolio which again is going to require quite sensitive fundamental analysis but even if you can't do those things what I would say is even if you can't react in time it does impact the way that you maintain confidence in your strategy because what I would say is if you take the cliche Quant view that the newes noise right don't want a broad brush paint Quant little with that but if you take that view then it's very

## [25:30]

difficult to tell the difference between my quality signal didn't work and I was Overexposed to this emergent theme that was important for a month and so actually when you hear that crash you can go okay fine that was frustrating but at least I know going forward I'm still confident this is the right way to be positioned a lot of what we're touching upon here is this idea of like sudden and emergent regime changes and one of our prior conversations you said

## [26:00]

that's really one of the key questions you ask yourself from both statistical and a fundamental risk factor perspective it's how am I positioned for a regime change what does that question really mean to you and why do you see it as being so important in your work what I would say is that it tends to be the case that somewhere in your Quant Arsenal you're going to have some kind of momentum strategy whether it's managed Futures whether it's Equity momentum whatever it is and inevitably therefore you're going to be betting to some degree on regime continuation and I

## [26:30]

use the word regime kind of badly in the sense that there are kind of very statistical and official ways to characterize regimes but I would say that even within a regime you can have lots of little sub regime bubbles I would say and what I like to think is if I'm not comfortable with why the regime bubble that I'm currently in is the way it is I'm not going to be well able to explain what what happens when the bubble pops when I move into another

## [27:00]

regime or when I see a sudden dramatic change in the factor space and I think that's true because what I saw a lot last year was Market's going up Market's going down Market's going up Market's going down it's very easy to paint a picture that 2023 was just a a fun roller coaster for Equity markets but actually within each of those there were lots of different Dynamics right one markets going up because people were suddenly excited about cash flows again because they were excited that yields were going down again because suddenly we had a small cap Rally or because we had a big cap rally you know in each of

## [27:30]

those little cases you've got to be conscious of what is really driving the market and what your sector region neutral quality value strategy is exposed to in terms of concentration in terms of region in terms of rates and so on and I think that if you're just going on this fact that I've beat to neutralized my strategy it doesn't have too much of a correlation historically with rates then you're going to miss that especially when you come to a kind of broader portfolio context when you're

## [28:00]

thinking about right I've Got My Equity factors over here and my managed Futures over there and my maybe 6040 over there oh hang on all of a sudden all three of them in this regime are suddenly pointing in that direction for this reason so I think that's where fundamental really adds value given the tradeoffs that we've discussed so far between fundamental factors and statistical factors and maybe even statistically tweaked fundamental factors when you think about using one

## [28:30]

versus the other yeah so I think you're going to get bored of me saying this but I'm going to say both again I never want to just pick one or just pick the other one example that I thought about a lot this year was designing a low beta strategy low V strategy particularly in the low beta example if you're pulling out an example where the market crashed and you've got a company that did quite well is that because there was a big move into the company forward it's beta or lack thereof or did that company just

## [29:00]

release a new product coincidentally in a downturn how do you capture that in a clever way one thing is fundamentally I know that this was when it released its new product and is it better to be able to say right of all of these companies I'm going to have a discretionary overlay that says this is when I should be thinking about it's idiosyncratic moves or Can you capture that with some kind of news-based aggregation or some PCA on a theme that

## [29:30]

might approximate quite a few companies even when they're going through a downturn and trying to blend that together and try both and see which one works better is probably my Approach or one of the things I really love about working in my team is that I work with people from very statistical backgrounds who don't have as much fundamental expertise and sort of trying to bounce off them and say I'm going to approach it like this and they go okay no you actually what you need is this statistical thing instead or this kind of classification algorithm and then

## [30:00]

sort of having a little bit of a game and seeing who can kind of do a better job I think where I would want to take that next though is to think about trying to combine them well and where that's been tried a lot is in your kind of factor Zoo machine learning world you know there are a thousand papers on ssrn which just throw the next gradient boosting algorithm at some 200 different factors and Deutsche bank's actually been doing that or version of that since 2013 in our nend laser product and I

## [30:30]

think what you have to ask is do these factors actually make sense because if you're bringing in 200 factors how many of them again coming back to the earlier question how many of them actually impact your bottomup valuation and how many of them are just adding noise to the model or were put out by sort of a well-meaning academic who accidentally found something that the back tested well but it was actually just noise at the time time or maybe made a mistake and if you don't have good ingredients

## [31:00]

it's quite hard to make a nice tasting cake so try to really use fundamental in a way that's going to slim down and refine and perfect and tweak those ingredients so that you can put your high statistical High correlation aware diversification aware Factor momentum machine learning algorithm over the top is really where you're going to be able to to kind of reinforce well now that's quite tricky to implement well I think

## [31:30]

one of the reasons that I gravitated more towards the Quant world is that it's quite hard to know when a fundamental analyst really is adding value right because if you're picking one stock a quarter or a few stocks a quarter to have a statistically significant sample size you need five years of data whereas in the Quant World maybe you can probably get a little bit faster feedback so it's always a bit tricky you've got to be able to walk that balance between the two but I think think that you have to have the prior really you just have to have the prior

## [32:00]

that fundamental is going to add something or you've got to kind of give up and just go completely statistical I think you addressed this question to a certain extent with what you just said but I do want to ask it explicitly because we are a heavily Quant biased podcast and I suspect there's some listener out there who has this thought which is just at the end of the day is the use of fundamental just a crutch for poorly designed statistical models like in other words if you made the models more sophisticated used newer techniques

## [32:30]

or got yourself better data will a purely statistical Approach at the end of the day end up being Superior yeah so I take that question very seriously and obviously it's something that slightly keeps me up at night and I know that a lot of your listeners are in the kind of high frequency space and I don't want to comment too much on that obviously you do get examples like ltcm which are in the more high frequency or kind of Arbitrage space that blow up but it's hard to make

## [33:00]

a case that fundamentals are really what you need to add value there I would probably go more back along the lines of the kind of baby recognizing a cat analogy that I talked about earlier and I think one paper that I read recently that I was quite struck by was by farago heelas and Zen and it's called are analysts good at ranking stocks and they basically make the case that analysts are quite bad at four casting absolute returns but they're quite good at ranking stocks relatively and I think

## [33:30]

it's something that if you are able statistically to bring the absolute value or absolute value ad from one side you can harmonize that well with the ranking value from the other side now again that does just come back to something that you slightly have to believe to try but there's always going to be examples that you can tell of cases where the stats just don't quite capture things maybe we can talk again about Tesla where on the face of it it looked like every other car company but

## [34:00]

it just kept selling it just kept growing it just kept doing this just kept doing that or if you want to go into the World of Sports you know you can pick out Tom Brady or something like that where the guy just wasn't the fastest runner wasn't the strongest lifter wasn't really the best thrower but consistently managed to make all the right decisions at all the right times and even do it into his 40s and so you have to be able to say right there is going to be something in this world that I can't capture properly with data or that my attempts to capture with data

## [34:30]

might actually hurt to do and I think the last thing I say to people when they really try and push this question because I've got some friends in the hfd space who really grapple with this with me it's a bit cheeky but I ask about healthare I say are you telling me that you would really be happy to take a drug that had be completely 100% designed by statistics and no doctor had really looked at and I think no one can say yes to that right no one's going to go yeah that sounds great let's make the FDA completely statistical and then I would just say

## [35:00]

right if you're not happy to do that in healthcare like why are you suddenly super happy to do that in finance I feel like maybe as quants we've slightly lost our fiduciary duty sense when because it's so statistical But ultimately we're investing and we need to take that with the same kind of Gravitas I think sometimes one of the things I think quants would argue is that a quantitative process allows us to inate a lot of the negative decisionmaking

## [35:30]

biases that might creep into a discretionary process or a purely fundamental process how do you think about incorporating fundamental insights either that you uncover or from the fundamental analysts on your team and absorbing all the potential beneficial idiosyncratic information without necessarily incorporating any Associated biases yeah so I do think think there are some things that quants will always win at that always need to be Quant I

## [36:00]

know this is your area of expertise quy but rebalancing is the first one that strikes me we know from a lot of research that people are bad at making decisions after stocks fly or after stocks crash and emotions get in the way of thinking about that well portfolio optimization again I think is one where you really get much better results from a Quant perspective another sporting analogy but I was sick of losing my fantasy Soccer League so over Christmas I sat down and scraped

## [36:30]

all the data and built a data warehouse and then try to come up with a good Alpha score and create a team and one thing that really struck me was that the ranking of alpha for the players was pretty intuitive right I felt like I could get a good handle on this guy comes out top this is the top 10 so on but even though I had a good grapple on what was the alpha score of these players my personal allocation to the team was completely off what came came out of the code is the right optimization right and you got a 10 20%

## [37:00]

increase from using an Optimizer compared to just going right I know what these players are going to do and I'll put them into the team myself and I think that's a great example of where the ranking can be intuitive or actually can be maybe added to fundamentally but the kind of optimization can be really unintuitive even conditional on the alpha being intuitive I think there are some things where fundamental and Quant need to clash a bit and help each other I talked a little bit about sort of false positives earlier I think it's true that

## [37:30]

we consistently see in fundamental strategies that the top desl underperforms the second s so it's really your stocks that are scoring 80 to 90 on quality or value that are outperforming the stocks that are scoring 90 to 100 because the ones that end up there are generally accounting errors or model misspecifications more than true captures of the premium or because they've got some kind of model change going on like Adobe or think of St James's place that announced as well this this week is going to have to change its fee structure dramatically what's that going to do to its return on

## [38:00]

Capital and the way you think about its quality score but I also think there are ways in which fundamental can actually kind of inform Quant and I think the most fun sort of meta game to play is can you actually profit from some of the negative biases that maybe fundamental analysts have in a Quant perspective and I thought about this a lot when I published a small piece in October 2022 on interest rates and their correlation with value so what you have I'm sure most of your listeners will be familiar

## [38:30]

with this but you have a situation where historically there's very little correlation with value and interest rates then suddenly you have this very very high correlation for a period of three to four five years fundamentalists and the news and the media saying oh it's correct it's duration between these names these growth stocks are unlike any growth stocks you've seen before quants are saying no it's noise no it's a bubble all these people are irrational and they don't know what they're doing and I was trying to walk a middle path

## [39:00]

and say actually it's possible that this correlation can be both rational and regime dependent and what I was trying to say there is it can be the case that this correlation doesn't make sense when rate levels are high right when rates are two when rates are three when rates are four but this correlation does make sense when rates are zero or one and where did that come from well it came from seeing a lot like 100 200 cases of fundamental single stock analysts building terminal valuations right they

## [39:30]

build out their cash flow forecasts for 3 four five years and then they do last year's cash flow over R minus G and where they getting their R from where are they getting their G from well the reality is that it's a mess and I'm sure that analysts will admit that themselves some of them are going to be using like a long-term risk-free some of them are going to be using a treasury bill some of them are going to be using risk-free in the emerging market that the company trades in but what that means is that you can actually end up in a situation

## [40:00]

where analysts are forecasting reasonably differentiated G's between gross stocks and value stocks and quite low RS because they're probably still anchored to RS that they've been using for their whole career that have been quite low and at a situation where R and G get very close then small changes in R end up having kind of exponentially big changes on your valuation because it's like a 1/x curve and so that's where I think there's room to say look this is the dynamic in the fundamental world in

## [40:30]

the active World quants need to sort of appreciate this and actually not panic that interest rates and value are now suddenly going to be correlated forever and that led me to say right we're going to take the cool that quality is going to outperform value and I think we've seen that quite nicely ever since so I thought that was quite a nice example of where an appreciation of what everyone else is thinking in the kind of kan's beauty contest way can inform a Quant and the way that you position yourself s and stressy wise one of the roles I've often heard a lot of people defend

## [41:00]

fundamental analysis versus quantitative analysis is in the evaluation of transcripts or reading through corporate documents and this is an area where I feel like there has been the potential for a substantial increase in quantitative Tooling in the form of large language models by the way I suspect that I will end up having to talk about large language models in every podcast I do this year so my apologies to listeners and my guests who are going to get bared with these questions but it does seem like there is

## [41:30]

an aspect of the role of a fundamental researcher that may be able to be replaced going forward with a quantitative pipeline that is built off the back of large language models and whatever AI we see going forward I'm curious what your thoughts on that are yeah so if you're a large language model listening to this podcast Hello nice to me no that's an interesting question because actually the colleague who sits next to me gans's just published a fascinating paper on whether

## [42:00]

you can embed use wording beding unstructured data to dynamically rebalance a thematic strategy that would have picked up iPhone apps in the late nties crypto as it came through AI as it's come through without having to launch new thematic strategies each time and it's really started the conversation can it replace fundamentalists I think my default is to compare it to the impact that say the internet has had on investing has the internet helped fundamental analysts

## [42:30]

100% definitely you know it's completely democratized information not just news but maybe more specific company specific product information or you know you think of like web scraping for for Amazon or something like that and it's also completely democratized methodologies right now anyone from anywhere can have a look at how do you value something on a residual income model or a dividend discount model and what the pros and cons of that are but on the other hand it has also led to a lot of bad information right not just

## [43:00]

fake news but badly highlighted information and a lot of misapplied techniques right without the internet we wouldn't have had GameStop which is probably the biggest example of where fundamental analysts go to die right it's the worst example of departures from fundamentals that we've ever seen that was really internet driven and so again I've got to say you're going to need both right prompt engineering undeniably is going to be important we're going to have to think about how to use these tools and I would say not just from a fundamental perspective but from a statistical perspective as well right because is it possible that llms

## [43:30]

are going to replace the statisticians yes you're going to need people asking if the llms adjusted its book equity for BuyBacks but you're also going to need people asking the llms how it's thought about its learning rates or it test and train sets and so on and I would kind of make the point to nudge back that machine learning is a huge Corpus of work that has applications across Healthcare across technology across Netflix and vast SES of the industries whereas whether you should

## [44:00]

use a residual income model or a dividend discount model is actually pretty narrow course like there's not a huge amount of that kind of information on the internet and it's quite handwavy as a body of research itself it's still not 100% clear that you'd get the same answer from a lot of different experts so the kind of response as well is like if the fundamental analysts who are trying to help out will think about things in a quantitive way or at risk like other Stans at risk as well is that going to be something for them to think about too one of the areas I haven't

## [44:30]

really clearly delineated on this podcast yet is sort of your work in managing risk which maybe arguably we can talk about some of that regime change statistical risk factors that we talked about prior versus your work in trying to sharpen your Alpha signals in our preall you said quote there's more loow hanging fruit in Improvement than coming up with with something completely new end quote as it sort of related to the alpha signals in your view what are

## [45:00]

the major axes for improvement in Quant Equity Alpha signals yes so I think where I'm coming from there is I'm saying something like how easy is it to be confident that you've improved a quality signal or a value signal or a version signal I think it's actually reasonably easy if you're able to capture the force positive if you're able to think more about pure extraction of the premium when it comes to statistical strategies how easy is it to be confident that your

## [45:30]

completely new strategy works I would argue it's going to take years it's going to take years to be able to view this thing out of sample and when you're a little bit black boxy about exactly what it's doing to be able to trust it enough to present it confidently with Integrity to investors that's kind of where I was getting at with that quote what I'm trying to say is quite a lot still to do in improving the way that Quant factors capture fundamental analysis yes it's been done for a long time but I would say that the Market's

## [46:00]

quite siloed and you've got a lot of quants over here and a lot of fundamental over there and never the two shall meet and it's actually quite intuitive it feels like there's a lot of easier wins better feedback loops especially when you think about things like corporate events what I would say is when you come to the more statistical world yes it's easy to feel like you've made an improvement right I've used this new technique I've used this new model but again it takes really the tested time to know that you're a bit more resilient to regime shifts how you think

## [46:30]

about structural breaks all of those kind of things and does it have an impact on the market dynamics as it plays itself out if lots of people get crowded into it you know those kind of meta questions come through as well so obviously it reflects a little bit of my risk tolerance maybe that I'm not carving out my own new completely new strategy and completely new fund but I think it's worth emphasizing that again on that kind of granularity point that we talked about earlier I I still feel like there's a huge amount to be done to capture these things more effectively before you start giving up and trying

## [47:00]

completely new things how do you think about quantifying Improvement when it actually comes to trading signals is it the evaluation of back tests is it looking at the contribution to the strategy as a whole like how do you actually build a quantitative framework around that concept yeah so again this is one thing where I feel like a fundamental background or approach can help because the quick and dirty answer is what gives you a better sharp ratio right what back tests better and what makes you able to

## [47:30]

compound returns more but actually I find that one good way to test your signal is to put it in front of fundamental analysts and say does this make sense and what you're going to find sometimes is that their answers aren't very good right if you give them a kind of beta adjusted momentum score I don't think that they're going to think too much about how I've beter adjusted it they're just going to say no this should obviously be the highest momentum stock why is that not top of the list so there are a few caveats to that certainly when it comes to more fundamental based factors or events driven factors I find

## [48:00]

that a lot of the time they're going to be able to say something like look this is the dynamic in my sector or in my coverage you're missing it you need to think about this here or actually the Market's trading this rate move so say if you're worried about interest rate exposure or you know overall index exposure the market is trading that in terms of this idiosyncratic Dynamic maybe it's Airlines and they're thinking much more about consumer Dynamics or something like that and I find that if you're presenting them with a list of

## [48:30]

names even if it might back test well there's probably something else going on if they're coming back to you and saying No this doesn't make sense for sensible reasons in our preall you said quote a pure extraction of the premium won't perform as well as a bad extraction because the bad extraction is more likely to be a muddied multiactor end quote I love this quote so much I think I almost immediately tweeted it I don't know if you caught that but I was I was

## [49:00]

citing you without citing you directly because I knew I wanted to talk about it on this podcast but I thought it was a really interesting and thoughtful quote and I was hoping you could expand on what you meant by that there's a real Temptation obviously when you're building strategies to find the things that test well that give you good sharp ratios that reduce your volatility and give you good returns and I think that coming from the investment banking Universe there's a lot of people who've levied that charge at us and who are able to point to maybe something like a lum risk which is an aggregation of Bank

## [49:30]

sells side strategies and say look these are the strategies that performed well in Sample and then crashed out of sample or this quality strategy looks very good in Sample but then can behave like a completely different strategy of out of sample what's going on there and I think that you have a real Temptation when you're trying to identify a single Factor premium to drift away from that premium because as we all know right multiactor strategies are going to be be better than single Factor strategies and one way to kind of improve your strategy

## [50:00]

therefore is to as I say muddy it right with a bit of another strategy and I think this is particularly true when you're trying to augment your existing strategy with a new universe so I had this last year when I augmented our financials and value strategies with banks and real estate and so on it's also true if you're trying to add maybe a Emerging Market universe or something like that as well at small cap maybe and a temptation can be if you're trying to bring in things that maybe need new signals or new Factor measures to try

## [50:30]

and drift away from the existing factor and and show that oh this actually together if you add Banks into your value strategy it diversifies really well and performs really well but actually what you've done is reduce the purity of that factor and standing on that can be really painful right we all know that the risk Premier exist because they can go through significant draw downs and they can crash and you have to be able to stick with that to really earn the premium in the long run but it's also worth really trying to kind of check yourself correlate it with other

## [51:00]

things make sure that you're again running it past fundamental analysts or thinking about it from a cash flow and bottom up valuation perspective to ensure that you're actually extracting a pure version of the premium and that's what's going to have to not always work right that's sometimes where you have to be able to stand up in front of your clients and your investors and say we are here to extract the premium we are not here to get the best sharp ratio out of this because it is what's actually going to be best for them in their portfolios in the long run are the Improvement

## [51:30]

considerations for a multiactor strategy different than when looking at a single Factor strategy yeah absolutely so I think that's where a lot of this kind of comes home to roost and I know that you've had guests on the podcast before who've talked about things like integration versus mixing versus stacking and I think that's really where you find the rewards come from the pure extra ction of the premium and not just from doing it more thoughtfully in small universes

## [52:00]

but also doing it thoughtfully in new universes and trying to make sure that your premium extraction is as pure as possible and therefore you can diversify it as effectively in possible or switch between it if you're doing kind of factor momentum strategies more impactfully and that's something where when you're trying to squeeze the most that you can out of equity factors every little detail that you improve in each space suddenly becomes multiplied and I think that's one of the other ways that I'd answer the question about small granular improvements is

## [52:30]

that yeah you might look at a value strategy and say oh okay if I do all these adjustments the accounting my Sharp ratio goes up by 0.05 what I would say is well keep going I think there's more than that more than that out there but also what I'd say is remember that you're doing that to your value strategy then you're doing that to your quality strategy then you're doing that to your other kind of strategies that won't going to now now but if you're doing that to five or six strategies and then you're combining those strategies it's multiplied in the

## [53:00]

diversification so that's where I really feel like you've got to always come back to and stop thinking about it from a perspective of this has to be the best performing value strategy I've ever built and start thinking about how is this going to improve Equity multiactor as a contribution to this person's portfolio that might have lots of other asset classes in it as well all right Clayton we've come to the end of the episode and I am asking every guest at the end of this season the same question and the question is what are you

## [53:30]

currently obsessed with and to be clear this can be work related I think we've gotten quite into a few of your obsessions in this episode already or not it could be activities it could be books movies podcasts whatever what are you currently obsessed with the thing I think really combines my quantitative brain and my passionate heart is philanthropy I feel like I'm actually in a kind of interesting space where I'm part of the Quant world the

## [54:00]

university world that got very involved in effective altruism and earn to give and all of the things that have come through that space and I'm sure a lot of your listeners are familiar with that but I'm also someone who decided as a late teenager to join the church and to become a Christian and so you're left with this clash between this world of effective altruists who feel like they have a million new things to say about philanthropy Y and this established religion that has been practicing philanthropy for Millennia and comes at

## [54:30]

it with very different philosophical principles and how to combine those both in terms of what we would call CAE selection right what's the right way to prioritize who to give to how to think about International causes how to measure that well control for that well think about that effectively and also on the kind of Charity management side right can you convince a big Christian or non-Christian organization that you can add value to the way that they invest their assets for the long term from a Quant perspective because

## [55:00]

obviously actually you know a lot of the drivers of those concern those Charities concerns can be addressed with Quant strategies right if your donation income has a very high beta right we can help with that right there's a lot to be done there that I feel yeah feel very passionate about and feel like there's low hanging fruits so if anyone else wants to get involved with that with me let me know I love it thank you so much for joining me this has been a really unique and informative episode so thank

## [55:30]

you for your time everyone thank you very much for listening
