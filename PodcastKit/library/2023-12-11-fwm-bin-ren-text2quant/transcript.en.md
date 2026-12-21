# Flirting with Models S7E2 — Bin Ren: text2quant
**Source**: https://www.youtube.com/watch?v=_On7A7-xoyU
**Speakers**: Corey Hoffstein × Bin Ren
**Caption source**: YouTube auto-captions (no manual subtitles)
**Last timestamp**: 1:16:15

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content.

---

## [0:00]

all right Ben you ready ready all right three two one Let's Jam hello and welcome everyone I'm Corey hoffstein and this is flirting with models the podcast that pulls back the curtain to discover the human factor behind the quantitative [Music] strategy Cory hoffstein is the co-founder and chief investment officer of new found research due to Industry regulations he will not discuss any of Newfound research's on this podcast all

## [0:30]

opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of new found research this podcast is for informational purposes only and should not be relied upon as a basis for investment decisions clients of Newfound research May maintain positions and securities discussed in this podcast for more information visit think newf found.com [Music] in this episode I speak with bin Ren founder of Sig Tech a financial technology platform providing quantitative researchers with access to

## [1:00]

a state-of-the-art analysis engine this conversation is really broken into two parts in the first half we discuss Bin's views on designing and developing a state-of-the-art back testing engine this includes Concepts around monolithic versus modular design how tightly coupled the engine and data should be and the Blurred Line Between where a strategy definition ends and the back testing engine begins in the second half of the conversation we discussed the significant pivot Sig Tech has under on

## [1:30]

this year to incorporate large language models into his process or perhaps more accurately allow large language models to be a client to its data and services here bin shares his thoughts on both the technical ramifications of integrating with llms as well as his philosophical views as to how the role of a Quant researcher will change over time as AI becomes more prevalent I hope you enjoy my conversation with bin [Music] Ren B Ren thank you for joining me today

## [2:00]

on this episode this will likely go down as one of the more unique episodes I've done I am really excited to dive in to the world of AI I know I've done a bunch of episodes on machine learning before but this is probably the first that I can really say is more AI focus and maybe we'll get into a little bit of the difference between machine learning and AI but really excited to have you here I know you're on The Cutting Edge of what's been going on this year

## [2:30]

with things like chat GPT and large language models and I'm really excited to learn about how you are introducing them into your business so thank you for joining me Cory it's such a pleasure to join you today so I really want to start with your background you actually have a somewhat non-traditional background for entering into the systematic investment space you started your career in the world of cloud computing now today cloud computing is you I quitous every Quant

## [3:00]

developer probably touches it in some capacity but you were actually one of the earliest developers on the Zen virtualization technology and you were an early engineer for Amazon's AWS platform back in 2004 and 2005 and I just wanted to get a sense from you just for history's sake what was it like in those early days of building what we now call the cloud it's it's kind of interesting to think that it's almost 20 years ago actually exactly 20 years ago

## [3:30]

so in October 2003 I started as a PhD student in computer science at Cambridge University in New England I was a member of the research group that built and designed the Zen virtual machine monitor the cloud computing at the time I don't think at the time people even had the right name for it I don't think we even had the phrase Cloud 2003 was a very chaotic period because what happened is

## [4:00]

the intel was the biggest semiconductor manufacturer in the world at the time and they have been riding this wave of moral law for decades but they finally hit a ceiling in terms of single core CPU performance and as a result for them to continue to train out CPUs that's doubled performance every 18 months they really didn't have a choice but to go down the path of intr producing more CPU

## [4:30]

calls on the same chip so 2003 was like the water shed moment when they started to introduce dual core qut core and later on E core 16 core CPUs to the market so that was like the backdrop of the industry the semiconductor industry at the time now what that meant was that we suddenly have this supply of a new kind of CPUs and they were looking for a killer application one natural way to

## [5:00]

utilize this new computing power was to run so-called multiprocessing or multi-threading applications but the issue with that was that it's very difficult to write multi-processing and multi-threading applications it's not a simple switch almost all the programmers are very used to and they are trained to write single thread single process applications I would say it's still the same

## [5:30]

situation even like 20 years later today so that really didn't quite work so they were looking for killer applications and someone said maybe instead of forcing developers to change the way they work we can divide the multi we have today and chop them up into multiple single call virtual machines and then we can run kind of four environments on the same physical environment and that's how

## [6:00]

essentially the cloud was invented so that piece of software that was responsible for slicing up physical resources like CPU and memory and hard drives and then encapsulate each slice in a very secure and isolated environment and then present it as if it's just like a real physical Computing environment to the developers was the virtual machine hyper visor at the time

## [6:30]

there was only one company offering something like this it was VMware it was very expensive and it's very slow so my research group was building something called Zan and we took a drastically different approach and turned out to be 100 times faster and it was open source so we put the entire source code on git and funny enough the git was created by lus to us in 20 5 the creative Linux so

## [7:00]

it's also in the same period let me just digress a bit to talk about like why he Lally took like one year off from Linux kernel to build git the git was a more decentralized version control system because the ecosystem Linux was growing at such a brick neck Pace that there are just too many developers around the world all trying to contribute to the Linux kernal source code so lus realized the both was the Version Control System they were

## [7:30]

using so he actually had to build a more decentralized version of the Version Control from scratch and that was called git and git then Le to GitHub in 2008 so we put our source code in git and made it easily approachable and usable by pretty much everybody in the world and I remember that was the first external developer who found our repository of source code started to use it and Report some errors was someone from a

## [8:00]

developers team from Amazon based in Cape Town so we were in the same time zone and that team at the time obviously we didn't know that would move into the AWS the cloud computing business at Amazon but that team was one of the earliest if not the earliest external contributor to the Z project so years later I think five six years later they launched AWS in 2007 or8 and the entire AWS Cloud environment was based on the

