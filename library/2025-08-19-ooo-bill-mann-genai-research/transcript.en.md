# Odds on Open — Former AQR and Two Sigma VP: How Quant Funds Will Use GenAI to Find Edge

**Source**: https://www.youtube.com/watch?v=jaGjMiwv8Fs  
**Speakers**: Ethan Kho (host) × Bill Mann (ex-AQR / Two Sigma)  
**Caption source**: YouTube auto-captions (no manual subtitles)  
**Last timestamp**: 39:05  
**Chunks**: 75 (~30s each)  
**Total words**: ~5,736  

> ⚠️ YT auto-captions lack speaker labels. Translator must infer Host/Guest turns from content (Ethan asks questions / introduces; guest gives detailed answers).

---

## [0:00]

Bill Mann understands the quant industry in a way that many others don't. Working at AQR and then at Two Sigma a few years later, the early quants were hackers at heart. They did not have tools given to them that could solve these problems. A real edge that you used [music] to have 15 years ago was creating your own version of someone else's data. Most fundamental quantitative models are just ratios of accounting data and things like that. That's one version of the world. And I think that you need to create your own version of the world.

## [0:31]

[music] >> He now runs Harmonic, a quant trading advisory firm and hosts the new Barbarians podcast, a podcast about crypto, AI, and the economy named after Brian Burrow and John Hull's book, Barbarians at the Gate. We're kind of these old Wall Street [music] guys talking about the new world. Now the Barbarians at the Gate are like writers of code and new technologies. [music] Bill, thank you so much for doing this. You worked in the fundamental research

## [1:03]

team at Two Sigma. What was that like? Well, it was a very interesting experience from the start. I actually joined in a team that was, you know, doing quite a bit of interesting and new things within the the general quantitative research space. you know the the fundamentals team is typically um looking at fundamental data. So you can imagine a lot of the

## [1:35]

models and and things that people were working on there were like the the most common um implementations of quantitative research but also um some of the most cutting edge and and you know but when I joined uh it was about 15 years after the team was probably established. um maybe not quite you know 13 years after the team was established and um you know I was working with six

## [2:06]

generally like PhD level quants um and you know I I came from AQR and I learned quite a bit about you know different implementations of um data and uh statistical techniques than I was accustomed to coming from AQR which I think is a a very traditional implementation of quantitative research.

## [2:36]

>> Wonderful. Wonderful. Um I guess one of the things I am curious about with regards to the fundamentalist team at two sigma and you know really at any firm it's the fact that you're dealing with fundamental data that almost everyone can get access to. Um I am curious given that it's you're working with data that is I let's say easier to access um how does one find edge there in a sustainable way?

## [3:08]

you know, going back 20 years ago, uh, fundamental data actually wasn't very easy to get your hands on and it was formatted in a way that was useful to quants and you know, I think in academia a lot of people were using uh data sets like compostat but you you might be missing uh a lot of very important formatting. um uh and

## [3:40]

implementation uh details. So for you know the biggest one that I think is missing is a point in time feature. Back then there weren't point in time databases that were built to ensure that you never had look ahead bias. So if your data vendor updated the data or they updated a model that um would create a time series, you know, they would basically backfill the data and overwrite the previous version. Um,

## [4:13]

and so, you know, I think the individual who hired me at uh at at Two Sigma actually was one of the very early people that implemented that type of formatting as, you know, a requirement in a database. So, you know, a a real edge that you used to have back, you know, 15 years ago was create, you know, creating your own version of someone else's data. Um and so that sort

## [4:46]

of thing became a proprietary um you know technology and a a lot of people wouldn't think about like data pipelines is as technology implementations but um that that's one of the most important things when you're um starting up and and creating technology that basically no one else has. And so a lot of times now you know there are all these data providers that can provide different components of like

## [5:18]

a quant research process or an implementation and even you know trading technology and the way that you um monitor your portfolio. So you know there weren't really good execution management or portfolio management systems for quants. Um so my previous employers basically had to build all these things themselves and then vendors eventually try and emulate this technology but um I know that's a very long-winded question about uh

