# Flirting with Models S7E28 — Richard Craib: Crowd-Sourced Alpha with Numerai
**Source**: https://www.youtube.com/watch?v=w__p7uL5Mtk
**Speakers**: Corey Hoffstein × Richard Craib
**Caption source**: YouTube auto-captions (no manual subtitles)
**Last timestamp**: 0:55:31

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content.

---

## [0:00]

All right, Richard, are you ready? &gt;&gt; Yeah. &gt;&gt; All right, three, two, one, let's jam. [music] &gt;&gt; Hello and welcome everyone. I'm Corey Hoffstein and this is Flirting with Models, the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy. Cory Hoffstein is the co-founder and chief investment officer of Newfound Research. Due to industry regulations, he will not discuss any of Newf Found Research's funds on this podcast. All

## [0:30]

opinions expressed by podcast participants are solely their own opinion and do not reflect the opinion of Newfound Research. This podcast is forformational purposes only and should not be relied upon as a basis for investment decisions. Clients of Newfound Research may maintain positions and securities discussed in this podcast. For more information, visit thinknewfound.com. &gt;&gt; [music] &gt;&gt; Today I'm speaking with Richard Crab, the CEO and founder of Numeraai. If you've heard of Numera before and thought of it as an interesting

## [1:00]

experiment at the intersection of data science and crypto, it's worth updating that mental model. Over the last few years, Numera has quietly grown from roughly 60 million in assets to over 600 billion. JP Morgan has invested and secured 500 million in capacity and Numeraai recently raised a series C at a $500 million valuation led by top university endowments. This is no longer a toy project. It is a real institutional scale market neutral hedge fund with a very unconventional alpha

## [1:30]

engine. In this conversation, we go deep into how Numeriai actually works. Richard walks through the core insight behind numerized design that crowdsourced alpha only works if incentives are aligned, not just participation. Simply opening up data and ranking models creates incentives to game the system, not to produce durable signals. That realization led to the introduction of the numer token. By forcing researchers to stake real capital behind their predictions,

## [2:00]

Numeraai shifts from a leaderboard driven experiment to a capital weighted signal engine. Instead of rewarding activity, the system rewards conviction, accountability, and uniqueness, creating a self-filtering model that naturally reduces noise and discourages the behaviors that caused earlier crowdsource platforms to fail. We also talk about portfolio construction and risk management, including how Numera neutralizes common factor exposures, what went wrong during their 2023 drawdown, and how those lessons reshaped

## [2:30]

their approach to diversification and concentration. Finally, we look forward covering the limits of crowdsource modeling, the next frontier for Numeriiz research ecosystem, and how Richard sees AI agents reshaping model development. Please enjoy my conversation with Richard Craig. [snorts] Richard, welcome to the show. Excited to have you here. Been tracking your progress for a very long time and so really excited to get the opportunity to talk to you not about the background of

## [3:00]

Numarai and where it all came from, but where you're going. I know there's lots of exciting stuff on the horizon. So, thank you so much for joining me. &gt;&gt; Yeah, it is good to be here. &gt;&gt; Before we dive into the specifics of Numeraai, maybe we can start with a bit of your background and you can tell us a little about your journey. What drew you towards math, machine learning, and ultimately this idea of building a hedge fund that is powered by crowdsourced models. I guess when I was 8 years old, my dad gave me stocks to track. I would watch the stocks move and it's very

## [3:30]

seductive. There's something very strange about finance where you can see there's all this volatility but somehow it's very hard to do well. So you see a stock goes up 20% in a single day on a good earnings announcement but then you look wait who's the best investor in the world and oh their return is actually below 20% a year Warren Buffett or something. So there's like this interesting thing. I just started thinking about it as a kid early. I decided, well, I should try to learn

## [4:00]

about this. The trouble is there's so much that's written about finance is actually kind of a junk diet version of it. So you could watch CNBC all day, you could read the newspapers and things like that, but it's all kind of missing the point to me. Like that's all in the media realm instead of the what's real. Later on I realized when I came across Renaissance that what's really going on is a this is a mathematical problem.

## [4:30]

This is a machine learning problem. So that drove me towards studying mathematics and machine learning. I know you got a lot of your early start looking at things like Kaggle. You can explain what that is in a minute. And you had this inspiration from RENTHech, but the state of machine learning early on in your career call it pre202 was very different than it looked today. It was I think the word you used in our pre-call was quote grim. Maybe you can share a little about like what was the

## [5:00]

state of the art of machine learning back in the 2000s and and I have my own view doing a computer science major back then all the things we talked about is so different than we have today. What was missing? And then maybe you can talk about Kaggle and what the broader data science community how that shaped and influenced how you thought about this problem. It did shift. 2013 I think was the deep mind acquisition by Google. 2011 were some of the computer vision breakthroughs where people started talking about maybe self-driving cars

## [5:30]

and things like that. So it all kind of happened there. I would say the deep learning revolution. During the same time, you had this website called Kaggle, which was launched. And it was all of these hobbyists who maybe had backgrounds in engineering or math or statistics coming together to build models on these problems that were put out. The field of competitive data science was born after 2010 or so. And it really just spurred a whole bunch of growth in open-source

