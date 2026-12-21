# Flirting with Models S7E11 — Giuseppe Paleologo: Multi-Manager Hedge Funds & Thinking Deeply About Simple Things
**Source**: https://www.youtube.com/watch?v=yxqTervPZe8
**Speakers**: Corey Hoffstein × Giuseppe Paleologo
**Caption source**: YouTube auto-captions (no manual subtitles)
**Last timestamp**: 1:31:50

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content.

---

## [0:00]

three two one Let's Jam hello and welcome everyone I'm Cory hoffstein and this is flirting with models the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy Cory hoffstein is the co-founder and chief investment officer of Newfound research due to Industry regulations he will not discuss any of Newfound research's funds on this podcast all opinions expressed by podcast particip are solely their own

## [0:30]

opinion and do not reflect the opinion of Newfound research this podcast is for informational purposes only and should not be relied upon as a basis for investment decisions clients of Newfound research May maintain positions and securities discussed in this podcast for more information visit think newf found.com [Music] in this episode I speak with jpe P logo or gappy as he likes to be called currently on Garden leave gappy has previously worked inis and quantitative

## [1:00]

analytics at Citadel as head of Enterprise risk at Millennium and most recently as head of risk management at HRT We Begin the conversation with a discussion as to what a Quant researcher actually does at a multi-manager hedge fund as a semi support role to a fundamental PMS gappy explains how portfolio manager coverage Factor hedging and internal Alpha capture can all work together to help maximize firm pnl we then discussed the broad field of

## [1:30]

factor research and portfolio construction where gappy shares some of his strongly held views both on how factors should be constructed as well as how they should be utilized topics here include Returns versus characteristics mixing versus integrating Alpha signals single versus multi-period optimization and linear versus nonlinear models please enjoy my conversation with JPI [Music] paleo gappy well welcome to flirting

## [2:00]

with models this is a real privilege to catch you while you are on Garden leave between firms and you've worked at some real Mega names and bring some really incredible experience to this podcast so could not be more delighted to have you today thank you so much well thanks to you Cory I just wanted to say that I have been listening to your podcast for years and years so I feel like I already know you I appreciate that so let's get started with with just setting the table

## [2:30]

for folks who maybe haven't been following your meteoric rise to fame on Twitter at least with a bit of your background so people can know what your experience is and what you're bringing to the table here my name is jpe Paleo I go by the nickname gappy g a p py i have been in the industry for about 14 years before then I was an applied mathematician working for IBM research

## [3:00]

in Yorktown Heights I transitioned into Finance first I moved to axioma which is a factor model and optimization provider I got called by a recruiter for cadel so I got hired by Citadel I worked there twice I worked at Millennium as head of Enterprise risk at HRT as the first set of risk in between I was also a quantitative PM for a relatively small Edge fund I did leave HRT in November of

## [3:30]

last year and I will join basne asid Management in November this is public information and I just want to mention that of course everything that I say has nothing to do with my previous and future employers I wrote a book called Advanced portfolio management I have actually funny story about this so Advanced portfolio management is actually simple portfolio management people get caught into this title

## [4:00]

Advanced portfolio manager and I am writing a second book called The Elements of quantitative investing which is instead truly Advanced portfolio management so it's meant for the makers of tools and models and portfolio optimization whereas Advanced portfolio management I really wrote with fundamental portfolio managers in mind it's a book dedicated to them aimed at helping them in their everyday life sort of like a Iceland Greenland problem you

## [4:30]

got the names backwards on the books having read both your first book as well as a draft of your second book I cannot recommend them enough to your point Advanced portfolio management is not going to be for the most advanced Quant it truly is for the fundamental portfolio manager but it goes over some wonderful Basics and your new book does not shy away from the math and I think Quant practitioners will really enjoy it from at least the draft I read and I'm sure it's been far improved from there I look forward to picking up a copy and maybe I can get you to send me a signed copy my desk of course you mentioned

## [5:00]

your breath of experience and one of the first questions actually someone reached out to me after I mentioned I was having you on the podcast someone from Twitter said well the first thing I would want to ask and I think this was a great question was you have worked at so many different firms that people aspire to work at what are some of the idiosyncrasies between your citadels and your millenniums and your hrts I'll actually quote a co-head of one of these firms without mentioning his name who wants told me Citadel is Singapore it's

## [5:30]

centrally managed is very efficiently managed everything is clean and working Millennium is the United States because it's Federated if you want you could say it's siloed it's messy it's big but things work out in both models and so I would take that metaphor and I would add that HRT is a little bit like wakanda so

## [6:00]

is smaller in a sense is cooler the human capital the quality of people I think is probably the highest among the firms that I've worked at and they do things in very different ways than the other two will'll keep you from getting into too much trouble and mention anything else I love the metaphor there well let's talk about the roles that you've served in I think when we use this word Quant there's such a big breath of what it can mean to be a Quant and whenever I have someone young

## [6:30]

approach me and say I'm interested in being a Quant I'm like you're going to have to tell me more what that means to you because buy side Equity Quant is very different than cell-side derivatives Quant is very different than the high frequency Quant you've served in this role of what's called quote a Quant researcher at these firms and can you maybe describe at the highest level what that role actually is what does it entail what are the responsibilities as a way of introduction so I have served alternatively in two r

## [7:00]

I was QR in Citadel twice in the hedge fund then I was risk in Millennium and HRT I'm going back to QR in bam okay so I kind of oscillate between the two the two roles have similarities but also have fundamental differences in general I would say QR is meant to be in general quantitative services on the buy side or the you would say somebody's strats or a

## [7:30]

desk Quant or something like this but it's a different role on the sell side on the buy side typically a QR person serves Central Services does Central Services for the firm and those include hedging internal Alpha capture which we can discuss a little bit later Factor models and custom factors and then portfolio management advisory or coverage or engagement call it whatever

## [8:00]

but you basically help the portfolio managers in their daily job of understanding their performance and monetizing their ideas that is in a nutshell I think what QR is there is also some times attached to this execution Services entral liquidity book rle also advising the business heads or the head of the edge Fund in allocating risk to individual themes within a

## [8:30]

business typically the role of the function of allocating risk to the entire business belongs to the cro or the office of the cro in general the inspiring principle behind QR is that QR is meant to maximize the pnl of the firm by helping the firm monetize better their ideas through repeatable methods and also it's meant to help portfolio

## [9:00]

managers improve so it's a sort of advisory role to make them better risk on the other side so QR is like the attack function in a football team and risk is like the defense function in of sport team in general so you want to make sure that the risk appetite first of all of the partners is aligned with the risk that the firm is actually taking but also understands in detail what individual strategies do and

## [9:30]

prevents The Firm from incurring into the worst case or at least makes the worst case tolerable and develops the methods to measure risk and so on so risk management is also very very heavily quantitative in a sense risk management is the most intellectual role in the whole firm in my view like Risk Management is a misnomer risk management should be called rational decision making about investment in a firm the cro is truly a very important person

## [10:00]

especially on the buy side so the sell side and the buy side have fundamental differences with respect to these functions but I would say this a good healthy hedge fund has a good and healthy risk management function that matters that has bite this is for hedge funds now I do not have as an extensive experience on the prop trading firm side so my only experience is with HRT I would say that again without getting

## [10:30]