## [5:49]

fundamental data but I wanted to make the distinction that even though everyone can have access to it now um that wasn't the case case in the past and then over time you know most most fundamental quantitative models are just you know ratios of accounting data and things like that. Um and vendors like bar who provide risk data you know use a lot of fundamentals in in their um

## [6:20]

in their feature construction but uh that that's one um version of the the world and and I think that you need to create your own version of the world. So, not only do you have formatting issues like the point in time feature, you also have um you know, you might have a preference for using a different ratio than the ones that everyone else is using. Um it can actually be like a source of crowding.

## [6:52]

Um if if everyone starts betting on the same value factor, you know, that can be bad when everyone stops betting against the same value factor, if that makes sense. No 100%. And um I think what you said there about finding your own implementation of um I guess ratios that people are aware of. I you know finding edge there. I found that very interesting and very insightful. I guess I'd like to hear more about that. Um

## [7:22]

what were the conditions? What was what was the culture like at two sig at two sigma I guess within your group such that they were able to create an environment where the researchers could think very creatively and come up with their own versions of those ratios or even you know maybe utilizing other factors that people aren't super or other implementations of the same types of factors that maybe other people at other firms aren't super familiar with

## [7:53]

or were conditions created at two sigma to allow researchers to thrive in doing those tasks. >> I think most quant firms um we'll all have a pretty similar setup in terms of the environment. And so, you know, the the first thing I learned about with a quant fund was that it is one of the most quiet places that you'll ever work. Um, and you know, like in

## [8:24]

particular, I remember going to the trading floor and and being like, well, where where is everyone who yells at each other and and you know, there's typically someone who's standing up and yelling across a couple of rows and then another guy will stand up over there and um so that old Wall Street scene that you can imagine where everyone's kind of yelling and um doesn't really exist at a quant fund and even I would argue now I've been going around the investment banks and um going down the the equity, you

## [8:58]

know, rows and the floors, you know, you still see some people that are like interacting like that, but for the most part, like everyone has, you know, big screens and they're just staring at them. But at Quant Funds in particular, I think the the first thing I learned was like, you know, they might have headphones on, they're just totally focused on their screen, which um you know, in my previous experience had been like, you know, the engineering types of floors would be a lot more like that

## [9:29]

where um you know, people need like you know, total concentration. So, they'll put on headphones, maybe they're listening to music. um what of getting you into that mindset where um you can totally focus on like mathematical problems and then uh coding and what used to be um a lot less friendly languages. When someone was interfacing

## [9:59]

with a quant research tool, it was probably something like in the command line. Um and and so you would see um you know people with like streams of data going by and and um you know coding and like like lower level languages and things like that. Um and so the the biggest change that I noticed from previous employers especially on like from traditional Wall Street firms was just how quiet it was and and how

## [10:29]

focused everyone needed to be. Um and uh therefore it also is you know a little bit less social you know so you might not sit there and talk to the person who sits next to you very often like we would go out of our way and try to do that especially with new people and you go out to lunch or something like that but um for the most part you know people are just super focused on their screens um for obvious reasons you

## [11:01]

know They're they're um creating technology and and um you know coding and and these statistical software languages to create uh new new tech >> 100%. And uh one of the things you mentioned there was that you know now we have Python and you as you describe it's kind of like using an app and I mean I was talking to a friend uh for a couple

## [11:31]

years ago and he said yeah Python's kind of like writing in English and I I couldn't I couldn't agree more. It was it was you know it's a very intuitive language and I can't imagine not only just quants but back in the day when people had to you know really develop things lowlevel sounds much more challenging than than things are today. I guess I am curious about you know given that nowadays we have all this new technology we you know I mean Python's

## [12:02]

one example I guess that's that's not really super relevant. I mean it it is relevant today but it's not um the forefront of what people are talking about I guess um you know but right now we have LLMs we have agents and um whenever I'm on X I always see these you know particularly you know proponents of when when of artificial super intelligence people who truly believe it's coming saying it's going to come for everything um frankly when I use the technology although it is very very