## [6:00]

projects to help with data science like scikitlearn and tensorflow and all of these types of things came out around there 2015 16 as well. It started to become known that machine learning can solve so many of these problems. Often on Kaggle the competition host would be surprised by how good the models that were produced by the Kaggle data scientists were. It's a field often where you don't know what state-of-the-art is or what even is the

## [6:30]

potential. So you're like, "Wow, I can't believe we can get this level of accuracy on this data set." I thought, you know, we were limited to the performance of linear regression models or something. It became very popular. But even around this time of starting Numeriai, which was 2015 2016, there was a feeling that machine learning was still not really relevant for finance. I think two sigma put out a paper. It's ironic because they do a lot of machine learning now, but they put out a paper something like we don't think machine

## [7:00]

learning is going to be a big deal in finance. And you hear that a lot even on maybe quant Twitter. It's really about having clean data and then running a normal model and just being very careful about transaction costs or something. I don't think that's how people understand it today at all. I think it's evolved. For listeners who may be unfamiliar or less familiar, can you start maybe the rest of this conversation by giving us a really highlevel overview of what Numera is and how it actually works and

## [7:30]

operates? The thinking was well if you could make a hedge fund where everybody in the world could access the data, well then everybody in the world could build machine learning models on the data. So, Numeraai created this data set and we released it to the world and we said all the competitive data scientists in the world come and join Numeriai and if we combine all of your models together that's going to be a state-of-the-art alpha generation system because we just

## [8:00]

have all of the different techniques that are possible coming in and out of the numer system. So, that's what it is. It's kind of the first open hedge fund. We wanted to be the first platform for AI to reach the market and that's what we did. And so very early on we got some of the top Kaggle grand masters, the winner of the Netflix prize, all these different heroes of the data science world all joining Numera to try to advance what we've done. Now that data

## [8:30]

set that you provide to users is actively obiscated. I'm curious at a high level, how did you come to the conclusion that sharing the raw financial data in and of itself with users was not viable? And I know often sharing raw data, it might be a terms of service issue with the data providers themselves, but this was an active modeling decision. And I'm curious how you came to that like why is hiding what the data is valuable in the actual process of building these models for

## [9:00]

users? &gt;&gt; There are a number of reasons for that. obiscated data. It's interesting actually when I was first taking a class in machine learning maybe around 2012 or something. There was a problem that the professor had assigned us and all of the variables were just x1 x2 x3 x4 and I was like what is the data like tell us and he's like well I think it's something to do with sonar data and that was it. That was all he told us. And so the idea that you don't need domain knowledge is sort of the point of

## [9:30]

learning. You learn from the data what matters. And so by giving up the data obiscated, we do get around a lot of potential human biases. If you could see, oh, my model wants to go long Apple, but I'm worried that Apple is going to miss the AI wave or some kind of human story, then you're going to maybe alter your model away from the science of the data. We don't want people to do that. So that's one big gain we get by obiscating the data. The

## [10:00]

other really important one though is we don't want people running off with our data and building their own hedge funds. That would be very inefficient. You'd much rather submit to us and then we can have the best possible model and you can share in the rewards through staking which we can get to. But that's the idea. It's like you want to have the data obiscated anyway and obiscation doesn't ruin the signal the value of each of the features. Often in quant you

## [10:30]

might zcore a variable or rank normalize it or or something. And so a lot of those transformations might be done anyway. For anyone who's got a computer science degree who's listening, they'll probably have likely done some work in their undergrad about anonymizing data sets and it's a pretty nontrivial problem. And this obiscation concept sounds obvious at face value, but seems incredibly challenging in practice to

## [11:00]

me. How do you balance destroying the identifiable economic structure in the data while preserving the statistical properties that ultimately matter to the predictive modeling you're trying to have your users engage in? &gt;&gt; Maybe this isn't a great answer because you have to know what what PCA is, but one good example is something like PCA where that really does change the underlying variables completely. The way PCA works is it's looking for the

## [11:30]

dimensions with the highest variance for each principal component. So you know that all the structure is still there even though the data is very obiscated. That's the kind of transformation we've done on the data but we've done many different versions over the years. One of the key innovations that you've had with Numeraai as we think about different platforms that have somewhat tried to achieve the same goals you have and maybe we'll come back to that a little bit later but was the introduction of the Numera token and the

## [12:00]

staking mechanism that went along with it. Why did you feel that staking was necessary beyond just rewarding performance? Right. I think like with the Netflix prize that you mentioned it was like a million dollar prize to the winner. Why not just offer prizes versus this staking mechanism you introduced? And and maybe in answering that, you can explain what that staking mechanism is and how it works. &gt;&gt; It really was that Numero found a way to get a lot of talented data scientists in

## [12:30]

the beginning. It wasn't really working and we were very disappointed. It was like, wait, we have like 300 amazing data scientists here, but we can internally build a model that's better than the data scientists. This is catastrophic news for a company that's 9 months old or something. I had actually invested early on in Ethereum and Ethereum had just launched and I thought we should do something with Ethereum. The trick was creating our own

