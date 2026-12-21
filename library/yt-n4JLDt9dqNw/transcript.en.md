# Flirting with Models — Ori Ben-Akiva - Preparing for the Next Quant Winter (S8E2)

**Source**: https://www.youtube.com/watch?v=n4JLDt9dqNw  
**Speakers**: Corey Hoffstein × Ori Ben-Akiva  
**Caption source**: YouTube English original auto-captions (en-orig)  
**Last timestamp**: 50:44  
**Chunks**: 98 (~30s each)  
**Total words**: 8,977 (whitespace-separated, including turn markers)

> Automatic captions may mishear names and technical terms. Use the timestamps to check the recording.

---

## [0:01]

All right, Ori, are you ready? >> Sounds good. >> All right. 3 2 1 let's jam. Hello and welcome everyone. I'm Corey Hoffstein, and this is Flirting with Models, the podcast that pulls back the curtain to discover the human factor behind the quantitative strategy. >> Corey Hoffstein is the co-founder and chief investment officer of Newfound Research. Due to industry regulations, he will not discuss any of Newfound Research's funds on this podcast. All opinions expressed by podcast

## [0:33]

participants are solely their own opinion and do not reflect the opinion of Newfound Research. This podcast is for informational purposes only and should not be relied upon as a basis for investment decisions. Clients of Newfound Research may maintain positions in securities discussed in this podcast. For more information, visit thinknewfound.com. >> In this episode, I speak with Ori Ben-Akiva, director of core and total return within systematic at Man. Ori joined Numeric in the late 1990s when it

## [1:03]

was roughly a 20-person firm running mostly market neutral strategies. That gave him a front row seat to the rise of quant equity and to some of its most painful stretches, none more so than the quant winter of 2018 through 2020. That winter is the subject of Ori's recent paper, which asks how much of systematic equity manager's active return was really just generic factor exposure and how that reliance changed before, during, and after the winter period. The paper doesn't spare Man Numeric, and

## [1:35]

neither do we. We dig into what worked, what didn't, why Ori's team changed course rather than ride out the pain, and whether they're now near zero factor exposure means what it appears to mean. But leaving generic factors behind is easier said than done. A concentrated index tightens the long only constraint. Tracking error targets can be hard to hit without factor bets, so we explore whether active extension offers way out. All of which raises the question in the paper's title, Who's Ready for the Next

## [2:06]

Quant Winter? Please enjoy my conversation with Ori Ben-Akiva. Ori, welcome to the show. Thank you for joining me. Excited to have you here. Before we got started, we were talking about the craziness in markets, and I don't enjoy making these point in time, but I should acknowledge for someone going to be talking about quant equity strategies, I'm sure the current market environment is a great stress scenario of what's happening in quant equity strategies for anyone who's running them today. I don't know if you want to add a little color there before we launch into

## [2:36]

what the meat of the topic is going to be. >> Yes, it's definitely been an interesting environment for various quant models and definitely put to test the diversification of quant models over this timeframe and highlighted the need for being diversified across your suite of models and your risk management to navigate these really severe inflections in market sentiment. And of course, as we discussed this morning, we have another inflection that might be pivoting the market back towards more of a pro AI perspective. So just highlights

## [3:07]

the importance of being thoughtful about your portfolio construction, your risk management, and your research process to consistently identify new and idiosyncratic alpha sources. >> Yeah, we got to see who truly was neutral to the CEO infidelity factor and then now who's neutral to the CEO reinstatement factor. We'll see how it all plays out over the next couple weeks. Well, look, you joined Man Numeric back in 1999 when the firm was just probably about 20 people running mostly market neutral strategies, if I

## [3:38]

have my history correct. And you've been in that seat able to watch quant equity really evolve ever since. And this has been a period of massive, almost Cambrian explosion of the techniques and ideas in quant equity. From your seat, how has systematic investing changed over that time? And I'd love maybe you could frame that answer particularly relative to how you've seen the evolution of discretionary peers. >> It's definitely been a significant evolution over those now almost 30 years

## [4:08]

that I've been a part of Man Numeric. When I joined in the late '90s, we were a very small firm, very casual. I used to come into the office in shorts and flip-flops. Those days are behind me. And quant investing was really focused on a small subset of ideas, primarily value, momentum, and then later, after some accounting scandals, the concept of some quality measures were brought into the mix as well. And ultimately, these were combined and applied in a rules-based approach to constructing portfolios. And now, 30 years later,

## [4:41]

these concepts still matter. They're still relevant to most quant approaches, but what's really changed is just the amount of information we can access, the capabilities we have to interpret that information, and then the breadth of portfolios we can build for our client base. We can really learn a lot these days about a company well beyond traditional financial statement analysis. We can use more sophisticated models, and then ultimately, we can tailor portfolios quite specifically to what clients actually need. And so today, I would say

## [5:11]