## [8:30]

multicore CPUs by Intel and the Zen virtual machine hypervisor that was really fun time I hope you at least got some Amazon stock out of it for all your contribution I'll say on behalf of all quants thank you because I know cloud computing revolutionized the way in which data analysis was performed It's Been instrumental in so much of the work that I know we do and as well as quants everywhere so hugely impactful on the industry and and I'm sure we could spend just a full we're going into the tech

## [9:00]

side my background being computer science I absolutely love this stuff but I want to keep this episode on track because I want to make sure we get to the really juicy stuff that's happening today and not just talk about the past so I'm I'm gonna jump forward a decade just to keep this process going just to keep the conversation going to your time at brevan Howard where you helped build the systematic Investment Group and the question I have for you here is that Brevin Howard is well known as a macro hedge fund a discretionary macro hedge

## [9:30]

fund in many ways and I'm curious as to what sort of lessons you learned trying to run a systematic trading team inside of that macro process I started my career as a equity Exotics Trader so my initial background was in Fairly exotic fairly complicated derivatives and I started to do a lot of multi-asset you know structuring and derivatives and then and systematic strategies so at

## [10:00]

brev there are multiple lessons I've learned which has a huge impact on both me as a person and my career the first thing I want to talk about is you know a discretionary micro hedge fund is extremely derivatives heavy right so I think the bread and butter of micro hedge fund is you have these Traders coming up with ideas and then the secret Source I would say is mostly about how to structure and sizen the trade for

## [10:30]

people from a more traditional or pure systematic trading background we tend to see our job as more of a prediction problem we think about financial assets and we think that the financial assets if the market is efficient most of the time then the financial assets are fairly priced which means the returns are more like a random walk therefore we seems to impose ourselves a prediction

## [11:00]

problem with the Benchmark of trying to beat the market in terms of predicting tomorrow when a certain asset going to go up or down and trying to do better than just 50/50 now in the environment of a discretion micro fund it made me realize actually one of the implicit assumptions we had when we thought about this beating 50/50 prediction problem was like actually we were assuming the assets is linear and the assets were offering a linear payoff like futures or

## [11:30]

ETFs or single stocks they have very little if any convexity whereas in the derivatives world when payoffs is highly un linear then 50/50 is not really the right Benchmark because you could be betting on something that only become in the money like 20% of the time but the payoff could be five six seven eight times so it's really the pay off and prediction become two sides of the coin and so we realize depending on how we frame the problem sometime it's easier

## [12:00]

to crack it as a prediction problem but sometime it's easier to just assume when're not knowing better in terms of probability but we may can do something better in terms of finding the right trade structure or there's some instrument temporally mispriced and think of that way so I think the first lesson was those two angles just simply gave us like a a second problem space for us to think about what we worked out the second lesson I learned during my time there is that BR Howard was a

## [12:30]

discretionary microedge fund so they didn't actually have any Legacy technology stack or Tech de devoted to systematic trading so the entire project turned out to be a green field project that allowed my team to adopt what we saw at the time the most relevant the most advanced and state of art Technologies and libraries such as the python panders such as the different

## [13:00]

system designs and we certainly design a system with a view about running it in the cloud etcc so that I felt was a big blessing because most of the systematic fund going back decades and they have years of tech debt and I personally think in a financial institution the technology development tends to be a means to the end and it always simp act as a tool to the front office

## [13:30]

whether it's Trader or portfolio managers and because the in-house technology is not a product offered to the entire market so there's no competitive pressure on the technology team or the technology designs to be very competitive as long as it works it's okay so being able to do a massive Greenfield project from scratch in BR Howard had a massive benefits the other one I learned at BR

## [14:00]

Howard is what I would say brutal intellectual honesty because for discretionary Traders they have this culture because every bet they make the payoff in the end combines the skills with the luck so it's very important for the Traders and the Risk Managers to understand why they make money they try to explain their profits and losses so that they know when they getting lucky or unlucky or the trade simply doesn't

## [14:30]

work I think for systematic trading sometimes we can be a bit too data driven too data focused and sometime we even build models that we don't really fully understand or can interpret ourselves this discussion is not new and can even get a bit philosophical but at Bren it was quite important that for every single strategy rebuild we had to

## [15:00]

have some proper explanation and confidence in why this thing works and what assumptions it works and so that we know when it seemingly stops working is it because luck or just because some fundamental assumptions are no longer valid I think that was quite important I would say those are the three top lessons I've learned during my time under brother now you initially spun out your firm Sig Tech with what you've described to me as a quote

## [15:30]

state-of-the-art back testing engine you talked a little bit about having the opportunity to build something from scratch internally at brevan and this is what you eventually lifted out I'm curious in your opinion what does that quote state-of-the-art back testing engine actually look like today h I think even today there's no clear and standard definition of what a back test engine is I think many people think it's

## [16:00]

a quite simple thing which is just like buying and selling our weights and returns and you do the linear algebra you get results so it makes sense that there's no standard definition for it because there's no off the shelf back test engine there's no industry standard you can't just buy something and plug into your system everything is bespoke so when I talk about our back test engine I think there are certain Fe features and design choices we made very

## [16:30]

early on I think that made it a bit different from most of the efforts I've seen the first one is truly multi asset again that's because the market we were trading we were trading pretty much everything so we had to support different types of assets and not just different asset classes but also including exchange traded assets but also over the counters derivatives especially and then we have to support the linear and the instruments so we have to do spot

## [17:00]

contracts we have to do for FX forward swaps but then we have to do swaptions and Equity index options options on Treasury Futures so really kind of have a very heavy part of the whole system is to be able to do like proper pricing and then we designed uh very flexible abstractions we want to support three different levels of abstra C in our system which is like instrument strategy

## [17:30]