## [13:00]

cryptocurrency in order to allow for staking. And what staking is is it's skin in the game. It's the most like fundamental element of capitalism. you might think make someone have something to lose, not just to gain. And that has a very big impact on on this. So what was happening is some data scientists might make 1,000 accounts and they would submit on all of them. And if they submit random noise, one of their models

## [13:30]

would do well. But if you force people to stake, there's no possibility of that type of attack because you'd have to choose which noise is the best and that's the one you'd stake on. So that ended up basically eliminating that kind of way of rigging Numeraai. We did that a long time ago back in like 2016 17 and 18. And that was like a very large lift in the performance because it sort of meant well you have to really have a lot of confidence in your model. And remember the biggest problem in data

## [14:00]

science is overfitting. And the biggest criticism of quant and so on is you're just going to overfit the past. But when you stay, you're stinking on your prospective performance, what's in the future, your live performance. So it makes you extremely cautious about overfitting because you know there's no reward for overfitting for just doing well on a test set or a validation set. you've got to do well on the live set. Those things really pushed Numeraai into

## [14:30]

a new place. It used to be kind of a free-for-all and then it was like, oh boy, this is very difficult. And so we made what we think is the hardest data science composition. Can you walk us a little bit through how the actual staking mechanisms work particularly with respect to the payouts? And I believe you use sort of residual correlations with neutrality constraints to determine the ultimate payouts that participants receive from their stake weighted model. And with that

## [15:00]

discussion, I'm hoping maybe you can tie in a little bit of why you chose that particular design over others. Right? There's so many ways in which you could correlate the stake to payout depending on how the model participates with the rest of the system. How did you come upon this residual correlation model? We did have a number of what we call targets. what do we want the numeriite community to model? And in the early days, it was well, let's take out some of the key factors out of the returns

## [15:30]

because if you leave those factors in, you'll just get factor bets being submitted, which are really risk bets. There's no reason to believe that a risk bet will be in the long run a good idea or significant alpha. So, we just thought, well, what's our game? or we're trying to make the purest alpha you can. And so we don't mind neutralizing everything. We neutralize everything in say a risk model like a bar risk model, but we go far beyond that too. That has

## [16:00]

this benefit of focusing the entire numera community. There's no reward for betting on momentum and then momentum goes up and you make money. There's zero reward for that. There's only reward for making the most highquality consistent alpha that is orthogonal to all risk factors and that really shows over time in our performance. You can do attribution on our performance and you won't find those normal factors. Can you talk a little bit about how you

## [16:30]

bootstrapped the initial allocation of the Numeriai token to users? Day zero nobody has Numeriai. They need Numeai to stake. How was it initially distributed or how was it acquired by those users to start participating in the platform? &gt;&gt; So, this was all the way back in 2017 that we did this. So, many of our users didn't even know what Ethereum was or what a crypto wallet was or anything. And we were like, well, you have this in your account, some new NMR coins, and they didn't really know what it was for some of them. But it ended up being that

## [17:00]

the decision we made was we didn't want to do what's known as an ICO where you sell the token to a lot of investors. We wanted the NMR to be held by the Numeriai users because its purpose is to stake on Numeri's tournaments. And so we decided that that was the best thing to do. So we gave about a million NMRS away to our community. And over time, I think we only own 3 million NMRs, the company.

## [17:30]

The rest of them are kind of out in the wild and there's 11 million total. So 8 million out in the wild. And that was a really good decision, I think, because we wanted to have this token be used. And there are many, many crypto projects that didn't survive very well the past 10 years, even though they at one point were very valuable. So we try to be more long-term and we're fine with that. &gt;&gt; In that staking methodology,

## [18:00]

part of this is having users stake with their convictions in their models and giving that economic feedback loop. But another part of this is a protection in a way against adversarial users. How does staking provide that protection to the system at large? How do you prevent someone from just buying a large amount of Numeriai, staking it, building a purposely bad model, and destroying your track record? You could do that. It's just that you would lose a lot more

## [18:30]

money than we would. When you stake and you do badly, it happens very quickly. I mean, you could have if you have a bad six months of performance, you can lose your whole stake. There are some numera users that go through these patches of just, you know, their performance erodess, but that's kind of natural. You could think about it as if you're running a multistrategy fund, there's always some strategies that are struggling. We already able to handle that. So, if there's any adversarial

## [19:00]

users, okay, sure, you can go and buy a whole bunch of our cryptocurrency and get it burned on Numeraai, but the joke's on you. And so, I don't think anyone's doing that. And also you might find it interesting to note that it's actually hard to make a model that's bad because that's the same as making a model that's good. It's actually quite hard to make a model with extremely consistent negative alpha. &gt;&gt; Yeah. Just throw a minus sign in front of it, right? And all of a sudden it's a great model.

## [19:30]

&gt;&gt; Exactly. you we're talking about this idea of the staking mechanism being a way to create economic skin in the game and maybe create more rational decisionm among participants particularly around the strength of their convictions. But it also strikes me that in a way you might inherit a lot of the same behavioral biases that go along with when people turn dollars into casino chips. All of a sudden, those casino chips don't carry the same weight as having a dollar. And when they're up,