## [12:32]

impressive and I think junior developers are, you know, um are are are in are in trouble. But when when I use it, I still think it, you know, we're not there yet. But I guess my question for you is how do you think this technology will impact the quantitative trading space? Um, and I think with agentic workflows and and other things that have come about in the last couple years following this this explosion in um the AI space,

## [13:07]

we will have, you know, workflows and and, you know, work environments and and processes that are automated that you never really dreamed could be automated before, but I think they will be. Um, and so if it's like reconciling things or comparing different things, like those used to be incredibly valuable jobs, especially on Wall Street, like reconciling two systems or two lists of things, like you can imagine you have your list of securities

## [13:37]

and then the banks, um, comparing those two things and figuring out where the differences are, um, was one of the most important things that you had, right? you you wouldn't know what you own unless you can reconcile your list of securities with the bank. Um, and of course, you know, machines will just be much better at that sort of thing because they can very quickly do the comparison and then identify differences and then start investigating. Um, but

## [14:09]

you know, LLMs are also incredibly valuable at, you know, writing code and doing some of those types of things. So I think um a lot of the quant researchers and engineers that I I've worked with over the last couple decades would um you know work on debugging an issue on their own. Um you get you can imagine you get an error message from your your um you know your IDE. I forget what that

## [14:41]

even stands for. Um but you know your coding uh notebook or you know whatever kind of environment you're in um and if you were really trained and experienced and in you know formally educated in engineering you might understand it but a lot of times you would just go to Google and you would search like how do you solve this problem. Now you can just do that same thing with an LLM and it will generate the the code you know the fix. And I

## [15:12]

think that each step of the engineering process and even when it comes to architecting systems will be enabled and a lot of it will become automatable. Um, and so I'm really excited about doing quant research with all of these new tools that can help you just become a lot more efficient and um, change things on the fly. Hopefully, you know, design them to

## [15:42]

be a little bit more like open-ended so you won't end up with tech that is difficult or impossible to update later on. >> Yeah. I know for sure and um I mean this technology is improving extremely quickly. Um I guess I have two questions. Um and the first is just a general um given that this technology is improving you know quite rapidly and that um I guess the number of tasks that

## [16:13]

it can do that it previously wasn't able to do is ever expanding as in you know let's say 2022 it's released 2020 like you know GPT3 you know then 3.5 then 4 and then 40 then 01 then 03 um and it you know when GBT 5 comes out or with you Gro 4 is pretty ridiculous as well. Um the point is all you know these these models are just getting better and so I want to know from you what you think that means for junior quant traders um given that you know their

## [16:45]

skill set isn't like they don't have the intuition that the senior you guys built up. And then I guess a specific question and I understand if you can't um answer all of this. Um are a lot of the tasks that I guess you and some of your team members were working on at two sigma um would the a would today's agents be able to do a lot of those? Would love to hear from you. >> So yeah, I guess that there are a few

## [17:15]

parts to that question. Um and maybe I'll I'll start with the the last part first. I I do think that there are plenty of things that um you know data scientists and and experts with statistical techniques um used to only be able to do um with you know a lot of academic like formal

## [17:46]

academic training and then um on the job uh experience like a lot of these things are just going to be done by machines and and you know maybe one of the easiest examples I'll give is um you know machine learning is um to simplify a bit like you know linear regression on um with a feedback loop you know so um and and that helps

## [18:19]

you uh find non nonlinear ways to to predict things. So you have a hypothesis-driven research process and and you you put data in and and out comes an answer with you know a linear process, a linear regression um statistically is is really just uh linear algebra. And so you imagine you put data in and you get some output. you can feed feed that back in

## [18:51]

and and say like give me a better answer. And so, you know, through a series of feedback loops, you can start to um like search for the optimal answer to um a statistical question, which is like tell me the best predictor of a and tell me the best predictor of uh Y with X. Um and and you know what you want to do is start changing X and different um