that when talking about quant, you have to be careful to note that just because they're both quantitative approaches or that we're all using some similar concepts, there is quite a breadth of differentiation that you can see across quantitative investors. And then one of the other things that's been interesting is sort of this evolution between how people think about quant in relation to more discretionary approaches. And clearly, we've been through a period recently where for quite apparent structural reasons, discretionary approaches have struggled in comparison.

## [5:42]

But that doesn't necessarily mean that going forward that the environment might be more favorable for those approaches. So I do think there's quite an opportunity still to see diversification across discretionary and quant-based approaches, but from a gap in terms of skill. So one of the benefits historically around discretionary approaches is that the ability to really dive into the nuance and details of companies to an extent that quant approaches haven't been able to really replicate historically. But now with the proliferation of alternative data and

## [6:13]

new data science techniques, it feels like we are on the precipice of a world in which quant approaches can really materially narrow that skill gap quite significantly. But even with that said, there's still a benefit to probably having exposure to both in your process. In fact, in our first quant Renaissance paper that we published, we highlighted the relatively low correlation between quants and discretionary managers in comparison to the correlation on quant managers and why that from an allocator's perspective could be quite attractive. And while today it seems

## [6:45]

everyone wants to talk quant, it was really only about seven years ago where the only thing people wanted to talk about was high conviction concentrated portfolio. >> Well, talking about what happened seven years ago, maybe this is one of those case that narrative chases price. In this episode, we're going to talk about the quant winter of 2018 through 2022, which talking about seven years ago, that falls right smack dab there. It's feeling more like history than present day. This was one of those really traumatic periods, I think, that quants went through. When something really traumatic happens in the industry, we

## [7:16]

tend to give it a name, and we've called it the quant winter. For those who aren't in the quant equity space, or maybe I'm realizing now this is starting to become history, those who are entering their career today who didn't live through it, can you share a little bit about what happened and why it hit systematic equity managers so hard? >> Your comment actually reminded me that in 2007, there was this event called the quant crisis, which was just this coming off the TMT bubble time frame, which was also difficult for many value-oriented quant strategies. And in fact, most people that I work with today have no

## [7:47]

idea what the quant crisis is. And in fact, if you looked at historical monthly returns, you would not even know that something occurred at that time frame. But yeah, the quant winter was a period from approximately the second half of 2018 through the end of 2020 when a lot of our traditional quant approaches really struggled. And what really sparked that time frame was a really significant shift in sentiment in the second half of 2018 where we saw the effects of trade tensions and early trade war activity culminate in a really

## [8:18]

significant sell-off in late 2018, which ultimately led to the Federal Reserve pivoting and cutting rates in 2019. And that was a pretty significant departure to the tightening environment we were in in early 2018. So that really sparked a period during which most quant approaches really struggled the second half of 2018 and then when the Federal Reserve started cutting rates, helped fuel a really substantial growth-led market that was particularly tough for value-based approaches.

## [8:48]

And then that fueled to the fire was the COVID pandemic and the stimulus measures that were introduced that further brought an emphasis from an investor's perspective, duration plays and growth ultimately. What this highlighted was some of the limitations of more traditional quant approaches, which is that they tend to exhibit really two features that are problematic. One is time-varying macro sensitivity and then also potential crowding risk. And crowding risk not just from a narrow quant lens, but potentially from a broader market perspective. And so

## [9:21]

factors that over time look quite diversifying and can then in a period of stress all react the same way because of a shift in market sentiment. And then also as a result, managers that can look different going into that time frame can end up looking like they take very similar risks. And this was something that we explored extensively in our second paper in that Quant Renaissance series where we highlighted that if you looked in the quant winter time frame,

## [9:52]

that the macro factors explained more than half the variation in quant manager returns at that points during that time frame. And that's in contrast to the analysis we did in our third part of the paper, where we focus more on explaining manager returns. But they really do highlight similar risks, which are that in these periods of stress, that the diversification that you perceive to have across your manager set can disappear at the point in time when which you need it most. And

## [10:23]

so for us, the real takeaway as part of a broader soul searching process was really that it wasn't so much that traditional factors were dead, and in fact, since that time frame, they've had a really substantial resurgence. It's just that even though you have a really sound long-term economic rationale for why these things should work over time, it does not necessarily insulate you from the risk of a multi-year drawdown, which can be further exacerbated if the market itself is leaning in the same direction. >> Well, I want to spend the majority of

## [10:54]

the rest of this interview talking about your third paper in this series, and it's called the Quant Renaissance. You've got part one, part two, and part three. Part three is titled, Who's Ready for the Next Winter? Which is maybe going to give PTSD to anyone who lived through the first winter. But in this paper, you looked at what we'll call benchmarked core systematic equity managers. These were essentially, and correct me if I'm wrong here, but long only portfolios that you're going to measure against the MSCI World as a benchmark, and you looked at them before, during, and after the

## [11:25]

winter. And before we get to what you found, what I want to tee this up with is, what was the fundamental question that the research was trying to answer, and how did you set up the analysis to pursue that question? >> As we explored in the first few papers, we were one, interested in exploring what had led to the significant rebound in quant based approaches post quant winter, and then get a better understanding of what have been the drivers of underperformance in prior