## [20:00]

they start feeling like they're playing with house money. And when they're down, they might go on tilt and just be willing to gamble away the last of those casino chips because they're not really seen as being the same as dollars. Curious whether you see that when people start using Numera tokens instead of saying stakeing with with USDC or USDT like a dollar stable coin. There might be some of that, but I don't think it's such a big deal. The average good user

## [20:30]

has been on Numera for five or seven years. So, we're not talking about people who like coming in to like try to guess on a few stocks or something that it's not like that at all. The whole problem is framed in this very scientific way. There's a lot of barriers to entry to even get started on Numera. It's not a fun place to gamble. Put it that way. If you think about it, by taking all of the factor returns out of the target, it's a very white noise kind of signal. You think about

## [21:00]

something like the growth factor has been on a tear for the last 2 years and I'm going to bet a lot on it. Well, that type of bet can't be done on neurai. There's none of that type of behavior. So, I do think it's a really a community of scientists. I would even push back on this idea of crowdsourcing which you mentioned earlier. Would you describe opensource as crowdsourcing like if you have a key package that's used in open source? You could because everybody

## [21:30]

could contribute but actually there's a core group and it's 1% of the users that are extremely good. We don't really believe in the wisdom of crowds in some way. If I go on the street and I ask people for a hundred stock tips, I don't actually think that will have alpha. So, we're not doing that. We're just a scientific community that is building alpha in the strictest sense of the word. Now, at the end of the day, people

## [22:00]

can't go to the local grocery store and use Numeriai to buy groceries. They have to convert it back to fiat. And as we mentioned, Numeraai is not a stable coin, right? value in fiat fluctuates up and down. Curious how you think about supply and demand dynamics that drive the value of Numeriai itself and how that fluctuation of Numera's price over time either going up too quickly or going down too quickly impacts the actions of new users, old users, how

## [22:30]

they think about staking, how volatility in the price impacts their willingness to stake at any given time. Those all seem like very important aspects of making a stable model marketplace. &gt;&gt; Yes, that's true. First of all, it's called NMR, Numeare. So, it's called the NMR token for Numera. But the thing is it's volatile, very volatile, actually. It sort of trades like Bitcoin. For some new users joining, there's the feeling

## [23:00]

of gosh, I have to buy this coin on Coinbase and take on the volatility, and even if my model's good, I might lose on just the volatility. But that hasn't been such a big deal for many of our users. Numero has been between like $10 and $20 for years. When it goes up, it's often for like some fashion reason in crypto. It hasn't dissuaded that many people. Also, when NMR started, there weren't stable coins at all. When we

## [23:30]

burn NMR, it's an operation on the blockchain that destroys the token. So, you wouldn't want to burn stable coins. But actually, at Numerocon, our recent conference, we announced for the first time that we're going to enable stable coin staking on Numera. This will be a way for new users to kind of get onboarded and start staking in a in a coin that they feel like it's much lower

## [24:00]

volatility than numer. But I think in the long run that will be a sort of onboarding step. You won't really be able to make as much money staking the stable coin as you will staking NMR. &gt;&gt; Can you talk a little bit about We glossed over this then so I want to make sure we do cover it. how the reward system actually works from the staking. So someone builds a model, there's a new epoch of submissions, they stake a

## [24:30]

certain amount of numer how does the payout system work? Yeah. So what you're uploading to Numera is your signal, which is kind of a CSV file with 6,000 predictions. Those 6,000 predictions are across the global equity universe. 6,000 stocks. You don't know what the stocks are because it's obiscated, but that's what you're submitting. And so what you're staking on is that this is going to be a good signal. It will have

## [25:00]

correlation with the subsequent 20-day residual returns of those stocks. So that's the first part which is what we call core. Do you have correlation with this future prices? But the other one which is actually more important is do you have orthogonal alpha over and above the meta model. Numerai already has the meta model like it's very good. It's one of the best users on numera often the best user. It's just the average of all

## [25:30]

the users. To be helpful to numera you actually have to be additive to that. So you have to have orthogonal alpha to the alpha we already have. So think how hard that is. It's like we already have all the sulfur. It's from all the people on Numera and you have to somehow be additive to that and that's what we call MMC meta model contribution. Are you additive to the system by having MMC that's the strongest way that your stake

## [26:00]

has a relationship to your performance. So your stake will grow if you pick predicted prices and if you have orthogonal alpha to add to NRAI. So both of those things are required and so yeah you might see you know after one month your stake is up 5% because you had some core and some MMC or if you had negative it'll be down 5% and some of your stake will get burned. So it's kind of simple once you get into it. &gt;&gt; How do you think that that floating reward system balances the number of

## [26:30]

models and participants and ultimately capital at risk within the system? Well, the main thing is to make sure great users who are adding alpha are earning a lot and that bad users are quitting. Even if they can't add to Neurai, they can submit without staking and play for fun, but we don't want them staking if they don't believe in their prospective performance. We're trying to actually efficiently allocate human capital too.

## [27:00]