and portfolios so instrument is just any type of financial instrument so strategy is just combine using a certain set of signals to buy and sell different kinds of instruments and portfolios is just a basket of strategies that you can allocate your Capital to whether based on dollar amount or based on risk limit or even based on performance at second se but then we decided that we want the

## [18:00]

system to be also to be quite easily composable meaning that what happens that we want to put some strategies in a portfolio but we also want to add some instruments should that just work and what if we have a longly portfolio but then we want to turn that into a long short portfolio can we just simply add a short like to it so this kind of a composability was also quite important because we don't want want to handcraft

## [18:30]

each one of these possible combinations so we made a conscious decision to have a kind of unified abstraction to allow us to combine different types of instrument strategy and even portfolios quite flexibly and then we have to decide like any computer systems what kind of compromise we want to make between speed and the exact details so here is like I think with design the whole system in a way that at the core

## [19:00]

of the whole thing let's just call it the whole engine all it does is given the list of trading instructions buying a selling instrument on this time all it does is okay I don't even need to know what kind of instrument this is all I need to do is someone tell me the price and someone tell me how I should charge the execution cost and then I will do it so this bit it's almost like running to borrow analogy it's it's almost like running assembly or machine code it can

## [19:30]

be very fast so the abstraction is quite low level so that bit is highly optimized so it's entirely written in Sion it's compiled and it's very fast I think one thing that we certainly gave a lot of thought to was about how to model execution costs because some instruments if you think about it the transaction cost is charged per unit for example when when you trade single stocks in the US you pay a fixed amount per share it

## [20:00]

doesn't matter the share you're trading at $1 or some share that're trading at $300 so that makes a big difference it reminds me of the reason why the Warren Buffett refuses to split his stock for so many years because to minimize the transaction cost on a percentage basis but then there are lots of instruments whose transaction cost actually is a percentage especially in the derivatives world like when you do like FX forward when you options the execution cost is

## [20:30]

always quoted as basis points so be able to deal with that properly is quite important I think that's where the idea that we have to really understand and be very detailed about the data models becomes a very important decision because imagine your normal or simpler back test engine operating simply at the level of return turns and weights then you become

## [21:00]

essentially incapable of applying execution costs which are per unit you can only do maybe as a percentage but you won't be able to model transaction cost or Market impact on a per unit basis so it's a quite complicated system to build and it's hard to define the boundaries of where the back test engine starts and where the back tanging kind of stuffs but we certain me think that over the years after multiple times of

## [21:30]

iterations I think the entire code base is maybe just under one million lines of python but I think over the last eight years we must have written and deleted like three or four millions of lines of code so it effectively has been Rewritten three four times I think we made a bunch of very important decisions and so far I think we' got most of them right oh I'm sure every programmer can sympathize with the idea of deleting

## [22:00]

three or four lines of code for one they actually write that I think that's the typical process but I want to drill into a point you made both at the beginning and at the end you sort of came full circle there you joked at the beginning of that last answer that you don't just abstract every instrument away into a Time series and just do a simple linear algebra approach which I think is sort of the naive first cut that most people would make in building a back testing engine but you're engine is actually very tightly coupled to the data models

## [22:30]

themselves the example you gave there one example you gave was about transaction costs being different for different instruments I was wondering if there were other reasons as to why coupling the engine so tightly with the data models is really important for building a robust back testing engine yeah I think the other major reason is for example when we do the data models for different instruments we actually can control the timing of

## [23:00]

the execution because for example we know for a listed instrument let's say single stocks is listed on a certain exchange and certain value we actually through the data models we know what's the time for the closing auctions when is that the exchange holidays so then we can model that because that's quite important because sometimes the trading ends like half day right so you think that's a one- day return but that's more like a you know

## [23:30]

half day return so that has certain impact and then there are certain Global markets especially like FX so there's no closing auction for FX just trades all the time so you have to take snapshots of those instruments intraday to sync up and then I think the timing thing also applies to the ETFs ETFs with global basket as underlying so some of the assets are not

## [24:00]

trading some are trading so how do you model the ETF versus the nav how you do the approximation so I think that give us a lot of flexibilities the other thing I would say is that the data models also allow us to support intraday since we are modeling the execution the timing so explicitly then we actually can do intay as well for example we can do a strategies that can have signals or

## [24:30]

execute at arbitrary like time stamp during the day we actually support in terms of granularity of frequency we support up to one minute bars so we can execute our have the signal at any of these bars but with the timing you are not constrained by the fact that you don't need the the step of each time series to be evenly spaced you don't have to worry about this hour returns or like day returns now you can say oh this is like the price is over 15 minutes but

## [25:00]

then the next time you think about maybe it's like three minutes so that give us a lot of flexibilities so our back test engine and the whole system around it can support like the brand and but daily frequency or other medium frequency strategy but we can also support the live streaming more sporadic intraday trading the typical design I see with back testing engines across the industry is this pipeline approach Ro where you have data ingestion that gets fed into

## [25:30]

some sort of signal processing that gets fed into a strategy that gets turned into an allocation that gets fed into the back testing engine and your approach philosophically strikes me as a much more monolithic design where you're somewhat blurring the lines between the strategy and the back testing engine itself why do you think this is an important design decision for you to make our philosophy is not vastly different from what you

## [26:00]

just described because our typical workflow of our user is still data ingestion but that's taken care of by us at s tag into our data l so that's taken care of but it's still like data ingestion to signals so a portfolio manager use the data to generate signals independent how he ends up expressing that idea or signal into the trades so and then I think the big Bigg difference is when he expresses his signals or

## [26:30]

trade ideas into strategies I think we just offer a lot more control a lot more details to allow the portfolio manager to really Express exactly he wants to implement so this really goes back to what I said a bit earlier the lesson we learned at brv Howard is I think there are a lot of say juice in ter ter of sizing trades and structuring trades