into details of HRT and how great and unique this place is but in HRT I think quantitative research and a quantitative attitude is really underlying the whole firm so I was in Risk there but everybody is way above average literate in terms of knowing all the basics so it's different there I want to say for listeners you should definitely buckle up this might end up being the longest episode I've ever recorded cuz

## [11:00]

everything that you just went into we're going to explore in this episode all those different roles and functions this is an exciting one and I want to start with this idea of portfolio manager coverage because this isn't one that I find comes up a lot when I'm talking to other quants maybe this is more an internally held secret and it's not a role I hear a lot about when people think about a typical Quant researcher so can you share what the scope SC of work is when you talk about that

## [11:30]

portfolio manager coverage concept I think that coverage is not a universal term I believe that it's mostly originally at least a c of specific nomenclature but in general you could call it also a portfolio management advisory or quantitative support whatever what does a PM coverage person to they do help on the two mandates of QR so the monetize side of things and

## [12:00]

the advice or analysis side of things let's list a little bit the tasks first of all there is a very basic thing which is there is a quantitative framework in most large firms not only platforms or pod shops but I would say at this point in any multi-manager hedge fund which is not necessary a platform it could be a 5 PM place it could be even a 1 p.m place place but in general most Market neutral

## [12:30]

hedge funds employ risk models Factor models to Performance attribution risk composition and the like so this has become a sort of normal thing and it's coming with baggage it's not straightforward especially when a portfolio manager is coming from a different experience so imagine you have a very talented stock Peer who worked for an Institutional asset manager or for a

## [13:00]

family Office Long only they come into a podshop and it's a culture shock because yes they rationally can think about their active positions but it's a very different thing to do it in the context of a long only portfolio versus well now my entire portfolio is Market neutral and my active positions are 10 times at minimum what they used to be it really messes up with your your head and you

## [13:30]

don't know what to do you don't know how much you should trade so explaining the model and training the PMS is maybe the zeroth order of magnitude task then from here what you do is you do some type of advanced risk analysis so you can explain to a PM where are they taking their risks you run also a performance attribution there is something more than the standard performance attribution that you can do you can do more advanced

## [14:00]

performance attribution you develop also these methods jointly maybe with other parts of the QR team that are not PM facing and then you solve thepoke problems what can be these problems I don't know in general for example you have Factor models Factor models are typically well defined and well tuned at the country level there are also global factor models that cover us and Europe or the entire world but every time that you go up a level you're going to lose

## [14:30]

something in the resolution power it becomes a tradeoff whether to use US versus global you gain and you lose something if somebody has only us for example coverage that's okay but if they have us and Europe then there are problems for example related to Market exposures right what is market exposure how you manage that so there are all sorts of questions oh the the loadings in a model are not correct so you want

## [15:00]

to address that and then of course there are cases when there are large draw Downs so go and find out what the source of the draw down really is typically you cannot explain a lot of the draw Downs in a factor model so most of the drawdown causes are in what we call idiosyncratic pnl which is not systematic p&amp;l it's not Market wide pnl it's kind of higher order let's call it higher order systematic causes and so there is that effort and then there are

## [15:30]

lots of problems that you hear from a PM you have your ear on the ground and then the coverage person will feed these problems back to the researchers that do Factor risk models or they do internal alphac capture or whatever so that they solve that so it's a very important thing in a sense everything in QR is Downstream of coverage like if there is no coverage the there is really no link

## [16:00]

between pure research and the pnl producers so it's very very important to do it well it's very important to be good listeners good communicators have like a sound quantitative training to have a disciplined research process because you do in a way very short-term research projects all the time and you don't want to fool yourself or the portfolio managers there is a very strong fiduciary aspect to this in a way you you are the portfolio manager's best

## [16:30]

friend that is in a sense what coverage is one of the really interesting data sets that you mentioned that a lot of these firms have is historical trading information both about the PM that you're covering but going back over time and cross-sectionally across PMS you mentioned on our preall that you can use this data to help understand the behavior of a PM and urge them to take more risk at times less risk help them

## [17:00]

understand their own behavior better to become sharper Traders it's hoping you maybe you could expand on what sort of useful studies that data allows in support of PM performance you brought to mind one important competitive advantage that especially a platform has over a smaller hedge fund what a platform brings is a depth and a breath of data

## [17:30]

of actually trading data for a QR person to analyze in general when it comes to portfolio managers that are not trading at very high frequency slower than a startup for uh Team so we are talking about turnover that goes from let's say zero nobody has a very low turnover in a Hedon from zero to let's say 15 20 times a year even more actually having end of day data is sufficient for non starb

## [18:00]

teams these are typically end of day position data you can also get nowadays intraday position data you can get order level information at the PM level in some cases most times these are not used because end of day data it's okay to look SOC called position pnl which is what you get if you multiply the close to close returns with the end of day position data tends to mimic the actual

## [18:30]

accounting pnl relatively well so the difference you could say is trading pnl or intraday Alpha good Edge funds have almost 20 years of historical data on PMs and they have 50 100 PMS at any given time you have this data not on the PM level you have this data the analyst level it really gets a pretty significant data set that allows you to generalize Behavior across time across

## [19:00]

PMS across sectors that nobody else has that's very important then what else do you have is kind of table Stakes all decently sized hedge funds and prop trading firms have a large budget for data for alternative data so you get good quality returns you get intraday returns end of day returns worldwide you have a good SEC master and you have a wealth of alternative structur data so

## [19:30]

you can also probably get unstructured data but I would say the role of transforming instruction data into structured One belongs more to a data science team than to a QR person your Primitives are basically large tables of structured data that you can use to create Factor models custom factors and various time series analysis and so on I read your book advance portfolio management before you and I ever spoke

## [20:00]

in hindsight I now see that book a little bit maybe as a love letter to the fundamental PMS you've worked with or perhaps somewhat in frustration hoping you can get them accelerated in their learning but I'm curious in all your work with these PMS what do you think the most unintuitive result arising from the QR research is for them to accept or integrate into their process as APM progresses in the journey toward

## [20:30]

more and more sophisticated analysis and understanding of their performance they get surprised at every turn so I think that APM who is relatively new to a factor framework will find it surprising typically this is the surprise hey today I made a million dollars in Nvidia but my idiosyncratic pnl in Nvidia is negative I have actually made money but

## [21:00]

how come my ID pnl in Nvidia and maybe for my whole portfolio is negative typically this is asked not in a happy mood I did make money I mean that's my money oh and by the way they say I made money in Nvidia the market is flat and still my pnl is negative how come and then you have to explain you have to show well but look sub industry that Nvidia is in has been making a lot of money today and Nvidia is super long momentum momentum at a field day to put

## [21:30]

these two things together and that's explaining more than the p&amp;l that you experienced in Nvidia so the rest is negative this is a little bit unintuitive and if we extend this a little bit thinking in so-called idiosyncratic space is a little bit hard in the beginning especially if you're coming from a long only background thinking in ID space is unintuitive but I think in the long run is very empowering to PMS because they learned

## [22:00]

to use this to their advantage and in a sense they realized that they had confounding variables in their mind that are not there any longer so they have this separation of concern I don't care about the market at least to A first order but we can discuss not completely but I don't care about lots of things that were on my mind and now I can look at say Divergence in performance in idos space another thing that is a little bit more Advanced but true is every PM

## [22:30]