Like if you are bad at Numeraai, we don't believe there's some reason for everybody in the world to learn about quant or something like that. We actually think it's a waste of talent. I personally believe there's actually way too much human capital in the finance industry. If we can give you a signal, yes, you're pretty good at data science, but you're not additive to what other people are doing and you quit. That's great. Music to my ears. you decided

## [27:30]

your efforts in the economy should go elsewhere in a world where there's so much kind of degen trading really bad expression of your life I think to just be frenetically looking at what to buy and so on coming to new I can give you the sense of gosh this is actually incredibly difficult to do properly that collects the great talent that can do it but also saves time of other people does numer to maintain a certain price level for or

## [28:00]

maybe better stated market cap to have the incentives work properly. One of the things that sort of comes to mind here is let's say you have someone who's incredibly value add to the ultimate unique alpha of the meta model and a whole bunch of parties that are not. The parties that are not see their stake burnt. The party that is sees their state grow, but they ultimately effectively corner the market and there's no way for them to sell out without destroying the value of their own numer. There's this interesting need

## [28:30]

of supply and demand. You need people who have to constantly coming into the game. The winners for them to cash out or actually see the true value of their numer. So the balance here really matters. How do you think about that? &gt;&gt; It's very liquid. When I'm pitching this to allocators, they often ask about numer has more liquidity than most stocks. It is very very highly traded and on a lot of different venues and one of the reasons is it's one of the first

## [29:00]

coins that was made on Ethereum. There's tens of thousands of holders and so on. So, it actually is quite a liquid market. And then I think if you're good at Numeraai, your earnings are so much higher than even if NMR fell 20% 30% or something while you were playing, your earnings per year can be hundreds of percent. Because we paying you based on how much you're pushing our track record to the maximum. &gt;&gt; All right, so we spent a lot of time talking about this staking system, but

## [29:30]

Numera is not the first or only crowdsourced hedge fund platform. And I know, you know, we're going to use crowdsource and air quotes here. Quantopian was another very well-known platform that has come and gone. It did not succeed where Numeriai has been successful. Why do you think Numera survived where others didn't? &gt;&gt; Well, I would also actually say, you know, Millennium is a crowdsourced hedge fund and they did succeed. There was

## [30:00]

something quite different about Quantopian. I think it was a little bit too early because it was pre-blockchain and pre-machine learning and so the models you would build on Quintopian would be like these kind of handcrafted rules like I'm going to buy I'm going to go long tech overnight and then I do this in Japan or whatever like you would be basically writing a handcoded algorithm which is not even what is like meant by algorithm anymore everybody

## [30:30]

means like learning algorithm where you learn from the data. That was always numeraized approach is like you go to the website, you download the data and you start modeling it however you want. Whereas Quantopian was can you handcode some rules in their Python interface without even seeing the data, run some back tests and get confident and you just can't. And then they didn't have staking. There was no skin in the game on Quantopian. And they even wrote a paper at one point that 99% of the community was overfitting. And I think

## [31:00]

newai might have had a community that was 99% overfitting if we didn't solve overfitting with staking. Those two things make it extremely different. And I actually don't think there's that much overlap in former Quantopian users and Numeriai users because Quantopian users were kind of quants. They were looking at things that a quant would look at. But on Numera, the only thing you're looking at is an obfiscated 2,000dimensional

## [31:30]

data object and it's no idea what it is. So it's just a different class of engineer that would join Nimri. So you have all these Numera players, they submit their models, their ranking of the 6,000 anonymized stocks. You have them submitting that with some sort of stake. And then Numera takes that and builds a stake weighted meta model. And that to me is a non-trivial decision. That decision to take all those

## [32:00]

underlying rankings or bets or however you want to put it and actually just sort of linearly stake weight them based on everyone's stake is one of many many many potential designs. one that it seems frankly simplistic relative to some of the other things you could do like ranking them based on their marginal contribution or something like that a little post hawk but tracking users over time. How did you come on using a simple stake weighted methodology?

## [32:30]

&gt;&gt; Yeah, many people have said well why don't you just use the best models but the best by what measure over the last 12 months they were the best. Well guess what you know sometimes those aren't going to be the best. In fact, they might be the worst in the subsequent 12 months. Stake waiting is clever because it's basically always prospective. It's always this group of people currently think they are going to have live performance and MMC going forward. That's always better. And then you say, well, why don't you wait by MMC? Well,

## [33:00]

guess what? The stakes, because people roll their stakes, they're constantly earning NMR into their stakes. It is weighted by NMC. The people with a million dollars of NMR who are staking won all of that NMR. They started with almost nothing and they won a million dollars worth of NMR on Numeraai. So they're already in a position to be a big waste. Suppose that they decide to cut their stake in half or by 80%. Do you really want to not cut along with

## [33:30]

them? No. Because they're saying something about their future. It is very robust and resilient and it's error correcting. If imagine the stakes are wrong and one guy is staking 10 times more than he should, well in a few months his steak will burn and he'll be staking the exact right amount he should. That's the thinking with stake waiting and it's very hard to beat. We have tried. We didn't think it would be the easiest thing would be the one that worked, but it definitely beats everything else. Once you have this meta

## [34:00]