## [11:56]

periods of quant stress. And we highlight things like the real explosion in availability of new alternative data, as well as advances in machine learning and then more recently LLMs, etc. In the third part of the series, we had heard from many that there is this perception that quants are all doing similar research, talking in very similar terms. Everyone's talking about more idiosyncratic alpha, and we wanted to test whether managers themselves had

## [12:27]

really changed, and we thought we could see some evidence of that through doing some analysis on actual returns over these three time frames that we isolated. So we looked at the monthly gross active returns for global quant equity products that were benchmarked to the MSCI World, and we then made sure to clean that universe down by excluding style specific labeled products, which would confound the analysis. We also made sure that there was some constraints on AUM

## [12:59]

and tracking error screens to make sure that apples to apples comparison was being done here. And then we just simply regressed each manager's returns against nine bar styles to get a sense of how significant those styles were in explaining that those return histories. And then for simplicity, we took the amount of the return that could be explained by these standard style factors and referred to those as the factor component and call it style. And then anything outside of

## [13:29]

that would be viewed as being manager specific skill. And so from this analysis, what you end up with is a number the adjusted R squared, which effectively tells you how much of the variation returns those factors explain. And then the intercept of that analysis will then estimate the return left for that manager after accounting for those exposures to those styles. And we specifically focused in on the three time frames of 2010 to 17, the 2018 to 20 quant winter, and then the rebound since then from 2021 onwards. And then

## [14:01]

we further compared numeric against the 20 largest managers in this universe and ultimately just wanted to see does the analysis support what we hear anecdotally, which is that all managers are evolving in similar ways. >> So I'm >> what did you ultimately find here, particularly about the industry's reliance on these generic factors and how that changed pre, during and post the winter period? >> There was definitely some very evident patterns that emerged. For example, we did see that factor dependence fell as

## [14:33]

managers diversified with the rolling three year median R squared reaching about 15% in the mid 2010s. So earlier in the period, much higher, then declined some as managers were able to diversify some. It also could be conditional somewhat on the factor volatility of the environment during that time frame. But then during the quant winter, materially it rose to above 40% as you got into that quant winter time frame and since then has come down to around 28%. And what really stood out is that during the quant

## [15:05]

winter time frame, roughly a quarter of the managers had R squared above 50%. So quite significant factor dependence. And then afterwards, that fell to about 5%. So quite a material shift. But one thing that stood out, because this is what we are truly curious about, is that not everyone changed equally. So for example, with value, the universe wide loading was around one at the winter peak and today it's roughly about 0.4. But in contrast, momentum remained smaller, although it remained a persistent tilt, it was smaller in

## [15:37]

comparison. But this again, you shaft with the consideration of the relative volatilities, meaning that momentum is generally a higher volatility factor. And so what we can't tell from just looking at this return based approach is what led to managers ending up in this place. We don't have insight into the decision process that they undertook to get where they are today. We can't tell for example, if this is the deliberate factor positioning, is it coming through their various alpha factors, their constraints that they put on the portfolio, any risk management.

## [16:09]

Those are things that we can't shed light on, but what we can highlight is that we can definitely measure the dependence of their returns on factors and that is telling in many ways. >> So I want to talk about the numbers for a second because you mentioned at the peak of the winter, median R squared was only a little above 40%, and for most of the sample, it was lower. So for the typical manager, the nine bar factors were explaining less than half of the variation in active returns. How do you

## [16:40]

think about what the rest of that variation is and how confident are you that it reflects skill rather than just maybe factors that you weren't capturing with the core nine? >> So I guess I would start by saying about 40% is actually a pretty significant number because these are portfolios that are diversified across stocks, sectors, countries, etc. that take relatively modest active positions at the single stock level. So if these nine generic factors explain more than 40% of their

## [17:11]

active return variation, that's quite meaningful. But what could be the rest? Some of it could be company specific insights and alpha models, more asyncratic alpha sources. Some of it could be sector or country bets. Some of it could be more time varying style timing that is part of the process. And then I think you have to incorporate concepts like benchmark effects that drive a lot of the portfolio capital allocation for long only strategies. Transaction costs and other real world frictions can

## [17:42]

contribute to that. And then ultimately, some of it's just noise. So some of it may be skill, but I think it's important to note that unexplained by these nine factors doesn't necessarily imply proven skill. And ultimately, it's not the residual part that really matters, it's the regression intercept that really tells you what is the residual alpha of that manager. >> Let's turn the lens on Man Numeric, which appeared in the paper alongside the 20 largest managers, which I thought was a fantastic exercise in transparency. During this winter period, your factor

## [18:14]

dependence climbed to the top of the peer group and your residual alpha fell to the bottom. I want to be a little careful my wording. I don't want to say anything necessarily broke during that period or anything like that. What changed internally or what was happening internally such that you had that experience, such that your factor exposure seemed to climb more than the peers and your residual alpha seemed to decline more precipitously? >> Those are empirics that we own, and I think the real uncomfortable answer on some level is that we were just less diversified than we thought. Our value