## [27:00]

especially the ones that offer you asymmetric payoff some convexity on the payoff I think be able to express sufficiently all these different kind of sizing and structuring complexities so we really put a lot of thoughts into the strategy bit and once you have that again it become quite similar to the normal approach which is when you build portfolio then you can allocate capital in terms of dollar or risk to these different strategies I think really the

## [27:30]

key difference here is not so much on the workflow itself but the fact that we put a lot more functionalities and a lot of kind of different design decisions in a strategy bit to allow people to express sizing and structuring can you talk a little bit about how you incorporate alternative or maybe even more specifically unstructured data into this design I think about about alternative data in two broad categories

## [28:00]

the first one is alternative data still in a Time series form right so for this kind of alternative data it's reasonably straightforward because you're still dealing with time series then really the challenge is a can you control the quality because when you validate and cllean alternative data time series it's very different from validate and caim financial asset like return time series

## [28:30]

right there different distributions so that can be a bit tricky the other bit that's a challenge is to successfully map this alternative time series to the right entity in the financial Market it could be mapped to a company could be mapped to a instrument so this the first category but still is reasonably straightforward when it comes down to the second one which is unstructured alternative data we are

## [29:00]

talking about non-textual data or even maybe images there are lots more modalities to this kind of data sets then there's a lot of extra complexity of building essentially a completely different data ingestion and data Pipeline and the entirely different data infrastructure to deal with it right we had nothing to do with Time series so for a long time people try to apply some

## [29:30]

kind of machine learning techniques to unstructured data such as natural language processing or image processing with the goal to turn them into useful time series I would say maybe with limited success because this this transformation essentially is part of the process of looking for signals it's it's quite complicated because the truth is when you apply some NLP or other machine learning

## [30:00]

techniques to turn them into time series you can't exactly measure the quality of those Time series by themselves right you have to basically apply the time series and try to turn them into trading signals and with signal into strategy before you can see whether this works or not right this feedback loop is really long so feedback loop very long and the feedback is therefore with very low quality and when it happens because you have you already

## [30:30]

jump through so many different steps it's hard for you to Asain which stage it responsible for the PO quality is it because of the natural language processing technique is not good enough or is it because what I did with the time series was not very good enough so it's just very challenging I think not until today with the arrival of large language models which is essentially built and trained from scratch to deal with textual data and now

## [31:00]

multimodalities not until today with large language models do we have I believe really promising solutions to bridging this huge gap between unstructured and structured timesavers well that's a great segue because you made a really significant shift in your business this year to integrate this back testing engine technology with large language models and I'm curious what was the Catalyst for that decision and how does It

## [31:30]

ultimately change the user experience of your technology so we started s tag four and a half years ago and the biggest hurdles that our users encounter in their daily workflow uh a they need to access high quality data and B they need to know rather proficiently how to write python codes to use our our platform and uh analytics framework and three

## [32:00]

obviously the user have to have very good market knowledge and they all spend a tremendous amount of time every day just to stay up to dat about the market and the world in general so when I think about how can we help the users to be more productive in our workflow the key thing here is a lot of them is very hard or very rare to have someone who are very proficient in programming and very

## [32:30]

proficient in market knowledge and somehow very proficient in dealing with data it's just very hard so we have users who told us they love using our product but his issue is whenever he went on a holiday for two weeks he came back and then he realized he forgot how to write some of the code he had to reread the tutorials the API references it just a lot of work so we spend a huge amount amount of effort over the years to try to make it easier for our users

## [33:00]

and the prospective users but I will say all those efforts were incremental until at the beginning of this year when I seriously started using the chbt the chbt was released in I think less than a year ago at the end of November 2022 it was came out with ch gbt 3 which was impressive in a sense that it felt like a 14 15 year old teenager but you

## [33:30]

can have a decent conversation with ch gbt and then in March this year they announced gbt 4 I think that's for me was the moment that realize this is the big deal because gbd4 I think is about 10 times better in terms of the reasoning capabilities it can write code it scored I think the top 10 or 20% of in almost all the different domains professional and University entrance

## [34:00]

exams I distinctly remember that gbt 4 passed the bar exam in the state of New York in the top 10 percentiles so suddenly from March this year we have access to this for the first time essentially intelligence as a service we have this maybe the number one polymer in the world a 1020 percentile expert in multiple domains at fingertip and we just had to pay $20 to access it and we

## [34:30]

all know that chbt turned out to be one of the most successful launch of any computer software in human history and they had hundreds of millions of users and over 100 million paying users within a few months so then I realized that the large language models since it was so good at writing code and especially after I tested it with certain Financial market knowledge like when this happen when inflation goes up how do you think

## [35:00]

the youth curve should move it had all these concepts of like steepening flattening this idea of inflation impact on asset pricing undoubtedly a lot of the economic literature was part of the training data sets and then I realized why not make the leap of considering large language models as our potential users so why do we have to constrict our business to Pro providing the data and tools to human users why don't we want

## [35:30]

to also do the same thing for large language models treating them as potential customers and the implication of that is if we can do this then people who may not have the necessary expertise in programming in data processing in Market they can actually interact with the large language models through natural languages and then leveraged AI to solve the problems for them maybe not at the level of professional with

## [36:00]

Decades of experience but certainly magnitude better than what they can deal with today um so by making this jump this pivot not only can we expand our total addressable Market to include AI models but we actually also able to reach a tremendous number of human customers because just by introduc using AI as the intermediaries so it was one of the most

## [36:30]

important decisions I made at s Tech very happy the whole company got behind it very quickly and only took us about four and a half months from that email I sent to everyone to actually getting the whole infrastructure re architected and built and launched our first AI product for other firms that are evaluating open Ai and Che at GPT and considering some form of integration can

## [37:00]