model, how do you think about portfolio construction? specifically, how do you neutralize exposures to sectors and countries and currencies and common style factors while still harvesting the alpha within that meta model? &gt;&gt; So, because all of the signals are trained on these neutralized targets, there's very little factor exposure that the meta model wants to take on, but there might be some. I mean, there's no guarantee that there'll be zero. Maybe there's a 10% bet on momentum. Well, at

## [34:30]

Numerai internally, we have a team for risk and we will neutralize the meta model to every single thing that we care to neutralize, which is loads of things. And that will put the portfolio in a place that maximizes the expression of the meta model, but subject to no risks that we don't want to take. You've been doing this for many years now. 2023 was a standout year as a stress test to

## [35:00]

the system. It probably represented, and correct me if I'm wrong here, but I think it represented your your deepest draw down to date. Can you talk a little bit about that episode in hindsight? What do you think caused it? What were the lessons learned? &gt;&gt; It's interesting because 2023 maybe some people remember it as actually being kind of a calm period in this in stocks. things were going up I think whereas the bigger stress tests we had were actually 2020 where we did very well co and then 2021 was a meme stock rally where we did

## [35:30]

very well and then 2022 was a big crash in the market where we did very well but 2023 something did you know happen where we did particularly badly in the end in 2023 I think we're down about 16% for the year the volatility of the funds I guess when you have a new fund one of the challenges is especially when you're doing something brand new like Numera in the beginning we started with low leverage and low volatility maybe even two times leverage total and then we crept up to six with a higher volatility

## [36:00]

target so in that year where we made 16% negative return our volatility was 15% so it wasn't that crazy you're four years old you can have one standard deviation draw down by then maybe but it was still disappointing The biggest lessons there were at the time I think we thought well we're just going to work very very hard on making sure we have the best alphas. We're going to take big bets on the alpha and

## [36:30]

have high concentration. And so our portfolio at that time it was sometimes as little as 600 stocks which is quite small for a quant fund and the position sizes were high. That can work. It worked for us in 2022 when we made much more than 15%. And it worked in other times, but it just basically made the strategy quite vulnerable to down years. And the trouble is with this business is even if you have like one down year every five

## [37:00]

or something, people are really looking for like a holy grail investment product. And so they think if you have a down year, well then all your subsequent years are going to be down instead of saying, well, you've had one a down year and four, so 75% of your years are going to be up. there's really quite a lot of what have you done for me lately in the industry which is quite hard to grasp because it's not that rational but it is a thing and so this experience basically pushed us to be like well we can't be a

## [37:30]

good hedge fund we have to be the best we have to really really get incredibly good at risk and so we spent a lot of 2023 building much more advanced risk systems internally and if the targets And that led to our best year ever in 2024. It was a good lesson and I learned a lot about all kinds of things, but mainly leveling up internally and risk how

## [38:00]

important that is. Just an aside, if you look at the multistrategy platform world, you know, you might say it's it's all driven by the parts. Maybe it's not. You know, maybe it's actually driven by the risk team in the middle or something. and and that's a lesson you can always get in quant. Is it about the models or is it about the data or is it about the risk? And it's always be world flaws at everything. &gt;&gt; Can you talk a little bit about what some of those risk system levelups were? I know in our pre-call you mentioned specifically

## [38:30]

methods and approaches to diversification enforcement that caused some issues not having those in place in 2023 as you mentioned where sort of you were most concentrated you know have a lot more enforcement of diversification. Can you talk a little bit about that and maybe some other risk system enhancements that you put in place? &gt;&gt; One of the interesting things is how badly a portfolio that is neutral to all of the bar factors can do. I'm sure many of your listeners are following some of the stress in quant at the moment where

## [39:00]

these otherwise very knowledgeable and prestigious quant firms are doing incredibly badly and a lot of that is reliance on a risk model that's commonly used like a bar style risk model. When Numera had our down year of only down year, we were running completely neutral to all of the bar factors. there was nothing kind of wrong with the system. And one of our investors actually asked us, please send me the portfolio. I just

## [39:30]

want to check that this is neutral. And then he said back up completely, I can't believe you're doing so badly. So what is that? Well, it's crowding. Crowding, it's like you're holding a bunch of stuff that everybody else holds. And that makes things more dangerous than it seems from a risk model. Your draw down will be bigger than your volatility would suggest. What did Numera do? Well, a lot of the stuff I was telling you about earlier like MMC deciding to be really aggressive on MMC and be like

## [40:00]

look you might be correlated with the market but we want MMC which is uncorrelated from us and if you incentivize thousands of data scientists to make a model that is anti-crowding individual contributors are trying to be different then you're going to actually do a lot better in times of market stress. That's what we've seen totally in the past two years. That was one of the biggest lessons upweighting MMC being

## [40:30]

more less interested in growing the user base and more interested in making sure the individual alphas are very strong from each of the contributors. Running a fund live is very different than running a fund on paper and includes all sorts of things like transaction costs and capacity and fund governance and all those sorts of issues. What have you learned about bridging the gap between these theoretical paper strategies that are ranking stocks or providing these models

## [41:00]