believes that they have amazing sizing skills so that they're really good at sizing their positions everybody knows I think it's common wisdom at this point that the vast majority of Europe panl is coming from being on the right side of the bat of a stock not from being overly large in a stock overly small I can rationalize why people believe this I'll try to explain it in very very qualitative terms in the cross-section

## [23:00]

of a portfolio manager pnl is heavy tailed by this I mean that when you look at the p&amp;l at the end of a year for a PM typically tends to be equally distributed or fairly equally distributed across names however when the pnl is very large positive or very large negative you will see that the distribution of contribution across stocks becomes very skewed and

## [23:30]

basically a handful of stocks contribute disproportionately to the p&amp;l of that year so this is really the defining feature of a heavy tail distribution that when the sum is large the contribution asymptotically is coming from one or two terms from the largest term in the sum this is true and it's true within a PM and it's true even across PMS in a platform when a platform is making a lot of money for some deep

## [24:00]

statistical reason there is one business that is contributing 30 40% to the whole p&amp;l this is a very conspicuous fact when you see this other people making this amount of money or yourself having a killer year you associate this to sizing clearly it's my top name that made money so what you want to do is yeah you want to oversize but I think this is a little bit of a behavioral bias a little bit

## [24:30]

it's true but it's conditional on you making a lot of money in most cases a portfolio manager is not making that kind of money and so they think that they have sizing skill I believe this is sort of unintuitive result that takes a PM a little bit of time to accept it but it's also taking a little bit of time to QR people to realize that sometimes oversizing in certain conditions is the right thing to do for PMS I want to transition to talking about some of the hedging role and I want to start with

## [25:00]

maybe what is a basic fundamental question but I think an important one which is how is Factor hedging actually performed in a multi-manager shop in your experience are you applying the same factor model to every manager in the shop are they different Factor models are you hedging at the PM level or is it all getting rolled up and hedging at the aggregate level I was hoping you could share some of the operations there let me Define a little bit the terms here because sometimes

## [25:30]

there's a bit of ambiguity in the context of a long short Equity book hedging is a little bit different let's say if you are hedging derivatives book there are some high level similarities but at the same time not exactly the same what is similar is that you basically have a core portfolio of positions be them derivatives or just cash positions that's a given the portfolio is given and you have to add an overlay portfolio that makes the

## [26:00]

aggregate portfolio desirable under certain lens under a risk lens so that's what's similar what's different is that in the case of an equity portfolio you do it in an organization and that's generating a lot of additional complexity and also I would say that for 99% of people hedging is market hedging market hedging is straightforward the betas to the mark well understood

## [26:30]

they're quite accurate you basically compute your hedge ratio the transaction costs of hedging are relatively low and you're done there are details as well should you hedge to a future should I use spy should I use something else perfect but with a factor model you have factors first of all trading factors is more complicated and more expensive and dirtier than trading the market the factor portfolios themselves are pro es for the true systematic risk in the

## [27:00]

market so that's a pure mathematical issue let's talk about the organizational issue first of all some firms just don't do hedging even very large ones they don't do hedging what they do is something that we could call internal hedging which is you give a PM a mandate stay within this bounds of your Factor risk and then they will manage their portfolio they basically are using their old whole coverage Universe of stocks to keep within that

## [27:30]

limit so I am pushing the problem onto the PMs and good luck with it the problem with this is that sometimes a lot of PMS even if they are very pure they are hedging at their own level they tend to have the same directional exposures to factors and so the risk compounds lineary whereas the syncratic risk compounds more or less like the square root of the number of PMS at some point if you have enough PMS your

## [28:00]

momentum exposure becomes so prevalent that you have to do something and now you have to hedge anyway so what do you do the first thing you can do is and I'm talking only about organization here we're not talking about the math which is also demanding but you can create a hedge book at the firm level that contains let's say a momentum exposure in the opposite direction to the rest of the firm what happens is is that if momentum is losing money The Firm hedge

## [28:30]

book makes money but if momentum is making money the firm is losing money so the firm is taking the risk of that hedge book so what can you do you can push it one level down by mandating that you are Distributing basically the momentum hedge to the individual PMS that's a possibility you can choose some intermediate solution where you let PMS transfer some of the momentum hedge that

## [29:00]

is held at the firm level you could remove the firm hedge Al together and let the PMS buy a momentum hedge that the firm will create for them or maybe they can even go to a prime and buy a momentum Factor hedge I don't recommend that there are ETFs that are momentum factors they're bad momentum factors I think that a good QR team should do hedging internally but just to say there are a variety of

## [29:30]

configurations and then what else can you do is you can also have some purely discretionary not systematic not programmatic hedging that is decided by the management of the firm is the usual problem is it hedging or is it Alpha when it become discretionary hedging it's a little bit of both but that's another possibility so these are broadly the configurations for hedging so far in this conversation we've spoken about factors in sort of a

## [30:00]

platonic abstract way that they exist and we assume so far that our definitions of these factors are correct but when it comes to actual implementation at the end of the day idiosyncratic p&amp;l or alpha or whatever you want to call it is ultimately going to be defined by your Factor betas I'd love to know how do you account for the idea that idiosyncratic risk isn't necessarily pure Alpha and without a x

## [30:30]

an you know you've got a fully spanning Factor set you might end up just Levering up a factor risk you haven't accounted for yet the factor model does really two things at the same time does pricing so imagine the factors don't have any return so the factors are not anomalies you don't invest in factors but you account for factors in the returns of your Universe you do pricing with factors but you also do anomalies you want to capture anomal you need both

## [31:00]

you cannot do anomalies modeling without having pricing so the factor model serves this twofold role in addition to that a factor model as opposed to most of the economic academic literature a factor model also predicts risk which is creating a CO variance Matrix for your returns many many things at the same time and what is Alpha mathematically it's kind of well defined but commercially is less well defined what's

## [31:30]

really Alpha is cynically Alpha is whatever your limited partners are willing to pay for you could say well if I invest in momentum it's Alpha there is a famous quote by Cochran which is paper called discount rates I think he talks to a edge fund manager I suspect that the edge fund manager could be Cliff asnes so if he listening to this I'd really appreciate if it says no it was me or it wasn't me but basically because they're basing Chicago The Edge fund manager says yes these are factors but I

## [32:00]

know how to trade them Cochran says there is no Alpha there are factors that you know and factors that you know there is beta that you know and beta that you don't know in this respect you could say there is no Alpha to some extent everything is a factor like especially for St strategies a lot of what they trade is really pervasive factors okay great but also not true there are also things that are really pure Alpha single names very very narrow

## [32:30]

themes and so what is in the scope of a factor model and what should be a PM paid for if they T time momentum should they be paid for that maybe yes if they are just long momentum sh should they be paid for that maybe not there is really no right answer on this it's all partially negotiable and is also all part of a good QR team to design or to

## [33:00]

device the right incentives for PMS to create their portfolios I would say this though the number one sign of wisdom I think for both portfolio managers and quantitative researchers is a level of humility in understanding that models are by definition imperfect sometimes there are losses that are not captured by a models but they're clearly pervasive so the model is not good and sometimes there are PN that is also Factor but it's not

## [33:30]

captured by the factors you know it's there but it's very difficult to pin it down the model doesn't capture it it's very hard people treat Factor models as a given there are many Factor models sold by vendors and so on Factor models are not a solved problem we are very far from it that's my contrarian belief we're definitely going to dive into Factor models quite a bit before we go

## [34:00]