## [18:45]

loading, which was about 1.4 prior to the winter, rose quite significantly during it, and our R squared as a result peaked around 55% and the estimated residual alpha that you highlighted hit a minus 4% annualized that is worse in that rolling analysis. And so historically, we had a process that definitely benefited materially during periods where there was a tailwind to factors and then on the flip side of that struggled when they were out of favor. And what we ultimately thought of as our

## [19:16]

investment edge turned out to be far more sensitive to economic regimes and ultimately also more crowded than I think we had realized. And in that really highlighted to us a need to further evolve when it came to how we thought about in terms of model allocation. Because one thing that I can say is that in terms of seeking out idiosyncratic alpha, that's something that really started out at Numeric in the 2008, 2009 timeframe when we realized the imperative to diversify. And what we fail to account for unfortunately with the benefit of

## [19:47]

hindsight is making sure that that diversification came through and was realized in the portfolio during periods of stress. So, we ultimately learned a very valuable lesson in terms of thinking of the world through the lens of a risk budgeting based approach, and recognizing also that something that appears to be a modest looking exposure doesn't necessarily imply a modest level of risk in the portfolio, because that can be quite sensitive to the factor's volatility and its covariance with other parts of the process. So ultimately, I'd

## [20:17]

say we learned a valuable lesson in portfolio diversification, specifically alpha diversification, and not necessarily a view that traditional based factors are broken or irrelevant. We think actually those are still quite relevant to a quantitative approach, but in a measured based measured approach going forward. And so, ultimately, we took the approach of revisiting how we allocate to the models in a way that targeted a specific risk budget that tried to balance between more traditional alpha sources and idiosyncratic ones to build a portfolio

## [20:49]

approach that exhibits a wider level of regime resiliency than you would typically get from a more traditional factor based approach. >> One of the arguments that the paper makes is that this return based lens that you use in the paper can separate skill from style in advance rather than after the fact. I want to contrast that with the fact that before the winter, main numerics R squared was in line with its peers and its residual alpha was above the median. So that returns based lens wouldn't have obviously flagged you

## [21:21]

before the winter is necessarily having, again, I want to be careful using this phrasing here, but something wrong. In your opinion, what would a truly forward looking version of this analysis need to look at to again create that separation between skill and style that's useful for managing risk going into a period like this quant winter? >> That's a very fair challenge and as you mentioned, before the winter, our R squared was broadly in line with our larger peers and on the flip side, our residual alpha was above their median.

## [21:52]

So that would imply a very positive positioning, but those two numbers alone wouldn't have given you any sort of pause in terms of allocating to these strategies. And ultimately high factor dependence doesn't necessarily imply poor returns. Factors can be rewarded extremely well and we've seen that first hand over the last five plus years now. So more from a forward looking perspective is what could undermine that? When will the regime change? And more importantly, what happens to the process if it does? So I look to combine the return analysis

## [22:24]

with more of a current holdings based factor and macro risk contribution crowding stress test to see how that would respond in different volatility environments, correlation environments and liquidity stress. And ultimately want to see and know what's building in the portfolio and not just look back three years and see what's explained returns over that time frame. So we actually do quite a lot of internal stress testing of our portfolios and forward looking views on risks in the portfolios, including how's the portfolio exposed to AI theme? And

## [22:55]

that's something we've been pondering and trying to measure actively now for much of the last year. And then how do you actually act on all this is really about trying to build out more differentiated return sources. Think about being very thoughtful and deliberate in terms of how you combine them and do so in a way that is less dependent on a specific type of regime. It's not likely that one can build an investment process that is completely agnostic to regimes and market environments. That's just probably

## [23:25]

unfeasible, but there is the opportunity to build more resilience into portfolios that they've exhibited historically specific quant portfolios. So for example, one thing that we've introduced into our process, another component of our stock selection capabilities is more dynamic based models, models that try to time certain things. And that's done not in terms of trying to replace diversification through risk budgeting, but to complement it. And ultimately what we're trying to achieve here is just to build resilience into our process, which we can control as opposed

## [23:56]

to trying to predict the future, which is nearly impossible. >> Well, you've started to talk about some of these ideas already, and I'll just ask the question right on the nose, because the paper describes some of the process that Man Numeric went through in reshaping its internal process in the years around the winter: diversifying your alpha sources and moving from the static to dynamic factor weight models. So maybe you could talk about what those changes involved in practice. Not so much what did you actually do, but how

## [24:27]

do you get the team on board with these ideas? What does this operationally require? How do you get the firm motivated to make these rather drastic changes during a period where I think there's a lot of impetus to just say, well, just hold on. Let's just survive through this because if we make the change at the exact wrong time, man, we took it on the chin on the way down and we're not going to capture the recovery. >> These types of changes are never easy and the timing is never ideal. But I think to some extent, we did view the need to evolve as existential. We didn't

## [24:57]