on theoretical alpha versus taking that and turning it into real world implementation. Most naive example of my question would be someone could rank something on paper alpha but the reality is that alpha is not capturable after t cost. How do you make sure that they're providing you alpha signals that are really truly implementable alpha signals? In the beginning of numera I wasn't the best at this. Some of our alpha was oh well that's on small

## [41:30]

capsule names that you can't short and so on. But numeraise tournament got very strict on all of that. So actually in the past for example we had an 8,000 stock universe and we took it down to 6,000. So why is that? Well, we got much better short availability data, much better liquidity data and we realized that those bottom 2,000 sucks. We couldn't get a meaningful position in anyway. And so we took them out of the universe. So now when we take them out

## [42:00]

of the universe, none of the users are going to pick up on, oh, I can go long this tiny stock and make money. Well, the model never gets to learn that. When we take care of the universe, then the models will take care of themselves. That's the type of thing we've done year after year, improving our targets to make them neutral to more things and more tradable alpha. It's amazing how good you can get at that. The details really matter, but you can make your alpha really transfer to the portfolio.

## [42:30]

You mentioned you recently hosted Numercon and you had some pretty exciting announcements there. One of which that I caught was the launch of a new MCP that enables agentic model management. And this will be for anyone who is playing with model agents. This is an exciting of the times development. For those who maybe are not as at the vanguard of playing with the current state of LLMs and agentic models, this

## [43:00]

might not mean anything. It might sound like gibberish. So maybe we can start with a step back. What are you building? What are you providing? What's the new tool set unlock for model builders at Numera? &gt;&gt; One of the criticisms of Numeriai was maybe that well everybody knows the right model to use on a tabular data set. So maybe some of the older people would say well you just use linear regression you get a deterministic model and you know the coefficients and you can interpret the model and you use that. Okay. But the other people would

## [43:30]

say, well, you just use an XG boost or light GBM model because that's a very good model for tabular data. Numeraise said, what if it's not like what if the best model is actually all of the models put together with stake weighted meta model. The idea that there's always something better to do is always out there. So one of the things I found interesting when starting Numera is that many of the participants were working at what was called AutoML companies. So AutoML is you give us a data set and it

## [44:00]

can be kind of messy and stuff and we will figure out automatically what to do what's the best model for your particular data problem. And so you had these AutoML companies joining and actually using their AutoML systems which is doing all the feature transformations and then doing XG boost and all these different tricks and they would actually not do as well as the people. Maybe the people were using AutoML plus something else. So it's

## [44:30]

always a kind of race. But what happened at New Rukon is we decided there's kind of a new paradigm of AutoML that developed and I would say it's in November of last year that this started to get interesting which is can you make an agent do AutoML or really make an AI scientist that has access to numericized data understands different peculiarities

## [45:00]

of the data understands how to do a walk forward cross validation and if you could have the scaffolding set up for that then you would really just get out of the way of AI. We see it as a gift from God that Anthropic is investing so much money into their models and OpenAI investing so much in their models and basically giving it to all of Numera users for the low cost. Every Numar user is now like 100 IQ points higher and they were already very high. Now they

## [45:30]

can actually make a gent workflows that do every layer of their work for them and then run 10,000 experiments in parallel. Who knows what could happen. So the release is actually probably more about this file we released called skills.md than it is about the MCP server which is just to interact with a kind of API. But the skills at MD defines how numerive

## [46:00]

would do research ourselves. So it's got everything we know about how to do good data science. The problem it solves is if you point say Claude or OpenAI at numericized data right now, it will mess up somewhere. They won't realize that the data is actually time series or something. it'll just pretend all the rows can be used interchangeably when actually there's a time dimension. And so there's all these little mistakes

## [46:30]

it'll make, but it's not because it's dumb. It's just because it doesn't know the problem very well. And we've encoded the problem into this skills MD file. So now you can kind of with three lines of code have an agent start attacking the problem and not make any mistakes. And so the one example we gave, the agent goes for about 3 days before completing its work. So, you're really just doing nothing for three days and then out comes a model that's probably really strong on the

## [47:00]

leaderboard. It's really the future. It's like singularity moment for Numeraai. We've set up Numeraai to be for this moment and the level of intelligence we're seeing coming in is amazing. &gt;&gt; That's really exciting stuff. You know, when I take a big step back and I think about Numeraay, I think about sort of like there's five pillars. And I apologize if this is overly simplistic, but I sort of think of it as the data model development, distributed model development, which this agentic

## [47:30]

opportunity is a major step forward in the model development. Then you have the meta model, the risk management, and then finally the actual execution. To speak nothing of actually the fund administration and all that, I'm going to sweep that aside. But these are sort of five big pillars. And we talked about advancements in the model development side with the adoption of AI agents. We've talked about the construction of the meta model and staking. We've talked about changes [snorts] to risk management. We haven't talked about

## [48:00]

execution yet. But one of the big things we haven't talked about is data. And we sort of glossed over, okay, there is some data and it's offiscated. How do you think about data advancements as you move forward incorporating new data and the limits of how much data is ultimately useful or is more data now a potential as you unlock this sort of agentic process? Data is really really important and we've always just gone ahead and onboarded as much data as we could but we also are smaller team. We