there though I want to briefly touch on this idea of internal Alpha capture Factor models are going to be a long discussion this one a little less so so I figured I'll get this one out of the way I want to talk about this third part of the QR role which is internal Alpha capture and on our preall you said quote once you solve the performance problem the ongoing problem is how to deploy Capital can you explain what you meant by that I think it's a little bit like in life first in life you solve a

## [34:30]

performance problem and then you solve a scaling problem first you want to understand that you're good at something and then you want to maximize your superpower like you want to succeed the most amount possible at what you do in a sense Edge funds face the same problem they start and who knows whether they're good or not they actually refine their processes they're good they actually have high sharp everybody who's

## [35:00]

sufficiently good I think at some level of size can make money this is a very maybe bold statement to some but if you're good enough you can make some money the difficult part is not to make some money with high sharp is to make a lot of money with sufficiently high sharp there are lots of prop trading firms that have a sharp of 10 there are strategies of pro firm that have a sharp of 30 that doesn't even make sense to talk about a sharp of 30 but if I make $50 million a year who

## [35:30]

cares the problem is to make $5 billion a year with a sharp of two it's infinitely harder and that's where the money is that's what you want to do that's what actually as a hedge fund or whatever you want to achieve you want to make the most money for your limited partners so that's actually the most correct metric how do you do this by learning how to scale from a business perspective learning how to scale scale means know how to reproduce the model

## [36:00]

and generate the same incentives for different asset classes how to build an asset class strategy is really hard but can be learned and somebody Masters it and then within an asset class you want to maximize the capacity of that asset class specifically for fundamental equities in case you didn't notice but money really messes up with your head at any level you make a lot of money probably you start sniffing Coke you

## [36:30]

lose a lot of money in a drawdown and crazy things happen like you start developing physical ticks I've seen this happen they lose their sleep it happened to me like you lose $5 million it's already terrible because of this portfolio managers sometimes are comfortable running only a certain amount of risk that's their operating characteristic also sometimes because they're humans and trade in a human manner they are not trading optimally

## [37:00]

and so their capacity is limited they cannot really grow that easily they start seeing the price being affected by their own actions in cases like this if a firm is successful typically they always have more money than what they can easily deploy you have a success curse and sometimes you know you're taking too much money and it's affecting negatively your returns and so internal Alpha capture is is the process of overlaying yet another portfolio to the

## [37:30]

core portfolios of the portfolio managers designed in in efficient way so that it allocates the right risk to the individual sources of Alphas it removes the behavioral biases in trading of the original sources of Alphas trades that optimally and deploy the additional capital and generates additional pnl for the firm so that's what's called internal Alpha capture why it's internal

## [38:00]

because and this is where it gets a little bit subjective but I think that a mandate of an internal Alpha capure Team as the term says is You Are by mandate using only your internal Alphas if you are starting commingling your internal Alphas with external signals then I think that the problem becomes a little bit more opaque and in general you should have a separation thing the separation theorem if you have external signals you're welcome to start your own low frequency systematic external Alpha

## [38:30]

capture book when you think about the ROI of your activities how does the ROI of PM coverage compared to the ROI of internal Alpha capture when you're looking at firmwide p&amp;l I'm going to be very subjective here in terms of pnl not thinking at the margin but thinking absolute terms internal Alpac capture has an incredible value it can in some cas is almost double the pnl of a

## [39:00]

fundamental business maybe tops double even if it's increasing it by 30% it's a lot it's on average is an incredible contribution and it's a very challenging problem in terms of Roi in absolute terms compared to the alternative it's huge once you get to the operating efficiency of alpha capture it becomes very hard to improve at the margin it becomes really hard to find that extra

## [39:30]

juice to make another half percent it becomes challenging there are still lots of problems the world changes all the time and whatnot at the margin once you are at the operating efficiency envelope that's becoming a difficult problem coverage has a lower Roi compared to a PM left and attended you come in you improve a little bit you tell somebody don't do this don't do obvious mistakes but the benefit of coverage is that it's

## [40:00]

an ongoing learning process there is not a maximum for coverage nobody has solved the investment problem and nobody has solved the coverage problem there is always a lot of improvement that compounds over time at this point compared to the old I think PM stock Peer who was completely oblivious to factors coverage as a whole has headed also like like another 50% in Risk adjusted performance and it will keep

## [40:30]

going for the indefinite future coverage has a very difficult to quantify Roi in terms of communicating and extending the problem for internal AF capture and whatnot now hedging hedging doesn't increase pnl in any ways but it improves the sharp ratio of the strategy by how much from I would say theoretical maybe 50% which is huge to a more achievable I know 10 20% you can consider that also

## [41:00]

Roi because if the firm thinks in terms of risk if I have a 20% higher sharp I can take more risk I reduce my Risk by 20% I scale up by 20% and I have 20% more p&amp;l so it's also very very valuable and they all come together because if I can deploy more risk then I have an alpha capture problem I need to deploy this risk in some way so it's difficult to put exactly number on it except that you know internal alac capture can really contribute a lot to the pinl of a

## [41:30]

firm but all three are important in different ways all right let's get into the meat and potatoes of factor research here we got a lot to cover but let's start with maybe a bit of a basic one here which is that it's often said that in Factor models academics use return where practitioners use characteristics I know this is something you feel strongly about why are characteristics a superior ior means of creating factors as a background for The

## [42:00]

Listener who is not Steed into Factor models or Equity I think there are lots of people who are actually derivatives people among your audience you are most likely seen the farm French 93 paper or some more recent paper that's mentioning Farm French Farm French has a very specific way of constructing a factor model that actually originat in another paper by F McBeth from

## [42:30]

1973 those papers employ time serious covariances between the stock returns and a factor proxy what CI was referring to is that instead if you open the manual of bar or axom model you will see not the covariance of the stock returns to a Factor portfolio that captures Price to

## [43:00]

Book is not the correlation between a price tobook Factor portfolio and nvidia's return it's actually the book to price value characteristic of that firm or I could use earnings to price that's another measure why is characteristics beating covariances built the F French model You could argue first of all characteristics are not hisor IAL and they can actually be by definition forward-looking I could

## [43:30]

include earning consensus in my earnings to price and in fact I you will do it characteristics are not longterm time serious Co variances that are by definition backward looking they capture more or less the point in time features of the stock it's also very intuitive I am trying to snapshot all the relevant features like in a regression problem I want to know this is the firm right now characteristics do not explicitly

## [44:00]

describe the risk of a firm in terms of risk exposure to a Time serious Factor they really meant to explain the returns of the firm right now in the cross-section based on what they look like right now there is also an academic if you want validation which is mostly initiated I think by Kent Daniel basically about 20 years ago he andau I think Daniel and tman compared Co

## [44:30]

variances versus characteristics and you can see if I have covariances and then I do characteristics afterwards in the same model do I have additional explanatory power or how about the other way around characteristics tend to be superior characteristics also tend to be easy to integrate in large Factor models there are structural problems when you have multiple covariances multiple models you a CO variance based Factor model becomes a little bit more complicated to create this proxy

## [45:00]

portfolios in general characteristics tend to perform quite well in practice and to be very flexible I want to tie back to an answer you have before to my question about factor spanning and this definition of idiosyncratic risk in your answer there you spoke both about book to price and earnings to price as possible characteristics to define a factor both of which I would say typically are characterized under the value Factor but you could also consider