## [19:23]

implementations of what X is to find the best one. Um like years ago that process would require someone to spend a lot of time you know designing code with all that logic embedded in it. It would be you know thousands of lines of code. Um now if you want to do a linear regression or a machine learning model in Python it's like a oneline

## [19:54]

invocation of a of a a library or a package that uh someone else published. So everything has become a lot easier and accessible and um when I think about the LLMs themselves I I think the same thing is going to happen. um the the value of the intelligence you can imagine like an open AI has spent you know a hundred billion dollars on training its its models and and so therefore you can think about its model

## [20:24]

being worth like a hundred billion dollars or I don't know what they're actually worth now but it's it's multiples of a hundred I think um and so the the value of the intelligence that this LLM uh can provide is is worth a few hundred billion dollars. But I think that the value of that intelligence is going down very fast. And there are, you know, you mentioned three, I think, you know, there's probably five very large

## [20:55]

ones um that are incredibly powerful and useful. So, I almost always run like four LLMs to do almost anything. even if I'm just answering a question I'll usually ask too. Um but like just last week I was I was like and I've developed a lot of intuition like I needed to write some code so I went to Gemini and I and I asked it to write the code and it did a decent job. Then I ran the thing and it kept breaking. I was like

## [21:25]

oh maybe I'll try Claude. Um but I think the the use of these tools in quant research and engineering will just become a a um absolutely necessary part of one's skill set. So if I were um you know younger in my career or even in school like high school for that matter you know I I would just start using these things a lot more often and and I think familiarizing myself with how they

## [21:57]

can help you. Um you have to be careful about you know cheating on on writing papers and exams and things like that if you're in school. But like I I couldn't imagine what it would be like to have these these things when I was in high school. Like I remember we had um cliff notes for books which were basically like short versions of a book. Um, and now you can go and and ask like multiple

## [22:27]

incredibly intelligent um models like questions about books or or you know different views on different things and you can have these conversations and it it's just very powerful. So, I think if you're going to be entering the workforce, you have to know how to use these tools. Um, or or you'll certainly just be left behind because they make you so much more efficient. >> 100%. And it's funny you mentioned

## [22:58]

cliffnotes. Uh, yeah, I'm 21 and I can remember back in high school still having to use cliffnotes occasionally for, you know, certain texts in English class. and what you mentioned there about you know having such a powerful tool um to to bounce ideas off um particular I mean for any really for any subject but for subjects like English for the you know more qualitative subjects where you're able to you know where you're really able to discuss these ideas in depth I think that's a that's a real example of of the

## [23:29]

power of these tools for education I don't think a lot of people talk about now I want to hear about what you do now um you know and you mentioned it brief Y um you're hosting the the New Barbarians podcast. You're also um you know you you also founded Harmonic Harmonic um for um you know consult you know a consultancy for for quad trading. I'd love to hear about you know those two things in whatever order you want to talk about them in. >> Sure. So I I guess I'll start with the

## [24:00]

order that um I got involved in these um new businesses. So when my non-compete with two sigma expired in September of 2024, I I created Harmonic Insights, which you know at the time I set out to be a um advisory to buy side firms that wanted to do um and and I I was kind of careful about

## [24:34]

exactly what I was going to advise people to do. it wouldn't have been competing with my former employer. So, I wasn't looking to like implement quantitative research or anything like that, but I wanted to help, you know, fundamental researchers use uh systematic or quantitative tools. And and the easiest one again is like that whole conversation we just had about LLMs. If you're a fundamental researcher who typically needs to read uh you know

## [25:06]

40 documents a quarter about a single company like LLMs are perfect for that but they can also be intimidating and figuring out exactly how to u have a you know one or more large language models um summarize a bunch of text can be intimidating to you um some of the the older generation in particular. So um you know pe people a

## [25:38]