## [48:30]

don't really want to be 300 400 people. So we're like 20 people. So a lot of what we did was build data onboarding automation. Think about like agents are onboarding our data. You get a trial with a data vendor and then the AI figures out is this data actually additive. Internally all of this is happening at Numera as well with aentic coding. But one of the most exciting things is getting access to data on the internet. So one of the projects we have

## [49:00]

is called Numeraai predictive LLM and it takes the kind of brain of an LLM an open source LLM and then it reengineers the brain of it and says you know currently you can do things like write poetry and do math and so on. We just want to use your brain to predict stocks based on news. So input is news and the output is a prediction of where the stock's going in the future. And this predictive LLM, we can generate features

## [49:30]

that are completely new and orthogonal from internetbased text data. So that's a very exciting part of it as well. And that really shows you where we are. We are not Kaggle for hedge funds or something like that. We are now like in a whole new phase of the company where agents are coding the internal code. Numerai users are using agents and then

## [50:00]

we are creating data from LLM's reading the whole internet. So it's getting to the point of like wow this is what I always hoped for and that's why it's an exciting time at Numera. Want to talk a little bit about packaging here. In our pre-call we had a conversation where you were talking about the delivery mechanism with which investors can get access to Numera and historically it's been in a long short market neutral

## [50:30]

sector neutral industry neutral factor neutral hedge fund classic equity market neutral hedge fund. One of the things you're currently thinking about is a portable alpha implementation. So without maybe giving too much away and I know there's obviously regulatory constraints around all this. How are you thinking about the vision of how Numeriai evolves from here at Numercon we released a new fund called Numeri Singularity and Numeri Singularity is just long global equities and long

## [51:00]

Numerize alpha at the same time. Also known as return stacking. you might be familiar, but it really is a very, very good match. And one of the things I always find annoying, and maybe this is dull, but people say, "Oh, you only had 9% alpha last year. You lost to the S&amp;P." And I'm like, "No, no, no, no, no, no. All of that 9% is beating the S&amp;P. You just have to package it that way if you want it that way." We decided, let's make it on global equities. Just because our alpha is orthogonal to the world

## [51:30]

doesn't mean we don't believe in the world the global equity market. That fund launched just a couple of days ago. So I'm the only investor just to get started. But it is really exciting to finally have that out because I think there's a perception that if you're building a market neutral fund, you must be really negative on the market. But actually the market portfolio is amazing. It's like my favorite thing. One of the things I don't like is that people call buying the S&amp;P passive

## [52:00]

investing because it really hides the ball. Um, in reality, it's actually you got 500 of the world's best CEOs to actively manage your capital all day, every day. And by the way, they have like hundreds and hundreds of thousands of the top talent in the world working for them. So why do you think the market portfolio is boring? That's almost sci-fi level amazing. So, I like the market portfolio and it's a perfect thing to blend with Numeriai because

## [52:30]

even if you look at the historical performance, it's like, okay, when did Numera do badly? Well, 2023 was our bad year. Okay, guess what? The market went up a lot that year. If you stack them, it makes for a much nicer, smoother return path and and much lower draw down. &gt;&gt; Well, congratulations on that launch. I'm certainly a proponent of portable alpha and return stacking. So, it's exciting to hear that you got that out the door. I want to end this conversation with the same question I have asked my guests consistently across

## [53:00]

this season, and it's outside the realm of of all the questions we've had here, and it is outside of work, outside of Numeraai. What is something that you are incredibly passionate about today or or even obsessed with? This could be an idea. It could be some sort of media show. It could be something you're reading. It could be something from history or just an idea that's really grabbed a hold of you. What is something that you are obsessed with and passionate about today? One thing I've

## [53:30]

been thinking about a lot lately is time itself. Maybe it's from being an investor, but a return you someone made 20%. It's like, well, it's return over time. And so the time thing is like what you're doing as well. Part of me is also surprised at how many of the things that I've imagined have come true in 2015, thinking about Ethereum and AI. And then

## [54:00]

now I look at the president of the United States talking about Ethereum and AI every day or something. It's peculiar. kind of flies in the face of like fooled by randomness or something where it's like yeah you had this perception that you were good at predicting the future but maybe you were just lucky and you won't be able to do it again and so on and so that feeling I think that time is sometimes I think everything has already happened we are being pulled towards a future that can

## [54:30]

be known up front is like the opposite of what a quant should say but sometimes I to question that. And I think people do think that way. There's destiny thinking like Elon Musk's destiny is to be successful and then humankind is imagining that and then making it true. Hyperstition. There's also like well you can imagine you're going to have a great night at the casino and you come home empty-handed. So that's more often than not for me. Richard, this has been an

## [55:00]

absolute pleasure. Thank you so much for taking the time and walking me and and the listeners through Numeriiz Design. I think there's so many interesting takeaways here for everyone who's running their own internal models to the major pod shops. I I think there's a lot of really interesting things you're on the cutting edge of. So, I really appreciate you taking the time to walk us through it. &gt;&gt; Yeah, thank you so much for having me.