## [45:30]

something like momentum where you've got 3mon momentum or you got 12-month momentum or you could look at momentum within a specific sector healthc care momentum and naively these choices are going to Define different outcomes for the factor and I'm curious in your perspective how important are those specific choices to the ultimate end result of what you're trying to get at with Factor hedging or factor models in

## [46:00]

general for Factor hedging they do matter a lot so let's look first at the Genesis of these characteris where are they coming from and I would say that commercial vendors include those because they get published they appear in some paper and the way they are appearing in a paper and they're Justified there is because each individual characteristic is tested in isolation against a standard model model which is the Pharm French model typically only as a pricing

## [46:30]

anomaly in the sense that this Factor explains some additional excess return in Access of the market book to price it's in the original Farm French three Factor model but then you can say oh I have also earning to price I have earnings variation I have profitability and there are all different anomaly so one will be called value another one will be called profitability another one will be called quality and so on now

## [47:00]

problems first of all the way that they come about it's a little bit suspicious because it's a little bit like adding one variable at the time to a three variable regression problem but never looking at the presence of all these variables at the same time in a model and because this is the way academics publish paper and get tenure probably but this is one problem so when you put them together they end up very often explaining each other there is a level of redundancy and then sometimes You

## [47:30]

observe that the characteristics themselves at any given point in time across the stocks tend to be correlated so that's called a collinearity problem if you remember your linear regression when you have two colinear predictors you the outcome of your regression becomes unstable because the error around the parameters of your regression becomes inflated as a function of the collinearity of these characteristics and when it

## [48:00]

becomes inflated in finance the inflation happens on the error estimates of the factors themselves and this error propagates into the Purity or the lack of idiosyncratic risk into this Factor portfolios so I would say that the choice of factors is important it's important for hedging specifically also because you start having to hedge to factors that are really very noisy in a

## [48:30]

sense and there is a perverse incentive by vendors to add factors to models all the time or to come with a current fashion like at some point bar introduced some Alpha factors I want to Pine on the specific choices but definitely if the vendors came up with a 10 Factor model and that's it that would be probably commercially suicidal and this is one of the reasons why QR teams spend a lot of time developing custom

## [49:00]

Factor models because they are tailored to the needs of their firm and because in a sense they're more intellectually rigorous one of the words that comes up all the time when talking about Factor research is this phrase orthogonalization and that comes up especially among practitioners what is it why is it so important why is it relevant to fundamental PMS who are looking at their portfolio through this Factor lens this answer requires a

## [49:30]

little bit of remembering of basic regression aside from that I think that a lot of your listeners who are interested in Quant investing or interested in data science probably in their Library they have the elements of statistical learning by prman HTI and tib shirani which is a very nice book it's kind of old but it's still very nice and there is a beautiful section there which I recommend which is

## [50:00]

multivariate regression as a sequence of univariate regressions in a nutshell you could do a multivaried regression in one shot or imagine that you have a technology or a solver that does one Univar regression at a time so what you can do is I regress my y variable against one predictor then I take the residual so the error from the this first regression then I have a second predictor and what I do is

## [50:30]

counterintuitively I regress the second predictor against the first predictor and I take the residual of this regression so I do really two regressions y variables versus first predictor and then second predictor against first predictor and then second step is I do regress the residual from Y versus first predictor against the residual of second predictor versus first predictor basically now you have two residuals that you regress one

## [51:00]

against the other regressing the second predictor against the first predictor has the intuition that I take that part of the second predictor that I cannot explain by the first predictor that's called orthogonalization it has many beautiful properties among them is the fact I do not need to reestimate the coefficient of the first predictor I can add the second predictor and the third predictor and so on and each one of them is

## [51:30]

basically adding what I can't explain from the first predictor to the regression so that's why it's called orthogonalization and what it does is helping you understand what is the contribution to returns from any additional variable that I have introduced and that's nice and terrible at the same time it's nice because I don't have to reestimate a factor model for example and it's telling me what what I really can understand in addition adding a new variable it's terrible

## [52:00]

because you will find often that if I orthogonalize a lot of things that seemed to have value don't have actually value in terms of factors they are not good factors is that a bad thing yes and no you cannot add those variables as factors but maybe they still have some predicted value in terms of being themes or maybe they are very very predictive at some points in time and so on but this is what orthogonalization is it's

## [52:30]

basically trying to understand estimate the additional prediction value of a variable against the test bed of existing factors it's an intellectual process really many people who typically are not in the professional realm don't do it because they do not have access to a factor model you've been in the field of factor research for quite some time time you're currently polishing your newest book which covers Factor research

## [53:00]

quite extensively I saw recently on Twitter you were doing a large literature review of factor research what strongly held views do you have about Factor construction and maybe Factor models in general that you don't think would necessarily be shared by your peers I will reiterate a couple of things that I mentioned before but it's worth repeating so the first is fact models are a solved problem that's boring I have heard this from very

## [53:30]

senior people I have heard this from people I interviewed for jobs how difficult could it be to make a factor model you have your inputs you do the cross-section regression you do your Factor returns you do exponentially with a moving average typically when I hear this I think that the person that I'm interviewing doesn't know what they don't know actually it's a very dangerous thing to have just a little knowledge we really don't know what a good Factor model should be there are

## [54:00]

challenges that are coming from incentives for vendors history because once you have established a factor model is very difficult to recant or to change dramatically it's a very technical problem so it's a deep problem it's not like oh you do a PCA or something it's far from being a solved problem and I would also say it's not a problem that you can ignore you cannot say well let's throw deep learning at it it's conceptually needed and it's difficult so there is

## [54:30]

still a lot of work to do another common wisdom is more factors are always better this is interesting because in a way you could argue more factors could be better so there are some papers that say you could actually have infinite factors but if you want to do factors for risk management and portfolio construction you do have actually a physical limit in the number of factors you could have infinite predictors that's great to capture anomalies but I don't think that

## [55:00]

realistically you can have infinite predictors of risk there is a lot of talk about crowding crowding is one of really the two major sources of risk for hedge funds I mean you have Market risk you hch to this but then there is crowding which is basically the overlapping having everybody the same ideas and everybody being forced to liquidate your book at the same time sometimes called liquidity spirals crowding is typically added as a factor

## [55:30]

in Factor models which is okay I'm not saying that it's the wrong thing to do but crowding is not a factor why it's not a factor because really it's an endogenous event it's not coming from the outside it's not something that repeats day after day crowding is a little bit like momentum which is also probably a very anomalous factor in the sense that it's like a dynamical system is generated by agents clearly interacting with each other having consensus and there is a mematic process

## [56:00]

where we copy each other and we bet on the same stocks and we self-create our success and then we also self-create our destraction and how this process comes to be it's complicated it's another open problem but you cannot just say I'm adding a crowding factor which is going to make money most of the time and then once in a while I am losing a lot of money that's not that useful as a factor is not that insightful as a factor either Factor modeling is still a wide

## [56:30]

open field more factors are better crowding is just a factor that you added to a factor model so I remember certain listeners are going to remember this forum but there was a forum called nuclear finance that was very prevalent back in 2000 maybe 2006 or 2011 it was sort of in its Heyday and I remember reading a theory there where someone posited that the adoption of factor models across firm firms like Citadel and Millennium and HRT by adopting all the same factor model everyone adopting

## [57:00]