you talk a little bit about your diligence process and the path you took to get comfortable enough with the technology that you were willing to say this is a meaningful pivot that we need to make today A major advantage for us is that s teac we are not a financial institution we are small and we are not regulated we just focus on Technologies and we make tools so our consideration is understandably a lot

## [37:30]

less complex and nuanced than the financial institutions but when we speak to some of the larger financial institutions and we discuss this the number one question they rais was Data privacy they was ask about okay I'm let's say okay our employees use chbt to do their job what happens to these queries Right is open and I going to use the queries to train the model those are they collecting our queries therefore knowing the essentially a real time

## [38:00]

stream of in the workings of our business and if you are like an investor or Trader and you ask the queries that this you leak your Alpha so that's a lot of question essentially around data prives so that's something that's like the number one question people ask the other one is more about more like the AI Skeptics they are like what's the big deal and the truth is large language models didn't just happen overnight open

## [38:30]

a has been around for 10 years so they have been working on this for 10 years making steady progress and then really reached like inflection point but the whole AI Revolution going back decades so before large models there were deep learning you know the neural networks were invented in the 70s and people were thinking oh my God this is like the best thing the major break through modeling our computer system you know like our own brains and it's so generic it's so trainable industry went through what we

## [39:00]

call like AI winter people realize actually this kind of generic neural networks couldn't compete in terms of performance with the handcrafted algorithm so they were abandoned people went back to crafting know domain specific narrow machine learning systems like image recognition for speech recognition and then the image net came in I think the early th000 and they say actually we spent multiple years I think

## [39:30]

the professor and Stanford her team spent multiple years collecting millions of images creating image net and classifications and suddenly a deep new network with sufficient data and computation suddenly outperforming all the handcrafted algorithm so what I'm trying to say is the air industry has been through multi- Decades of up and down there are summers there Winters and all the four season come and goes so it's natural for people to be very very skeptical what's different this time so that's kind of the second most commonly

## [40:00]

asked question so my answer to that is well the proof is you the Ping so the reasoning engine we have today is generic and everybody can test it just test it you are the expert in finance just have a chat about Finance if you're expert in legal Affairs just have a chat about legals and you realize it's really a game changer so on the data privacy side I want to Circle back to that is we got comfortable with that because that's a very common feedback

## [40:30]

and question asked by everybody so openly I came out very quickly to address it they introduce like data privacy controls they have the data privacy policies and on a per user basis you can turn off sharing your queries and your conversations so that they are not used by them to improve their models and then they're in the middle of ruling out Enterprise versions of the tgbt where where data privacy is a given for Enterprise customers is absolutely given

## [41:00]

so that's been resolved and if you don't want to use the AP AI products there's a whole ecosystem of open-source large language models such as llama llama one llama 2 and people have been fine-tuning these foundational models into different domains and the beautiful thing about using open- Source models is that you can host it yourself you can host it in your environment and you can deploy them in a secure private Cloud environment

## [41:30]

think of it as a generative AI in a box that satisfies all the normal enterprise software requirements so I think it's kind of hard to imagine that we only have had chb for less than a year but the speed at which the entire ecosystem around generative AI is moving is really tremendous I think in the next weeks and month but lot of the questions either will be answered or will become

## [42:00]

obsolete so that's one of the exciting aspects of be part of this revolution you mentioned on our preall that there are different design philosophies that are necessary when designing apis for large language models as your clients versus humans as your clients can you expand on what you meant by that before I talk about designing apis for Lar language models let me just highlight two major

## [42:30]

limitations with large language models the first one is the lack of access to updated data because by Design any AI models is trained on vast Corpus of data sets and the moment the training is finished the AI models knowledge base stops being updated so there's always a gap knowledge Gap in terms of the AI model and with the real world that we

## [43:00]

live in real time so by construction the AI models knowledge base is always out of date the other limitation is large language models today are reasoning engines incredible reasoning engines but they need tools to complete tasks in certain domains it's kind of similar to us humans we have all learned math in school so we know the concepts of math we know how the formula works we know

## [43:30]

how to do square root calculus but we still need tools such as a calculator to actually crunch the numbers so be able to use tools is so important I mean I think people say two usage is like one of the major difference between humans and other animals or types of homo sapiens so two use and access to up toate data those are two challenges that

## [44:00]

have to be addressed so if we think about apis apis is currently the most common way to provide tools to large language models what that means is that let say I ask the question tell me how the SNP has performed this year now it immediately runs into two issues a the knowledge cut off for the G 4 was September 2022 so by definition it has

## [44:30]

no idea what happened in year 2023 number two is even if it had access to the SNP time series unless there's some kind of article in textual form that talk about the exact returns from the 1 of January to today the 15th of November there's no way for the large Bank model to just easily work out these calculations but L Lang model know that

## [45:00]

oh maybe there are some tool or API exists that allows me to deal with this so what happen is you can provide API with a function signature but also with very detailed description and then you put all this together in something called open API spec and you give this spec to the large language models and large long models will go through this pretty detailed spec and understand okay

## [45:30]

there are 10 apis each API does certain things each API accepts certain parameters some parameters are required some are optional each parameter has a certain type and then each API has certain response the response come in certain format most like in know structured Json the Json should look like this there's a schema to it and as long as you express the apis in a spec which essentially the text form the Lun

## [46:00]

language model actually is able to use it so when I asked the question about S&amp;P return you know from this year and year to date the large language models were able to generate function calls it literally rest the code on the Fly call the certain apis to do the calculations and then get results back that's how the two usage for large language models work today so Cory if I go back to your question about what are the major design decisions when we design apis for large

## [46:30]

language model versus Humans when we design apis for humans we tend to follow a very modular approach which is we try to constraint that each API to do a very specific thing so at a very specific task very narrowly defined and very well understood signature can be simple so we're relying on the humans to figure out how to compose these apis in a right way if they make mistakes they will use