think this was something we had a choice on. We felt very strongly that we needed to evolve and reshape our research process to focus on new diversifying alpha sources that we thought would be differentiating in future market environments. And so it really was a focus on finding broader alpha sources, moving beyond traditional financial data. And really this started way back in 2008. This was in a response to the quant winter. In fact, from a quant winter perspective, very little impact in terms of how we thought about

## [25:28]

research, more so just how we thought about allocating to research in our process in a way that achieved a different, more resilient outcome. So we heavily expanded our use of alternative data models across regions and market capitalization. We expanded on our use of machine learning and now LLMs. In the first paper, we documented at that time a near tripling in the model count of these types of approaches and that has since then probably doubled from that point. But ultimately, it's not just about is this new? The question

## [25:58]

is actually more about whether this actually diversifies our process. And so we've looked at the correlation between our current alpha model today to the pre-winter version that we were running at that point in time and the correlation is roughly 40 to 50%. And we have an objective internally where we try to achieve about 10% new ideas into the process annually. So that effort on innovation is something that is really a key part of our firm culture and I expect to continue into the future as we aim to maintain our competitive

## [26:30]

edge. And like you said, these changes are very hard to time. And to some extent, I'm sure that evolving our model allocation process around the end of 2020 to 2022 time frame to diversify away from traditional factors in a period where traditional factors had a tailwind, the timing on that might not have been ideal. But in terms of setting ourselves up in our process to deliver consistency of outcomes going forward in whatever the next quant event will be in the future, that puts us in a very strong position. The other thing that we

## [27:01]

have been bringing more emphasis on from a research perspective is just being more dynamic, being more nimble. And so rather than purely relying on a fixed based approach to the various models in our process, use some more machine learning based approaches, more macro informed based approaches to understand how the relationships of different factors and models can evolve over time and bring a bit of a dynamic element to our stock selection capabilities. And then third, and probably most important, is that we just made resilience an actual objective, a design goal of our

## [27:33]

process. And you know, as much as innovation is a big part of our culture, resilience is also becoming one as well. And that informs how we think about research, that informs how we think about allocating and monitoring the risk budget in our portfolios, and I think that will further drive that approach going forward. >> I wanted to spend a minute on that dynamism. Another way of potentially calling it, correct me if I'm wrong on this, is there's an element of factor timing to what you're doing. And there's always this tradeoff with timing against the inherent diversification that's

## [28:05]

available in a portfolio. And the more diversification you have, the higher the hurdle rate that timing has to overcome to be able to add to your information ratio. Why did you guys pursue that approach? What was the evidence you saw as that being potentially additive to just focusing on enhancing the number of models you were using, enhancing your data sources and just relying more on diversification itself? >> So I would start by saying that we do have dynamic models as part of our process, but what we don't currently do is a dynamic model allocation process

## [28:36]

from a top-down perspective. So we still take a very long-term perspective of what is the optimal allocation to our various alpha signals that delivers the risk return profile we're looking to deliver to clients over the broadest set of market environments. But what we have found is that there are many time frames that we've seen where some of the more fundamental economically causal parts of our process are less effective and during which those time frames, some more dynamic based models or models that

## [29:06]

try to capture less observable patterns and factor payoffs can be quite diversifying and beneficial. So think of it from the perspective to build more resilience into our process, we have to build the types of models that can shine in periods during when potentially so say fundamentals are out of favor and investors are focused on very narrow feature sets of companies that drive returns. So it's really all just part of a broader movement towards building diversification and then ultimately to your point, done so through more of a bottom up allocation to those dynamic

## [29:37]

models such as an aggregate that the portfolios themselves still exhibit quite a bit of stability in terms of their profile and don't shift dramatically one way or the other at the expense of diversification. >> That colors my next question, but I want to ask it anyway because I do think it is important as it relates to the analysis presented in the paper. After making these changes, you're rolling R squared against the bar of factors has fallen close to zero and pretty stably close to zero. But a regression estimate on a single factor loading for each manager in each

## [30:07]

window is going to lead to an issue when you have dynamic factor loadings. If in the first half of the period you load positively on value, in the second half of the period you load negatively on value, your full period exposure might look like nothing on value. And knowing that you've moved to this dynamic macro, aware factor selection, and again, that might be overstating it a little I'm curious: from your perspective, do you see the regression that's fallen out with the near zero exposure to those factor loadings being something that's more structural, or is that potentially

## [30:39]

that analysis being skewed numerically by those dynamic factor loadings? Is it the absence of factor loadings or is it that the factor loadings are dynamic? >> So in the numeric specific case, this is largely a new feature of the way we allocate to the models in our process to constrain the amount of factor risk that we take. And so the expectation going forward would be that the R squared analysis would be return something quite low for numeric portfolios. But in the

## [31:10]

context of a manager that actually times factors more aggressively in their portfolios, that could be somewhat confounded by this analysis because effectively this static regression based approach really can't distinguish between a small average exposure from an exposure that might change over time and be quite significant at various points in time. So if you time factors successfully, some of that return will show up in the intercept. So it'll look like you have a relatively low R