lot of the people that are my age are much less conversant and in these types of things. I'll just put it that way. Um so I wanted to help like old people, you know, uh make their lives easier. Um but then you know my partner and I Debbie found with Harmonic that um the demand was really from uh product and service providers of uh yeah

## [26:08]

providers of products and and and uh services to quants. And so what we really found are are fintech firms um these like startups that are trying to uh provide services to quants needed our help. And so, uh, our our very first client, we we had, um, the CTO on our podcast a couple of weeks ago, uh, was a company called Quant that was

## [26:38]

trying to figure out how to, you know, provide, um, data to quants and and so, and one one thing in particular they were very good at is they had an AI engine that could help you find nonlinear predictors. for something that you were trying to predict. Um, and so we had to help them, you know, design this product for quants because we were like, oh yeah, you know, they're going to be very secretive.

## [27:09]

They're not going to want to share things with you. Uh, you you can't put your appliance into their uh environment and ever have it, you know, uh, present the risk of xfiltration. And so quants are super um paranoid for good reason that you know their data or their IP will leak out into the world and other people can replicate what they do. So um we we helped this fintech firm create something that was very secure

## [27:40]

but also um you know uh acceptable to uh a quant to interface with. So you know there wasn't any of this risk of IP uh leakage. Um and then you know after a series of working with other fintech and and data startups we realized that we were um you know almost better at at just focusing on that

## [28:11]

space. So um we are trying to figure out exactly how to rebrand this. you know, we're not exactly a micro venture capital firm, but we are working with startups and a lot of times we're um you know, compensated with sweat equity, so we end up becoming investors. Um and so we're we're advisers and consultants primarily to um tech startups at this point. And um over time I think we we may

## [28:42]

actually evolve more into like that micro VC space or angel investing. Um and so that was Harmonic. And then about three months into that journey I um was actually just talking with an old friend Mark Connors um who was actually a provider of services to me at one point. He was at credit suite when I was at Two Sigma. So, uh, as my prime broker, I got

## [29:13]

to know Mark. He would, um, you know, publish research that I I liked, um, consuming and and we got to know each other and then stayed in touch. Um, and yes, like seven years later, we're on the phone. He was like, "Yeah, you know, I'm uh I'm between opportunities. I you know I left my previous firm and and um I was thinking Mark said I'm thinking about creating a podcast and I was like you know that sounds um like a great idea. It's something I've you know at

## [29:46]

least thought a little bit about um as a way to uh you know almost market our business. And so Mark and I have these independent uh advisory and consulting businesses that um we could basically talk about on the podcast. Um and so the new barbarians uh we Mark is very focused on crypto. I'm very focused on quantitative

## [30:16]

research and AI. You put those two things together and you have a nice overlapping um area of interest with a lot of people and and I think um you know we almost stumbled on something that that I think has become a little bit more popular and we're uh very pleased that we uh may actually even be interesting to like a younger audience. like we were like, "Oh, we're kind of these old Wall Street guys talking about like the new world."

## [30:47]

Um, and even like the name New Barbarians, we were borrowing from an old book from the like late 80s called uh Barbarians at the Gate. um which was uh the the title was was really just making the comparison for um the uh Wall Street raiders and and the you know junk bond issuers that started doing big buyouts in the 80s. um you know firms like Blackstone and and you know the

## [31:19]

private equity industry didn't exist until the 80s with um you know Michael Milin and and the creation of what were um you know high yield securities otherwise known as junk bonds didn't exist until the 80s and and that actually um the creation of that industry enabled the leverage buyout which uh created the private equity industry. industry. And so there were these new barbarians at the gate. And I

## [31:50]

forget there was a quote from um one of the like CEOs at one of the banks to um describe these these new um like raiders as barbarians at the gate that um similar to what would happen in in um you know medieval times and and previous to that you know when when a new um like waring tribe or or country would show up at your gate and and try and take you

## [32:22]

over. Um they were making this comparison and then now um the barbarians at the gate are like writers of code and and you know new technologies and and so uh like the crypto space is is very very disruptive to old Wall Street. Um, so we we may um appeal to both audiences of like the in my space like the super nerds and um and