## [47:00]

debuggers and will fix it happy days now with large language models it's be different because if we present the large language model with dozens or hundreds of apis now think about what happens in the model so when we make a query first there's the question of two selection so the larger L model has to figure out or given a query which tools among these 100 tools have been given I

## [47:30]

should use that's relevant and then that's the tool selection and let's say it made the right choice and then there's the second stage which is tool coordination which is like okay now I have this 10 tools I have to use but in what order do I use this API first and use response as the input of the next one I mean how do I chain them in the right way so you see the complexity here is comor so very quickly it's getting out of control so the performance of two

## [48:00]

usage by large L models goes down rapidly if they are presented with too many choices so that become a huge consideration in terms of do we expose fewer apis with more generic functionalities and that actually is the case I want to give example like the one of the most popular plugins for jbt is from Wolf Alpha if you look at their API

## [48:30]

there's only one API there's only one API is called wolf Alpha query and then all it takes is a natural language kind of a style input string and then it do the entire computation of figuring out what that means on their side the reason that's a very extreme example but that's because W from alpha spent decades essentially building a kind of a natural language powered infrastructure system on their size so when they expose API to large language models all they do is

## [49:00]

expose one API send me some natural language we will sort it out but I think for most systems the way we expose our functionalities as s tag to large L models we try to keep the apis to less than a dozen less than a dozen probably like lower single digits because the more we expose the more Cor cases the more easily confused the large language models are I think the other major

## [49:30]

consideration is latency because when you have say a large number of apis exposed to the large language model what happen is let's say the query requires 10 steps so the large langage model have to make like 10 API calls in the right order with the right parameters to make it work now that means 10 run trips between the large langage model and the API end points there 10 round trips over

## [50:00]

the internet and it's sequential there's no way for you to make it parallel there are no way for you to speed it up and if anything breaks in the middle you kind of have to startop from scratch so when we try to minimize this latency and multiple round trips there's this kind of pressure to shift more and more logic in terms of the API composition onto our end so that instead of exposing 100 we exposes three so there only three run

## [50:30]

trips at most so I think that's also become a hugely important considerations and I think this is one of the reason why I see Microsoft aure um cloud service to have a distinct Advantage because they host the open AI models in the Microsoft Azure environment and you can also run our infrastructure like API end points and Serv services in the same data center right the latency naturally

## [51:00]

is lower just being able to do everything in the same data centers versus running a hosted models in the open AI data center which essentially the Microsoft Data Center and then running your services elsewhere in Amazon or in Google Cloud then you have to incur this massive cross internet latency I think that's a major consideration as well and the last one is I think again to make the large langage mod used apis correctly there is what we call the fine-tuning so that the

## [51:30]

models can generate more often correct and reliable structured output because the API output has to be valid Json objects and that follow certain schemers it takes some fine-tuning of the models to generate them correctly I think in the latest Announcement by opening I Dev day last week they actually offered the developers a flag to say I want the

## [52:00]

output to be a Json and then they actually building this native support for Json output into the model decoders so to make the model literally incapable of generating invalid Json output I think that's a huge step in helping developers using n language models to write code and making API CES so I want to make this all a little bit more concrete with an example and so let's say I fed a query into your interface

## [52:30]

that says something like plot the returns of going long the Magnificent 7 and short the NASDAQ can you walk me through how that process works in the background and how chat GPT figures out the right API calls this is a super interesting example so pretend I'm the 4 not as intelligent pretend I'm the gb4

## [53:00]

and then I Reed this query from Corey and then first I would realize oh this sentence I see the words returns okay return can mean anything could be return Apostle to Amazon but returns in the context of magnificent seven and particularly short to nasd it means financial returns so this query is about financial returns okay and then I remember that I have a bunch of tools exposed to me by a company called s Tech

## [53:30]

and one of the API says this API allows you to fetch the financial data of financial instruments and calculate their performance now I realize okay now this query require me to have the performance Matrix of two things the first thing is magnificent 7 and then the second thing is NASA St now I need to make two calls to this API to figure them out but again let me first figure

## [54:00]

out what's magnific seven this is where I dive into my own amazing reasoning capabilities to figure out oh Magnificent Seven in this context means the seven most popular or largest stocks in the tech sector and actually it's part of my knowledge base because I was trained and I know so I know the names of the companies okay then I realized now I know the name of the companies there's a API call exposed by Sixx says

## [54:30]

when you want to look up the ticker or like the unique ID of a financial instrument by passing in the names or some context call this so I call this API and say hey these are seven companies I want to play with in terms of financial calculation tell tell me the tickers tell me what do I do so that API will actually return okay these are the seven tickers and then what you need to do is to construct a total return a very simple Total return strategy on

## [55:00]

this because some of these company pay dividends you need to receive the dividend so not just price return but actually like total return and these are the API need to call construct that so then I proceed to call that API to construct seven total returns for the seven stocks and then once we have those back I realize I need to turn that into a portfolio and then there's a API for that so I called API to construct the basket of these seven stocks because I don't have any extra context so I will

## [55:30]

just assume again using my reasoning capabilities it's going to be equally weighted it's going to be rebalanced maybe quarterly and that's are the parameters I used to construct it and vo I got it back I now have a Lely single stock portfolios at my disposal The Next Step NASDAQ I called the API from s Tech asking NASDAQ what's the write tickers what instruments are we talking about the S replies Nas well we want to short it so it has

## [56:00]

to be tradable so most likely you have to use the rolling Futures you have to Ru nasda 100 futures or you can use ETF I actually choose to use the Futures this time so I said okay construct this rolling Futures strategy on nasda 100 index tell me when you're done when I get that back now I have two legs the long leg and a short lag then I call the basket API and to say I want to longest long The Magnificent Seven bu portfolio I want to short the ruling future