## [31:41]

squared, but it doesn't necessarily mean that you have no factor exposure. So in our context, for example, our value beta for example, has basically dropped by 75% from where it was at the peak of the quant winter. And then that coupled with some dynamic selection will really impact what this analysis captures. And you could definitely argue that factor timing itself is in itself a skill and you can do so successfully. It is a significant skill and it can be quite idiosyncratic. Even though from an R squared perspective, it looks like you have significant factors that a factor

## [32:12]

exposure that explained returns, it's still much more idiosyncratic than static factor tilts in your process. But as we've discussed earlier, these factors tend to be somewhat mean reverting. They can be subject to inflection, subject to economic regimes and timing all of that is quite challenging. So ultimately time will tell what that will mean in terms of differentiate outcomes going forward. But over the last five years, it's probably been a pretty healthy environment to either have static factor tilts or dynamic factor timing as well given the backdrop. >> The paper found that before the winter,

## [32:45]

the most factor dependent managers were the smaller ones by AUM, but that flipped during the winter and the largest managers have actually stayed the most factor driven ever since. And I think this might suggest that as asset grows, managers end up getting pushed towards more liquid high capacity generic factors. Mann is one of these larger managers in the peer group. And I'm curious, given that potential capacity constraint that you can run into while trying to avoid the generic factors, where are your capacity limits

## [33:17]

and how do you continue to grow at scale without getting pushed back towards the generic factors? >> So we observe in our own analysis and research that assets under management can really materially impact the types of portfolios that you can construct because things like transaction costs and rebalance frequency are all going to be impacted by assets under management. And so as your assets under management go up, even what appears to be on paper

## [33:48]

a diversified model set might start gravitating towards lower turnover stickier alpha models, which often feature value and quality type characteristics, for example. So one of the things that we are diligent about when we think about capacity limits is to think of it in the context of at capacity, our strategy should reflect the same level of diversification and risk adjusted return expectations as it does when we're running it at far lower

## [34:19]

assets under management. And too often what appears to happen in this industry is that what looks a certain way when you're running it at lower AUM can evolve quite dramatically as assets come into the strategy. And so I think that's a discipline that we have exhibited really since the firm's founding. We've always been very focused on capacity management. It's something that we monitor and measure very actively. And when we did this analysis in the third paper, one of the things we wanted to see is whether our

## [34:50]

belief was that assets under management would have some bearing on the R squared of managers. And that did turn out to be the case, that on average, the larger managers exhibited a higher level of factor dependence as we would have predicted. And I think that reflects that there are more limitations on larger AUM managers in terms of what they can express in their portfolios from an alpha diversification perspective; meaning, leaning more into factors which are cheaper to trade, and

## [35:20]

less exposure to more idiosyncratic alpha sources, which often have higher turnover profiles and, in some cases, require one to be more aggressive in terms of the portfolio implementation. >> One of the things that has changed dramatically since the quant winter is the benchmark itself. And a lot of this paper focused on long only investing. And under that constraint, when we look at a benchmark that's getting increasingly concentrated in the top names, underweighting stocks to their

## [35:51]

lower limit of zero has less and less of an impact unless you're talking about those bigger names. And so, that constraint of either being forced to underweight the big tech names and what that has to do in terms of your factor loadings, or just the difficulty in finding space to introduce novel bets into a long only portfolio, is a bit of a novel constraint that a lot of active managers are pushing up against in the mid 2020s. How much active skill do you think potentially gets lost to this constraint? And what risks does it force

## [36:22]

you to take that you might not otherwise choose to take? >> The level of concentration these days is quite material, and depending on the type of approach that you take, but generally speaking, for quant strategies, there is a benchmark as part of the portfolio construction optimization process, which has had some material impact on things like active share and some of the flexibility that these long-only portfolios can exhibit. So, specifically from the numeric perspective, generally speaking, our

## [36:52]

portfolios exhibit far lower active shares today than they did seven years ago, and really not a result of any change in process, but purely just a reflection of the fact that we typically like to constrain the capitalization profile of our portfolios to be in line with that the benchmark. Similarly, we tend to constrain our sector, industry, and country constraints to that to be in line with the benchmark. And those constraints in this type of environment require a significant level of what I would call risk mitigation capital to build that optimal portfolio.

## [37:23]

So ultimately, the only way to solve for that and maintain similar levels of tracking error, for example, today would be to take potentially uncompensated style biases. You could run a portfolio that exhibits a material mid-cap bias. You could take more material sector, country, and industry bets relative to the benchmark. But those are all tilts that might have less conviction in their return expectation than you do in your stock selection capability. So ultimately, that's really a design choice that managers have to make and. That's probably actually been one of the

## [37:54]

reasons why discretionary approaches have struggled so much over this timeframe; is that because they tend to be agnostic relative to a benchmark in their views on how to construct a portfolio, that's probably been a really substantial headwind to their performance. While quants, in contrast, because of recognizing the the benchmark in their portfolio construction, have been able to navigate it far more successfully. >> Your paper argues that residual alpha is really the durable measure because factor returns can depend so heavily on whatever macro regime that we're in or