## [32:52]

uh the crypto space, you know, maybe some of the the cooler types of people that are on things like X and and trying to um you know, make money. Um but but I think that they will benefit a lot from learning the old ways. So you have this um sort of new Wall Street or new um the new barbarians, you know, just to quote ourselves in the crypto space, you know, may not understand the old ways of doing

## [33:24]

things on Wall Street. >> Yeah. I spoke to um Augustine Lebron, the author of the laws of trading, and um you know, you used to trade at Jane Street. And one of the things that like he said and one of the things we were talking about that I asked him was um how is the profitability of all these you know of all these different quant shops gone up so dramatically particularly the market making firms and I mean it is telling they're they're disrupting the the sellside banks and then on the other side it's it's the you

## [33:54]

know of crypto um you know we'll see but yeah they could be very very disruptive to to Tradfi um you know just just just Before we end, I want to hear about your advice for aspiring quant researchers today. um given that there are all these new fancy tools and I I think I heard a little bit from you earlier about um about

## [34:25]

learning all the new technology but how do you differentiate yourself in a world where it seems like I mean there are a million different resources out there you know the exceptional people who the young exceptional people now are are are super exceptional and they can learn extremely quickly. What advice would you give to people I guess looking to break into this world and then you know people who've just started the junior level? What would what would you say to them? [sighs] >> Sure. Well, I I can almost go back to

## [34:58]

your previous question where I I failed um quite a bit in in answering um you know about the environment that was new to me in this quiet space. You know, I just said people were really focused and they had their headphones on. The reason why um we needed to maintain that environment and and allow people to really focus like that is because it did create it required a lot of creativity. Um and so the early quants in particular

## [35:32]

I think were hackers at heart you know like they they did not have tools given to them. there were not statistical software packages that could solve these problems. I think being a hacker and um you know demonstrating that you can uh think on the fly you know solve problems with with maybe limited um guidance will become a a super valuable thing. say you

## [36:03]

can imagine like someone like me is going to describe a problem they have and if you can go away and help me solve it and deliver an answer um in a reasonable amount of time like that that's going to increasingly become uh or I should say stay a very valuable way to interact and and um like kind of earn trust and become helpful. Um, so I would encourage anyone that wants to get into this space to just keep playing

## [36:34]

around with the different things that they can find online and and otherwise. Um, of course, if you're willing to put your money behind something, that always teaches you how to do things the right way. You have to learn from some mistakes. Um, and it's it's easier than ever to like create your own quant model and and start trading um with one of the brokers. So, if I wanted to get into quant right now

## [37:06]

um and I had, you know, decent coding skills, I would probably, you know, create a model and and see if I can make some money. Um, it doesn't have to be a model that is, you know, trading frequently and rebalancing and doing a bunch of fancy things, but if you came up with a way to like recommend stock buys and sells for your own personal account, um, and then just, you know, maybe even manually go in and and put the trades in and see how it does. Like, you will learn um, from that process. It

## [37:38]

doesn't have to be a lot of money or anything like that, but I would be [snorts] um willing to be creative with uh your own process. Maybe get together with some friends and you know, these investment clubs and things like that can be valuable. Um you know, Quant Connect or or or some of these other technologies that enable this type of thing might be worth exploring with friends. You can sort of pull some resources. Um but you know hackers will always um

## [38:11]

thrive in this space because it is um you know solving new problems that no one's solved before just requires this very creative mindset and I think demonstrating that you're creative enough to solve problems on the fly again if you have like limited um guidance on things and you can figure out what someone wants and then help solve their problem. Like that that will

## [38:41]

always be a very valuable uh skill. Be a hacker, solve difficult problems, be creative, be curious. Thank you very much for the chat, Bill. Um and for our audience watching, um you know, Bill hosts the New Barbarians podcast. I'll link that in the video description. Thanks a lot. Thank you, Ethan.