## [56:30]

strategy of NASDAQ and then tell me the returns and then plot the graph finally I get everything back I synthesize I generate a coherent description of the entire output including the numbers including the performance metrix such as Shar ratio draw Downs returns volatility and also I gener the chart and that's what I return to you Cur as a user in a chat gbt chat window it's very complicated but the whole thing takes

## [57:00]

about 40 seconds so one of the most amazing things to me about the example you just gave is the large language model's ability to implicitly infer context there's a lot of decisions default decisions that were made in that example based on context but when we're talking about Quant strategies Nuance Details Matter and any sort of incorrect inference could mean the difference between success or failure of the

## [57:30]

strategy so how do you expose these inferences to researchers without the whole process just unwinding back into low-level coding yeah so I have to say something on this ability of large language models to make kind of assumptions quite often in the right way let's actually build into it because fundamentally the large language models is is trained to do one simly very simple thing which is given a string of

## [58:00]

words predict the most likely next word and then keep going that's all it does and then the sly simple ability turn out to be so good and so effective at capturing the structure of a human language and because human language is nothing but a concrete expression of a human thought so large language also happens to capture the structure of human thoughts so that's where all this influence capabilities come from so if

## [58:30]

you think about its ability to come up with the right context and infer from like such a short like sentence of query it's just because all this kind of extra information is the most likely words that you would have said if you you said it so that's how the language models that kind of complete your sentence almost like make it longer to provide the context by itself you can almost think of like take a query and the large

## [59:00]

langage models appended another 200 words to it because that's the most likely following 200 words if you were to clarify what you actually mean and that's what drives all the actions afterwards and going back to your question about this Nuance details I don't think that's Freel lunch so I mean if you don't express your nuanced preferences or like certain very detailed decision if you don't express them to the larger models I mean there

## [59:30]

is no way especially when these are extraordinary decision which means those are not expected meaning they are not predicted by default because they are kind of on the left or right tail of this distribution of words then just like any human if you don't tell them they are not going to guess it correctly so there's no free lunch here so if a user however I want to say the larger Lang model is highly ulable right the more you tell them the more they get you

## [60:00]

so I think really the key here is if you are a certain user that you don't really have very nuanced opinions it's okay just have a not very Nuance discussion and that's what you get but if you are a Quant Trader you're very Nuance you can go deep you can go deep I have a very deep conversation and you can zoom in and zoom out and then customize specific details you can have a super long conversation to get to what you want I

## [60:30]

think what's amazing about the large language models is that it completely topples people's traditional idea of what computer program is we grow up thinking a computer program is a pretty dumb especially deterministic piece of software we run it in one way we get one results back it's very predictable whereas not langage models it's totally malleable so we have this new whole areas of called prompt engineering I

## [61:00]

think for the most sophisticated users they can not only have a very nuanced conversation or super nuanced conversation with the large language models but they can actually ask the large langage model to generate the code and then they can take the code and use it at the starting point for them to really further customize and control all the aspects at all levels so in general I think people should take a more open

## [61:30]

attitude towards larger L model as a tool instead of thinking there are like very narrow applications that only produce deterministic and predictable output one of the interesting ideas here is that in the future strategies will no longer have to be shipped as code but could actually in theory be shipped as text and I want want to contrast that with sort of some of the subtleties of language and there's this idea called contrastive stress which highlights that

## [62:00]

the same sentence can have a completely different meaning depending upon the emphasis we place on each word so for example the sentence I only gave her flowers means something different if I say I only gave her flowers versus I only gave her flowers so one of my questions back to you would be if we move from this world of code to text next do we risk creating too much room for subtlety and

## [62:30]

misunderstanding I actually think this is more of a feature than a bug again there's no freelance if the sentence is very short and leaves a lot of room for interpretation then whether it's a large language model or it's a human and receiving end of it they will have to do a lot of guessing a lot of the guessing is based on the commonly Shar shared context between the sender and the recipient so if the human on the

## [63:00]

recipient if this person knows you very well and he may be able to infer a lot of context around it but if he is a large language models that you have been using or conversing for problem solving and intellectual discussions for a long period of time the model could potentially already have a good understanding or memory of your preferences and then it may also infer correctly the context around it but if

## [63:30]

the recipient is a stranger or a large language model that has no idea about the context and then I think it's fair game and I think the feature what I mean by the feature in this case is that if I receive a text a sentence which represents the essence of an idea from you then instead of seeing the room for interpretation as room for confusion I may just see it as room for creativity I

## [64:00]

may build upon the essence of the idea that you have shared with me and apply my preferences and my ideas on top of it in some sense we may be looking at a very interesting kind of application of large language models it's almost like a very lossy compression besides the application of this to qu strategies I mean is there a way for example when we go to a website rather than having one

## [64:30]

picture of a cat that everybody see actually the website is builing with the text saying there's a cat sitting near a window with a sunset in the background and then when you or I visit the website the image is actually generated on the Fly by our browsers using the large language models that have already learned certain preferences of us so I may see a cat actually I will see a

## [65:00]

different cat from yours and a different window from yours and a different Sunset I think that opens up a huge room for being creative but also by being the nature of the compression the size of the sentence describing the essence of this picture our strategy is far far far smaller than the full picture and the strategy itself I think that can have certain implications in terms of

## [65:30]

Internet bandwidth in terms of latency whereas the creativity part of it maybe opens up like a new possibility for customized advertisement on the user end so pros and cons but I tend to focus on the more interesting productive side of it when working with code and different packages at this point there's a well-defined process for changing apis over time so that any developers are

## [66:00]

aware of breaking changes how would you expect this to work with something like an llm for example if I tell GPT 4 the example we used before go long the Magnificent 7 and short the NASDAQ is it possible that GPT 5 would give me an entirely different solution I think the way human deal with changes in apis is entirely manual right so it's very painful when someone introduces a breaking change meaning