## [38:26]

entering into. I want to push back a little bit because compensated factors are generally thought to earn a premium over time, especially those that we ascribe to being risk-based, versus alpha has the potential to be competed away. So if we believe that the residual is truly alpha, that is something that can disappear. How do you decide how much of a portfolio's risk budget you should give to a return source that pays over time, but certainly not all the time, versus a return source that you

## [38:56]

might think is more consistent, like whatever your alpha is, but has a higher chance of being permanently competed away? >> That's definitely a difficult one to answer. We definitely are of the belief that all research, once it goes live, enters a period of secular decline as more of the market sort of recognizes these potential insights. And that's part of the reason why we invest so heavily in our research capabilities and making sure that we are constantly

## [39:28]

active and trying to continuously add new insights to the process, and then monitoring out of sample or in the live time frame how that payoff is evolving to make sure that something that looked attractive in a research time frame continues to deliver relative to some expectation on a go-forward basis. And also not be shy about removing parts of the process that we think have either been structurally have been impaired or potentially arbitrage away for one reason or another. But ultimately, we're looking for a balance. Like I said

## [39:58]

earlier, we don't have a bias against factors necessarily. Factors have many benefits. Their transparency is a clear benefit. The intuition behind them is a clear benefit. But what we're looking to mitigate is some of the risks associated with those exposures in our process. And to be clear, we don't even use generic factors in our process. We have our proprietary models that capture similar insights that we utilize. And we look to build a model allocation that tries to optimize across those dimensions in a

## [40:29]

way that allows us to participate when factors are in favor, as they have been more recently, but also allows the process to succeed ideally in periods where they go out of favor. And as we've seen, I've been in this industry since 1995, and there's been this unfortunate 10-year cycle since I joined. Which, I don't want to suggest that 2028 is the year of the next beginning of some crisis period, but it's inevitable that there will be a difficult stretch ahead. And so we feel strongly that that investment in more idiosyncratic alpha

## [41:01]

sources or more diversifying alpha sources will prove beneficial when that time occurs. And in the interim, making sure that those models remain productive in our process after going live. >> How do you think that answer changes to a constrained long-only manager versus someone who can implement a pure long-short strategy? >> A very different world in some ways because there's a couple things that are quite different. One, the capital allocation of the benchmark is quite impactful on the types of portfolios

## [41:32]

that one can build from a long-only perspective. And ultimately, what that means is that you're likely allocating capital into parts of the universe, the largest cap segment of the universe that tend to be more efficient from a return perspective. One of the nice things about running small cap strategies of course is that you get closer to what a equity long short looks like in the sense that you are now optimizing against a relatively flat benchmark or a benchmark that corrects itself from a cap distribution perspective on a regular basis. And that means when you move to an equity long short or active

## [42:02]

extension from an alpha perspective, you get a much more efficient capital allocation. It also can be much more precise in terms of your alpha risk budgeting because you're not going to hold a 15% weight in say Taiwan Semi because that's the benchmark weight at that point in time. The other key distinction is around leverage. So typically in a long only portfolio, you're fully invested and maybe in an active extension strategy, you take some modest leverage. But if you're running an equity market neutral strategy program, then you can take materially more leverage, which also

## [42:35]

gives you a bit more flexibility in terms of your model allocation, your alpha model allocation, because you can take lower volatility alphas and then lever them up to get to a level of volatility in the aggregate portfolio and a certain return objective. Of course, in a long only portfolio, might want to have a bit more factor risk in the process because that's the only way you can get to a level of tracking error in your portfolio that meets client needs. So quite different in terms of what you're trying to achieve and your flexibility in achieving that between standard long

## [43:06]

only approaches and more alternative approaches. >> Between long only and long short sits active extension anywhere between 130 30 up to 170 70. Seems like after a long winter itself, coming back into vogue after being very popular in 2006, 2007 and then disappearing after the GFC. Ultimately, you are relaxing this long only constraint without fully removing the benchmark. In this construction, where do you think the majority of the benefit really comes from for the investor who can go beyond just that

## [43:37]

constrained benchmark approach? Is it alpha on the short side that can be added? Is it just freeing up the capital that you need to pursue a more flexible construction freedom to underweight the mega caps without taking on that size bet, something else entirely perhaps? >> It's really all of those. At a high level, it's simply leverage to alpha. In a long only constrained portfolio today, particularly with these concentrate indices, you might be getting 60% of the active share that you had a couple years

## [44:07]

ago. So from a capital efficiency perspective, less attractive today relative to where it was historically. And there's a number of ways to which to regain that tracking error that you no longer have in your portfolio. And as I mentioned earlier, those can be done through taking sort of style tilt and macro risks that may or may not be compensated. So the more efficient way to recoup that lost risk in the portfolio is to do so by relaxing the constraints on long only and allowing the portfolio to take on some leverage exposure long and short. And so you can

## [44:40]