the B model for example was leading to these crowding effects and over time I've heard that same thing mentioned but with other things added in such as you now have a consolidation of capital towards these major firms and that there's fewer smaller firms that are able to operate anymore they can't compete so you get a consolidation of capital into these fewer firms using po similar Factor models and then you get some IP crossover as people move from

## [57:30]

Millennium to Citadel and so that actually leads to increased convergence of the factor model IP all of this leading to an increased risk of crowding and Quant Quakes like events going forward is it just a boogeyman what are your thoughts there let's split the question or the statements in your brother question so I read this as multiple questions so the first is is there some crowding in the space first of all to some extent this can be

## [58:00]

Quantified because you can look at the crowding characteristic maybe over time actually I'm not sure that you would see this necessarily in the crowding characteristic however it's like obscenity you feel it when you see it there is a sense of being in a crowded space but the answer to this question is in my view yes some spaces are becoming more crowded I'll try try to justify this later there's a second question the second question is but everybody is

## [58:30]

doing for example the same thing with Factor models and this is generating crowding to this I have a strong view that it's BS it's the kind of common wisdom that people repeat mindlessly without thinking too carefully about the statement if you do a relatively simple model of how having exact the same factor model for every participant could

## [59:00]

generate crowding in Alphas you will come to nothing there is absolutely nothing it can actually generate dispersion across Alphas but in general I can show at some point that that's not generating crowding is not concentrating the vector of Alphas across participants not strongly held view not true that everybody managing risk the same way to the same factor models is generating crowding is there a potential argument that even though it doesn't necessarily create crowding in the alphas it can

## [59:30]

create crowding in the hedging of those betas I don't think so but I can tell you and that's actually beautiful that if you looked a few years ago and you looked at the factor models typically used to be published with the new fundamental characteristics they used to be published the first day of the month then typically they get validated it takes another one or two days and then they get into production at hedge funds and then you have updated loadings so

## [60:00]

you have updated exposures and you are outside of your bound and you need to hedge let's say on the third or fourth day of the month hedging happened had to happen because the model generated these breaches and sometimes you could see that certain factors had large movements at the beginning of the month these were the books that effect has disappeared because the factor models the risk

## [60:30]

models are updated more frequently and also the way the Hedge books are traded nowadays it's a little bit more sophisticated you don't hedge once a month in the good old days people were hedging once a month not happening I don't think it's really strictly speaking was crowding but in a sense yes it was caused by the factor models I would say yeah partially yes we go back to the alphas right now it's not the mod however I think there is more crowding and the reason though I think it's

## [61:00]

different and it's like an empirical reason just look around the hedging industry has Consolidated in terms of number of firms it's kind of the same AUM concentration in terms of size not the same at all there was this lch study that showed that 38% of the p&amp;l in the past three years in hedge funds was generated by three Firs firms 38% Citadel Millennium and the isaw Inception of the hedge fund industry to

## [61:30]

date the top 20 firms have generated 19% of the total pnl generated in the industry ever so this tells you how concentrated the industry is and it's getting more concentrated and then on the opposite side like on the supply side you have two more effects one is the growth of passive which ranges from the low teens to more like 40% it's

## [62:00]

crazy 40% of AUM is passive in the good old days in 87 there is a paper by Jeremy Stein that says 48% of flow was retail nowadays used to be 10 now it's maybe 15 it's a shadow of its former cell passive used to be zero it's almost 40% so now you have a very small pool of capital where a very small number of players invests and then what is the

## [62:30]

last leg of this tool after 2008 the regular supply of fundamental investors that was coming from the sales side basically dried up because prop trading and asset management was reduced the balance sheet of banks was reduced now you have an Unholy turnover inside the industry of Pian CS that go from one platform to the other to another hedge fund and so they all know each other and

## [63:00]

they talk to each other and this generates a lot of consensus across firms so this is my purely anecdotal explanation of why you do see crowding you do see more consensus you do see crowding as a factor behaving in more violent ways and sometimes it's great it's great when everybody has the same ideas in a growing sector you buy up each other's position this is more and more resembling a little bit of a game

## [63:30]

of musical chairs sometimes one of the areas we haven't touched upon yet in this conversation is portfolio construction and in academic research and even in some practitioner implementations there's this default to naively sorting on Alpha signals is this an area where QR can help portfolio managers create more risk efficient port folios through something like optimization one way to construct a

## [64:00]

portfolio and there's nothing too wrong with it it's perfectly understandable is I have a characteristic in mind I sort the stocks according to this characteristic let's say for example that I do a text analysis of all the utterances of presidential candidates and I can get an idea from their programs platforms and whatnot of what sectors they are favor Ing and what sectors they are instead wanting to regulate in the future before the

## [64:30]

election I am say a salside firm a bank I will produce a portfolio with long the top 50 firms that Trump favors and short the bottom 50 and I do the same for Harris okay so I have created my portfolios from sorts and then you can say well as a bank guess what I can also help you trade those so we are all happy under understandable is this a good way of producing a Trump versus Harris

## [65:00]

portfolio I would say no and why it isn't because of a number of things first of all you're only using a subset of the universe you can have a measure that is Cardinal measure so it goes from continuously from minus one to one why restrict yourself to let's say 40% of the universe why de cutomize your data one of the common wisdom in statistics is do not de cutomize data if you can help it the second thing that's wrong

## [65:30]

with this is that you are giving me a very dirty portfolio this portfolio will have momentum exposures you know it will have value exposures Factor exposure so I'd like to purify this portfolio by using a factor model the third objection is that the portfolio is sort of insensitive to the risk of the firm if I am on the long side and I'm in investing in let's say Nvidia and IBM they have

## [66:00]

massively different risk characteristics within them the same it's a crime against humanity there are many things that portfolios from sorts do wrong and that's one of the things where a thoughtful QR and portfolio construction process can help another area of portfolio construction that to me is still an unsettled debate is the question of how to combine Alpha signals I there were a lot of Papers written about this in like 2015

## [66:30]

2016 with the big question of is it better to mix Alpha signals in a portfolio or integrate the signals together to come up with a single unified signal from which to then optimize your portfolio so a mixed approach basically builds a portfolio for each Alpha signal and then combines those portfolios and then an integrated approach combines the alpha scores together ious where you come down in that debate I have a Reddit AMA and

## [67:00]

somebody asked the same question it's such a beautiful and deep question that I cannot do it justice so what I would like to do instead of answering the question I'm going to restate the question and add a little bit of minimal contribution like I can give but the reality is it's better to understand for people how important this question is than to have gapy stake on it you can formulate these questions in multiple ways so one is I think what you're asking originally which is let's say I have 20 portfolio managers in healthc

## [67:30]

care I mean that's an aberration they have 20 sets of Alphas for the same universe they're trading their portfolios and I could say well I am the hedge fund manager I don't care give me the portfolios and I'm going to let's say multiply them by two and there is my internal Alpha cure book I'm just going to replicate them give me your positions I don't care how you think I'm going to go that way an alternative view is no give me your alphas and then I'm going

## [68:00]

to do some magic on the alphas and then I am going to create a portfolio based on these alas what's the right thing to do I can tell you that under some toy High idealized conditions that everybody is a mean variance Optimizer both the hedge fund and the individual portfolio managers some additional conditions I have actually a section in my upcoming book on this you can actually show that the portfolios are going to be exactly the same which is kind of reassuring

## [68:30]