## [66:30]

that there's some change in the signature or the change in the input and output that's the only way to deal with it is to manually find every single urage when the old API has been used and replace it with the new one it's very painful but the thing about RM is that they write code on the fly right so when you ask the same query with gbt 5 and when gb5 is provided with a different

## [67:00]

set of apis to solve the problems it will actually ingest and synthesize and utilize the signatures of these new apis on the Fly and write the code on the Fly because everything is written from nothing from scratch so there's no manual migration of old code to new code I think the code generation abilities is espcially across multiple programming languages such as python JavaScript and SQL is a huge breakthrough in terms of

## [67:30]

the applications ofm to our daily lives what do you think the future looks like for Quant researchers now that llms are here and going to stay I think for Quant researchers currently we spend so much time on operations such as data related operations and so much time on implementing our ideas but not enough time to focus on essentially having new

## [68:00]

ideas and stay up to dat with the market especially when the micro environment is changing so fast I think as we see more advancement in the artificial intelligence the Gen of AI I think what's going to happen is we are going to see this gradual maybe even accelerating shift in terms of the nature of the knowledge workers to shift from finding the right answers and implementing the right solutions to

## [68:30]

actually just asking the right questions so think about how a research institute work if you are the research director of Institute and you are leading a team of a dozen researchers but how does the division of labor works the researchers are responsible for finding the answers they are responsible for getting things done they do it they see the results they give you the feedback but as the Director your job is to make sure that

## [69:00]

you are asking the right questions you are spending the resources both in terms of people and in terms of time on the worthy questions and you are traveling down the right path if you are going down the wrong path you want to cut it short turn back and go down a different direction so in this sense as we see the applications of large language models especially when we augment the reasoning engines with data and tools such as apis

## [69:30]

we essentially be able to create what we call autonomous AI agents and these AI agents are like AI researchers and then each researcher human researcher today essentially is elevated into the role of a traditional research director so that's how I see um knowledge workers job will be elevated because each individual will be Amplified that should

## [70:00]

lead to a huge boost in terms of productivity and specifically you know in finance when this happens there will be more participants in the financial Market because more people will have better access to the data to the knowledge to the analytical Firepower that today only the most advanced institutions and people have access to

## [70:30]

this democratization will lead to more participants in the market and hopefully will ultimately make the market more efficient um at the end of the day financial Market is the Cornerstone of a working and functioning capitalist Society well Ben we find ourselves at the end of the episode here but I do have one more question for you and it's the question I'm wrapp up every episode this season with and with a new season you actually I know you just listened to

## [71:00]

some of the old season this isn't going to be a new question for you so we're catching you a little bit off guard and I suspect I might know what your answer is here but the question I'm asking this season is what are you obsessed with or obsessed about today currently I'm quite obsessed with the different types of reactions to AI especially from people from different cultural backgrounds so for example I'm Chinese I grew up with Asian culture and

## [71:30]

in Asia people are far more receptive to the ongoing revelation of artificial intelligence people tend to be more positive about the change that AI will ushering in the next few years whereas I think in the West in the UK for example based on my personal experiences whatever I talk about AI with my friends and my neighbors they tend to have a very negative or pessimistic attitude

## [72:00]

toward this they all tend to think that oh my God AI is going to replace everyone's jobs it's Terminator coming true or it's like a matrix the film coming true it's a very polar opposite to the people who are from Asian cultural background like Chinese or Japanese I find it quite fascinating because now I realize that in a Japanese culture the Japanese Society is traditionally extremely conservative

## [72:30]

it's a bit xenophobic it's quite conservative but it Embraces anything like Ai and robots so enthusiastically if you watch like the Japanese TV or Japanese manga the robots in the culture in the media are always the good guys they are friends of the mankind they help mankind conquer evil and solve problems and make the world a better place whereas in the west you look at the Sci-Fi the films the robots

## [73:00]

are always the bad guys you have the Terminators you have the metric that the machines when it's smart enough we enslave the mankind I find this quite fascinating and I realize maybe the one explanation for this contrast is that in Asian culture there is a much more elements of collectivism we grew up used to the idea that the collective like organization or the institution are more important than any individual we sort of just accept this as a way of life and

## [73:30]

institutions are more robust they last longer and individuals simply play a certain role in this big machine whereas in the west I feel maybe the culture is more about individual it's more individualistic there's a lot of a strong preference toward individualism therefore the idea of this AI alling or dancing machine which ultimately is the

## [74:00]

aggregation of the knowledge and intelligence of everyone in the world and the idea that this supreme kind the ultimate form of the collective is superior to every single individual and may even render the individuals obsolete is terrifying so I see this cultural differences and directly leading to this contrasting attitude toward arguably the most important development in human

## [74:30]

history and I feel like this attitude has a huge impact on the sort of receptions and support for the AI technologies that this mean that Asia will win the race because in some sense by embracing more the AI whereas the Western World will let a bit behind because they are more skeptical they're pessimistic this does have a very not

## [75:00]

just like intellectual or philosophical musing but I think this has a huge impact on the world in the next few years given the pace at which things are developing and given the fact that the raise to AGI the application of AGI we have been shrinking our estimate from you know 100 years to 10 years to now three years and even 18 months I'm just paying a lot of attention and certainly

## [75:30]

maybe extra sensitive to the adoption of this due to cultural differences and see how that play out in a world where we are already seeing more frequent eruptions of geopolitical uncertainties so that's something I've been obsessed about I hope to have given a good answer not the one I expected but one I certainly enjoyed and one that it will make me take pause and think more about as well Ben this has been phenomenal I

## [76:00]

can't thank you enough for joining me Cory such a pleasure to be here and all the good luck with the new season podcast thank you