regain that tracking error risk very targeted because it's going to be determined by your alpha model. So you'll get leverage to your alpha model exposure. You can introduce the capability of shorting as well, which typically quantitative models show relatively symmetric efficacy in identifying longs and shorts. So you unlock that limitation that you otherwise have in a long only benchmark where you can only really meaningfully underweight the largest cap names, and if you do so, you're taking a lot of style risk from a capitalization perspective. And when you construct that

## [45:10]

additional gross exposure in the portfolio, it is purely alpha seeking. There's no really at that point a consideration of the constraint against the benchmark because you've already solved for that with the long capital in that portfolio. So the additional gross exposure really is purely alpha seeking and finds pockets of greatest inefficiency in the universe and then can express that. So from our perspective, it is a very natural extension of quantitative approaches and also I think the most appropriate way to be more capital efficient in this market

## [45:42]

environment. The worst case scenario as it was in the mid-2000s is that performance was very strong and people saw this an opportunity to lever up on performance. That typically does not lead to great outcomes. >> You referenced the idea that long only active managers might have to use factors or styles to hit target tracking error levels, which is just another way of saying fill up the excess return bucket until it gets over some sort of target threshold. And it implies a minimum or perhaps constant tracking error target that these managers are

## [46:13]

pursuing. Do you think that that's the right model for these managers that they should always be seeking a consistent amount of tracking error versus their benchmark in what they're delivering to clients? >> We wouldn't from our perspective, we don't specifically have tracking error targets in our optimizations. We allow the market volatility environment and other constraints like index concentration to inform the level of tracking error that we take in our portfolios at a point in time. And as such tend to be more opportunistic when we think there is a

## [46:45]

chance to get compensated for that additional tracking error and take less risk in periods like we do like we're experiencing right now because of the level of index concentration. So I don't know that there's a right or wrong answer and often in more of a equity market neutral world or the alternatives world, people try to work towards a certain level of volatility because it works well from an allocation perspective and thinking about what's contributing to the risk profile of your portfolio. And I could see how that could be an argument made for that in a multi-manager allocation framework, long only managers as well, knowing what's

## [47:16]

the risk contribution of each manager. So I do think that you can make arguments for both perspectives, but I think ultimately what should drive that is your skill. And if we don't necessarily feel like trying to hit a certain level of tracking error today through taking additional risk is going to pay off, then I think you'd rather the manager run at the appropriate level of risk relative to their skill in that environment. >> I want to wrap up this episode by returning back to the title of your paper, which is about the next quant winter. And obviously this question is

## [47:47]

more for fun than an actual request for a prediction, but I'm curious where you think the next quant winter is most likely to come from and what in today's positioning across quants in the industry would make it especially painful? >> So I think there's a couple things that can contribute to a period of quant crisis going forward, and I'm definitely not in the forward prediction business, so I would take this with a grain of salt. But I imagine, similarly to the global financial crisis, a credit crisis given everything going on in the AI

## [48:18]

spend environment we're in these days maybe at some point that leads to some sort of credit crunch that leads to a broader financial crisis environment, which could impact the capabilities of a lot of quant signals as we go through that inflection and sentiment time frame. Definitely one of the things that I find a bit concerning is the amount of build out of quant capabilities that's happening in the industry broadly. Obviously there are established firms that are solely quant, like the systematic business at Man Group, but now of course every multi-strat out

## [48:48]

there is trying to build out quant capabilities if not multiple versions of quant capabilities. And those all function with very strict discipline, rules on drawdown controls and deleveraging requirements. So you could imagine that in a difficult stretch, you could see some material deleveraging occur that can lead to a very temporary deleveraging event within similarly exposed quant approaches. And often those are maybe potentially more focused on the more idiosyncratic side of the alpha spectrum, but a true crisis like the quant winter is more

## [49:20]

than likely going to happen from some more external macroeconomic condition event or potentially geopolitical event that then contributes to a macroeconomic event that is impossible to predict. But I think that one thing I'm quite confident of is that it will occur at some point. I've actually been myself somewhat surprised by how little talk this is receiving. Given that the cycle of periods of stress that quants have exhibited historically, that it feels almost a little bit irresponsible to me to not reflect on that and the potential

## [49:52]

of that in the future, and to think about how you can design your process to be more resilient to that and, ultimately, to safeguard your client's assets. But that said, I'm not wishing for another quant winter. I don't even know what we would call it at this point in time. Quant freeze, maybe. But definitely as the papers have highlighted, we feel there's things that quants can do these days to differentiate themselves and set themselves up for a better outcome than we've fared in the past. >> Well, the papers are phenomenal and I highly recommend all of our listeners go out and look them up. Again, the series

## [50:24]

is called The Quant Renaissance. There's part one, two, and three, published by Man Numeric and Ori, who was an author. I will say, I think if there's one takeaway from me here, Ori, especially with your last answer to my question, it is prepare for the worst and hope for the best. >> Well, thanks for Corey. It's been a pleasure. >> Thank you for joining me. Really appreciate it.