because as a matter of fact the idea of combining portfolios instead of signals is very common because it's much easier it's much more commercial practical and this is telling you it's validating you're doing the right thing if you did all magic on Alphas you wouldn't get better in practice though it's a toy model and in practice I think it's safe to say that if you get the Alphas and then at the very least you trade them efficiently you cannot do worse than

## [69:00]

just taking the portfolios it's massively more complex the real question is how big is the gap how much better can I do and this is really an empirical question there is no theorem that will help you just have to do it and trial and error and so on that's why internal Alpha capture is such a difficult problem that's one question let's abstracted a little bit I have Alphas okay from 20 portfolio managers and now these Alpha are real Alphas you know somebody's trading 20 times a year and somebody's

## [69:30]

trading five times a year these are not the same alphas and they have different information coefficient one is from a great PM one different breath they have different characteristics imagine that I just want to combine Alphas that I think have a high predicted power one day out with some Alphas that have a great PR to power one month out how do I combine this into a single Alpha should I do it or not the problem of alpha combination

## [70:00]

at the same Horizon and across multiple Horizons is really really important because then it affects your portfolio in the absence of transaction costs who cares when you actually pay a price then you want to really have the right forward curve for your Alphas there is a firm called Jacobs Levy and they have this old paper the love one alpha they basically integrate all their thesis into one alpha per asset I think it

## [70:30]

sense the reason that that should be the right thing to do it's a very difficult problem it's a very interesting problem I couldn't find a lot of literature I know people who combine things in very naive ways and we don't know whether it's the right way or the wrong way how much can we monetize if we did it the right way all I know is that when I was doing research on this problem back in the mid 2010s you had very high intellect people on both sides of the debate so there is another paper In fairness there is a paper by some

## [71:00]

Goldman Sachs people from 2018 and they show that signals is better but why do they show that signal is better because they do portfolios from sorts if you do portfolios from sorts all bets are off but that's not the way you want to do it in the first place and they had long only portfolios yeah I think I sent you a quick research note I had written where if you do portfolios from sorts you actually end up with different concentrations if your selecting the same number of stocks and so there's a lot of complications to this question and it's a fascinating question on this

## [71:30]

idea of creating this forward curve of Alphas it brings to mind for me this idea of single period optimization versus designing a portfolio with multi-period optimization and there's a lot of research papers around multi period optimization I tend to find when talking to practitioners we all just sort of end up defaulting to single period optimization from your perspective do you think multi- period is just sort of this interesting research curiosity or do you think it's

## [72:00]

something that folks can actually use in practice I think as the conversation goes on I kind of lower my diplomatic barriers and I get more and more undiplomatic more openly opinionated let's summarize the problem how funds have a term structure number one trading is history depending I could trade a little bit today and tomorrow and so on I could trade all in one shot and in general my trading today affects my decisions tomorrow so intuitively there

## [72:30]

is a multi- period aspect optimization there are many papers on multi- period optimization published and here is where I get opinionated I think that because these papers are written by academics who have never worked in the industry they are really solving for the wrong problem I don't find these papers usually very useful there are some better approximations of the approach but in the vast majority for example they will optimize for a terminal state so it's more of an

## [73:00]

execution Problem by a salside firm but again it's even too idealized for that so forget the academic literature because there is a big disconnect with practice in practice there are wildly successful systematic not even discretionary widely successful systematic teams that do single period optimization ation and if multi period optimization is such a good thing to do

## [73:30]

then I'd like to explain how come these really good people are leaving money on the table there are also some teams that do multiperiod optimization the interesting thing is that there are successful teams that don't do it the one thing I'd like to kind of Advance a little bit in my upcoming book is that there are sufficiently interesting cases where you can show that doing multi- period optimization is well approximated

## [74:00]

by doing single period optimization you basically change your parameters in your single period you tune your parameters and you're solving essentially a multi period optimization not unlike when you estimate the state in a linear system with say calman filter you don't need to solve a super complicated problem you take essentially a moving average or a with average of your previous state and your current observations In The Same Spirit if not the same math you could be

## [74:30]

doing the right thing by doing single period optimization but not always the term structure of your Alphas is really weird which can be I have an event I have earnings in the future and so I trade for earnings yes sure if I am trading earnings in the future or if I'm trading index rebalancing in the future I have other problems to be concerned with execution is one of many problems and probably not the biggest problem so

## [75:00]

my view in summary is right now is that multi periodization is obviously the right thing to do it's also possible that in practice most scenarios boil down to solving a single period optimization you'll be fine that way part of the conversation here that's kind a little bit unspoken is that we're predominantly talking about equities when we talk about factors typically it's talking about equities curious as to your thoughts do you think these models techniques views everything we've

## [75:30]

talked about in the Quant research role portfolio manager coverage all that stuff extends to other asset classes or is this something that is unique to equities I do believe that it has good applications outside of equities not only believe I know that it does there are successful strategies outside of equities that employ Factor models I would add a couple of things the first one is elderly wisdom maybe but you know sometimes you know that

## [76:00]

some things that you do are wrong but you do them anyway if I do a factor model on bonds clearly it's the wrong thing to do and if I do an un Holly panel of bonds Futures and maybe credit bonds and swaps the thing should be on paper really not the thing you want to do but why do you do it anyway even if you know that the returns are not stationary you do that because you need a measure of risk and across asset

## [76:30]

classes the only thing that you can share is returns and so you do a factor model and guess what it's okay for risk purposes it can be okay the more principal way to do this is if you have a specific asset class for example bonds you don't want to do Factor models necessarily on the bond returns you want to map your asset class into a space where the parameters can be modeled essentially as a linear model as a factor model so I basically want to

## [77:00]

model the Dynamics of the yield curve now I don't think that any s person models the volatility surface parameters as a factor model but in principle if you wanted you could do something like that map the problem into a proper space if fundamentally do a linear model or a generalized linear model get your predictions and map it back that would be a more principled approach that's not what I've done in the past because I am

## [77:30]

a slob I'm lazy or whatever like you but I do get emails from people saying you know what you're doing gives me a lot of ideas but I don't know if their ideas are of a mathematical nature or maybe are of a sexual nature I doubt it's the lad but I don't inquire further let's put it this way concepts of factor models go back 50 plus years now these aren't

## [78:00]

really new ideas where do you think the fertile ground is for research going forward where should people be spending their time there is the obvious answer which is that we have this transformative Technologies infrastructure technology and sometimes mathematical Technologies in the form of Universal approximators the technology is not deep learning the technology is

## [78:30]

overparameterized large scale models that can run on in the future will be a million gpus or something like that right now stateof the-art is a few tens of thousands we are porting an old technology I mean really Cuda is not designed for this once we can scale this so that it can carry the energy load and the number load we don't know exactly what this will do right but the technology is

## [79:00]

being put in place it would be criminal not to try to use it to identify better Factor models for risk and for returns how the jury is out you could create a small number of factors but with 10 billion predictors 10 billion characteristics why not well actually there is a why not reason which is with the exception of high frequency unfortunately we live in a data poor environment that's another

## [79:30]

challenge but the technology is there and there is I think a lot of white space to explore the other area that's so interesting is and people talk about it since also 50 years ago and it has not delivered on its promises is in general agent based or trying to have a micr structural model of how investors play against each other because understanding even to a very

## [80:00]

broad level very rough level how these things happen will help us understand crowding so this is important for investing I would say is also important for Regulators there are Papers written by academics that unfortunately are not very good because I think academics don't pay enough attention to reality sometimes in general agent based modeling crowding it's a vastly underexplored field and by the way talking about

## [80:30]

technologies that are old neural networks are older than Factor models they have gone through two cycles of hype but the reality is it's not even 2006 to presents I mean it's really the past 10ish year for a very old techn I mean in principle in 1946 Mula and and pits had all our data and all our Technologies maybe they would have done something like this already 70 years ago so old stuff is not

## [81:00]

bad on the idea of old stuff is not bad versus new stuff your new book is basically glorified linear regression and in many ways the world is moving and being revolutionized by nonlinear models so maybe you can talk to me a little bit about that your view on machine learning and nonlinear model model versus standard old school linear regression and with the slight enhancements of course regularization and all that stuff

## [81:30]

in the spirit of I'm getting more and more opinionated and maybe a little snarky but as a euristic for the readers out there if you see a book titled technology X in language y applied to field Z don't buy that book A book that starts from a technology and tries to map it to a real problem is almost by definition probabilistically doomed to failure you don't say oh I have machine

## [82:00]

learning and now I'm applying it to finance you don't write a book about python in finance or whatever it will get old very quickly so in this spirit I will make the statement that techniques and theory in general are the easy part they are cheap theory is cheap Tech technology in the broad sense is cheap reinforcement learning is cheap everybody can read a book on

## [82:30]

reinforcement learning and rol it superficially for finance that's now how you create progress in a field ideally I wanted to write a book that used only 50y old plus math to some extent yes but I'm also not because I'm using rademaker complexity which is a machine learning concept 20 year old in machine learning but it's really 40 years old in function analysis so I do actually use a little

## [83:00]

bit of advanced tools but if I could it's great that you do stuff that is 100 years old because it's a sort of Lindy principle you know that this stuff will be more or less valid for the next 100 years if something that you do doesn't pan out in terms of anomalies in a generalized linear model I I think it's very very unlikely that it will work out in a super complex nonlinear model the

## [83:30]

super complex nonlinear model is going to give you the five to 10 year additional yield but if you don't know how to do things right using linear regression or dynamic Factor models which are an extension of that to finance I think that's the problem so I find that my direct experience is when I talk to candidates they have an inkling of how to use caras which is basically an interface to tensor flow or the

## [84:00]

latest fashionable content but they don't really know what's the meaning of linear regression they don't know what's the protocol to testing a model I wrote this book really for them not for the person who has a PhD from MIT and does deep learning for a living I think that would be useful for them as well but the philosophy of the book is it's important to think about simple things deeply that's the philosophy of the book I

## [84:30]

believe that there is a lot of depth behind the surface even for the simplest problem and the simplest model you might have just given me the name of the podcast thinking about simple things deeply I will be delighted maybe it's not catchy enough yeah it's a little bit too long as we come towards the end here I've got some sweep up questions we didn't talk a ton about what a head of risk role is and what it looks like but one of my personal favorite books that I love to go revisit is red-blooded Risk by Aaron

## [85:00]

Brown and he argued that an effective risk manager shouldn't just tap the PM on the shoulder when they've taken too much risk but they should also be responsible for encouraging a PM to take more risk when necessary trying to strike that right balance of risk what do you think an effective head of risk role really looks like I did mention before that a good risk manager is a person who thinks rationally about

## [85:30]

investment not at the single security level but at the firm level so in a sense a good risk manager helps allocate risk for example to different businesses in this perod a risk manager has real influence if she or he is an effective risk manager on the owner of the firm first sometimes there are lower bounds on the volatility that individual businesses have to deploy and the risk manager

## [86:00]

basically tells or decides you have to run between $50 million of annual VA and $70 million of annual VA so sometimes when people hit on the bottom the risk manager will encourage the portfolio manager to deploy more but I would say even at the deeper level sometimes there are some trade or some businesses that the partners of the firm don't want to deploy risk can

## [86:30]

and sometimes the risk manager has to advocate for these businesses to deploy more risk to take the risk it did happen to me I think it happens to everybody who is I think doing their jobs it's very very important it's not only saying no it's also saying do more of this why because I have some empirical evidence that this is the right thing to do at this time or we can afford to do that this is what I think a good risk manager

## [87:00]

does too not every portfolio manager is necessarily blessed with a full QR support team what would be your advice to fundamental PMS or maybe even individual traders who are operating outside of that support structure for integrating some of these Concepts into their day-to-day process sometimes occasional readers of my book or my Twitter feed tend to conflate or confuse

## [87:30]

quantitative research with quantitative coverage and they're not the same thing so it's the same difference that's between the Blue Book Advanced portfolio management which is for fundamental managers and the book that I'm writing right now which is for quantitative researchers I think that you can do a lot of quantitative research to support very very simple rules your operating system is doing a lot of complicated

## [88:00]

stuff under the surface do you know how what's the architecture of your operating system is it monolitic micr kernal you don't you just know how to use the windows interface you can do excellent excellent factor-based risk management and portfolio construction with Excel with some product and a few other functions you can can use a few well motivated Uris sixs you don't need necessarily a QR person to be 80 85%

## [88:30]

effective I am absolutely convinced of this and in fact if I have a little bit of a regret is my first book is 200 Page long I think I could fit the content and even better in 100 page nobody will ever publish it so maybe it's got to be a free electronic book it can be done fundamental managers should not be discouraged you can be a fantastic stock Pier you can even have 20 stocks in your

## [89:00]

portfolio and you can still make good use of simple rules about diversification Factor exposures and so on I know this for a fact so as we come to the close of this episode here I want to ask you the same question that I'm asking all of my guests this season with the caveat that I don't want the answer to be about your book and the question is what are you obsessed with today and I know that you're obsessed with

## [89:30]

finishing your book but maybe outside of the world of Finance are there things you're reading or studying or listening to or shows you're watching or things that you're doing that you are just absolutely obsessed with specifically right now I am watching a lot of all the movies I do love watching movies HBO in particular Max has a good subset of the Criterion Collection I recommend commend everybody to watch Rome watch the entire kosava set of movies on HBO they're just

## [90:00]

amazing the latest movie I watched with my sons was I saw the TV glow which is a bad movie but very good we talked about this forever I read a lot of literature I read the same poets over and over so if I could recommend one poet to quants because typically resonates well with them is witha jorka she's a Nobel price winner but she in particular has a way of writing that person with a quantitative background will appreciate

## [90:30]

so I do read a lot I have a couple of motorcycles that's my luxury I do want to say I find that ironic for aead of risk given the stats and probabilities yeah many people notice that but actually you know it's the same thing when I interviewed at hftt not that I was a motorcyclist I didn't know that but it was a plus that I had been a portfolio manager it's important to take risks in order to manage risks you could say this is cognitive behavioral therapy

## [91:00]

you need to take risk and be outside of your comfort zone all the time motorcycling but I have many other things I collect pocket knives and Fountain pants we could have a full episode on pocket knives well maybe that's what we'll do the next two hours about it's a very specific H Gaby this has been a real treat I am glad we're able to make this happen while you on Garden leave I do hope you will at least be allowed to continue to tweet and

## [91:30]

share some of your insights and thoughts as you exit Garden Le but I really appreciate this opportunity and you taking the time this was a lot of fun and it's one item off my bucket list thank you
