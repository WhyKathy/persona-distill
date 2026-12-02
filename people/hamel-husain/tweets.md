# @HamelHusain 原始推文底稿

> 来源：https://x.com/HamelHusain
> 抓取时间：2026-12-02
> 数据范围：2026-09-23 ~ 2026-12-02（三页时间线 + 置顶，32 条本人原创推文，按时间倒序）
> 账号：Hamel Husain，6.9 万粉丝，蓝色认证，18112 条推文，简介 "Evals Evals Evals @OpenAI"，网站 hamel.dev，位置 "Looking at the data"
> 说明：只收录本人原创推文；引用他人推文以 `quoted` 标注上下文，不计入其本人观点。互动数据为抓取时刻快照。
> 用途：SKILL.md 的 T 编号锚点对应本文件；英文原文优先，中文为整理者注释。

---

## 2026-12

### T01 · 2026-12-02 · 基准审计是稀缺技能
> If you are building benchmarks or datasets, I highly recommend collaborating with @xeophon. He's audited 100's of benchmarks and has looked at thousands of agent trajectories, more than anyone I know.
>
> He has a special nose for issues b/c he's done so many reps.
>
> He's also a super friendly and approachable. People are sleeping on this guy IMO, especially since datasets are increasingly valuable.
>
> Here's the interview we did with him. BTW I'm referring to him as Benchlord going forward

- 判断：数据集价值在上升；能识别基准缺陷的人靠 reps 积累出的「鼻子」稀缺。
- 互动：81 赞 / 7165 浏览 / 4 转推 / 69 收藏
- ID: 2127969054787084687

---

## 2026-11

### T02 · 2026-11-30 · agent 越强，验证越剩下来
> Wow, thanks to everyone who has read the book or recommended it 🥰 So excited that more people are learning about Evals!
>
> Verification and evals are going to be what's left as agents become more capable. Teaching this with @sh_reya has been the highlight of my career.

- 互动：996 赞 / 3.62 万浏览 / 44 转推 / 561 收藏
- ID: 2127273596116771080

### T03 · 2026-11-28 · agent trace 数据库
> It's already coming folks. @sh_reya and I will be  talking more about this soon.

- quoted @YingjunWu："I still think there's a very good technical opportunity to build yet another database today: one built from scratch for agent traces. Despite all the marketing, existing databases were simply not designed for this kind of workload."
- 判断：trace 是新的工作负载，现有数据库不是为它设计的。
- 互动：148 赞 / 1.03 万浏览 / 11 转推 / 114 收藏
- ID: 2126721957295276431

### T04 · 2026-11-25 · 公开/私有分差才是信号
> Looking at the decision index benchmarks and wow pervasive overfitting of models!!!
>
> I'm more likely to use a model that has a high & consistent public + private score vs. those with a huge drift
>
> Also, beware - the models are sorted by public scores in the individual benchmark cards

- 判断：宁要公开/私有分都高且一致，也不要巨大漂移；榜单按公开分排序本身制造误读。
- 互动：137 赞 / 5.31 万浏览 / 7 转推 / 49 收藏
- ID: 2125701624320680214

### T05 · 2026-11-25 · 12 个公开基准的缺陷清单
> I'm glad that more people are scrutinizing popular AI benchmarks.
>
> Eugene did a deep dive into 12 benchmarks and writes about the surprising things he found like:
>
> 1. Erroneous graders
> 2. Misconfigured harnesses
> 3. Unrealistic specifications that don't resemble how people use AI
> 4. Problems with environments
>
> He also makes a good arguments about cost per task and metrics that have been Goodhart-nerfed
>
> Highly recommended reading!

- quoted @eugeneyan：12 个公开 eval 的构建方式、崩溃点、该测什么。
- 互动：203 赞 / 1.26 万浏览 / 10 转推 / 127 收藏
- ID: 2125433546659729900

### T06 · 2026-11-24 · 别拿 PR 数当价值
> I don't really care about how many PRs you merged with AI, I want to hear about how you are making exponentially more money with AI
>
> The former is filled with noise

- 表达：短句、二元判断；metrics 有噪声就不要拿来决策。
- 互动：726 赞 / 2.84 万浏览 / 40 转推 / 116 收藏
- ID: 2125287011770925320

### T07 · 2026-11-19 · did you look at the data
> This is all my interactions with humans

- quoted @Dorialexander："All my interactions with agents are variations of: > and so it's still bad > did you look at the data? > ah, no actually i…"
- 表达：借他人梗图自嘲；方法论压到底就是看数据。
- 互动：38 赞 / 5004 浏览
- ID: 2123442422114120032

### T08 · 2026-11-17 · Evals evals evals
> Evals evals evals

- quoted @DarlingtonDev 转述 Shopify CEO Tobi Lütke："we are now all verification engineers. We are building harnesses, we are building acceptance tests, and we are building… verifiables."
- 互动：499 赞 / 2.82 万浏览 / 28 转推 / 297 收藏
- ID: 2122509162668245106

### T09 · 2026-11-11 · 误差棒是底线
> Love to see error bars on benchmarks
>
> It's very much a chart crime not to show them

- quoted @ryan_marten：Terminal-Bench 4.1 更新 verifier，重点在抵抗 reward hacking、减少 false negative、提升可复现性；重跑 4.0  trial 后约 1% reward 翻转。
- 互动：145 赞 / 9421 浏览 / 9 转推
- ID: 2120423068128727247

### T10 · 2026-11-11 · 任意权重
> The Artificial Analysis Intelligence Index is currently made up of 9 benchmarks with arbitrary weights.
>
> I wanted to know how these weights varied over time.  They vary quite a bit!

- 判断：综合指数不是事实，是一组会漂移的权重选择。
- 互动：185 赞 / 2.35 万浏览 / 13 转推 / 72 收藏
- ID: 2120340744665989528

### T11 · 2026-11-10 · Evals-Industrial complex
> This comment illustrates the Evals-Industrial complex
>
> 1. [The belief that] If you can't convince people to benchmaxx on your benchmark it is "worthless"
>
> 2. If people do infact benchmaxx on them they statistically become worthless
>
> cc: @xeophon

- 悖论：没人刷分的基准被说没价值；一旦被刷分，统计上也失去价值。
- 互动：126 赞 / 1.36 万浏览 / 11 转推
- ID: 2120255044180435166

### T12 · 2026-11-09 · 别把元基准当成新的选型榜
> I see some are drawing the wrong inference from this study: they are focusing on this meta benchmark as yet another benchmark for model picking, i.e. open vs closed models, model families etc.
>
> That's too narrow of an interpretation!  You need to do your own private evals on your specific tasks to know what's "better"
>
> This should give you healthy skepticism of all public benchmarks.  I believe that was the intention of this illustration to begin with.

- quoted @loresjpg MaxxBench：89 个 DeepSWE 任务，只微调指令或初始代码；原本都聚在 74% 的模型拉开 23 个百分点。
- 互动：99 赞 / 9904 浏览 / 5 转推
- ID: 2119584949032693767

### T13 · 2026-11-05 · 两条做私有评测的理由
> Do your own private evals folks.  Don't rely on public benchmarks.
>
> 1. Many benchmarks have material flaws
> 2. Some models have already memorized the answer key.

- quoted @JSchaeff3r：Kimi K3.1 在 Terminal Bench 上"回忆"起从未给出的指令，与隐藏测试吻合；改到矛盾指令时拒绝新指令并失败。
- 互动：164 赞 / 1.21 万浏览 / 17 转推 / 116 收藏
- ID: 2118357661750288570

### T14 · 2026-11-04 · 基准批评不是开源贡献的对立面
> There is a false equivalence being made between open source software and AI benchmarks.
>
> The argument is that  we shouldn't expend effort criticizing benchmarks, and should instead improve them.
>
> Unlike OSS software, benchmark results are consumed for decision making at face value.  They are currently used like Yelp or a credit score, and less like a informative dataset you can analyze
>
> Benchmarks don't come with disclaimers, and people don't realize how brittle they can be.  Consumers don't have the data skills to analyze the traces and see the limitations of benchmarks.  Hell people who have the skills don't question it either, and are SHOCKED when they see the traces.
>
> So yeah, I think more people should have healthy skepticism.  Right now, most people don't realize what they are looking at.  The biggest problem is the large dissonance between the marketing of benchmarks and what they really measure.
>
> Instead of deflecting the criticisms of benchmarks, I think the communications need to be fixed around them.

- 互动：86 赞 / 9454 浏览 / 5 转推
- ID: 2118063790935953440

### T15 · 2026-11-03 · BenchmarkGate 实例
> Amazing BenchmarkGate [1] reveal by @xeophon where he found serious (even comical) problems in popular benchmarks:
>
> AutomationBench: "[forces the models to] describe their request bodies in prose rather than in JSON Schema" 😅
>
> He also fixed a number issues with the grader, which when combined with the above result in a near saturation of the benchmark!
>
> OfficeQA Pro v2:  the grader uses a regex and Python-based extraction, which results in rejecting many valid answers.  Additionally, there is evidence of models using web access to retrieve the answer key from HuggingFace (receipts are in the post).
>
> With these and other fixes, this again results in near saturation of the benchmark!
>
> It's very impt to look at data and not trust metrics from third parties.  Better yet, you should rely on your own private evals.
>
> [1] BenchmarkGate: the gap between the  [un]trustworthiness of benchmarks and the extent to which people rely on them.

- 互动：125 赞 / 1.05 万浏览 / 16 转推 / 56 收藏
- ID: 2117746902402039859

### T16 · 2026-11-03 · 多模态基准里图像没用
> this post is such a banger.  re: SWE-bench Multimodal
>
> "Removing the images barely changes the score ... Most tasks can be solved from the issue text and the code alone"

- 判断：名字叫多模态，测的却不是多模态；看 trace 才能发现。
- 互动：138 赞 / 9781 浏览 / 10 转推
- ID: 2117688053129171206

### T17 · 2026-11-01 · 同一类生意
> 1. Gartner for Vendor Rankings
> 2. Credit Rating Agencies for Mortgage Backed Securities
> 3. US News World Rankings For Colleges
> 4. AI Benchmark Companies
>
> Are all involved in a very similar business.  Enough people haven't caught onto 4 yet, but they will.

- 互动：149 赞 / 2.74 万浏览 / 9 转推
- ID: 2116987667716223160

### T18 · 2026-10-29 · 给 Codex 任务重命名
> Quick quality life of upgrade if you have lots of tasks in Codex
>
> Tell codex to rename all the tasks in your project according to this article
>
> You'll be able to find stuff again and understand what's happening!

- quoted @sh_reya：AI 生成的 dashboard/HTML 难读，发了 tips 给 coding agents。
- 判断：命名是可检索性；agent 产出的组织成本要主动治理。
- 互动：516 赞 / 4.79 万浏览 / 19 转推 / 970 收藏
- ID: 2115918321141109029

### T19 · 2026-10-27 · 为什么该审基准，以及怎么审
> I've seen a lot of pushback to this, with the following complaints:
>
> 1. "The benchmark owners already know about the flaws, and are working on it."
> 2. "Why are they spending time critiquing and not contributing to the benchmark" OR "critiquing known issues are not helpful".
> 3. "The flawed verdict is too binary"
>
> I find this pushback to be misguided.  These benchmarks are used to move millions of dollars of token spend, and many people blindly trust how well these benchmarks generalize to their own products, and don't look any further than the headline numbers.
>
> For example, whenever a new model drops, you'll find thousands of youtube videos analyzing the pareto frontier using one of these benchmarks as the primary quality metric without questioning the benchmark.
>
> I think we would all be better served by inviting skepticism and encouraging people to develop an independent opinion of how well these benchmarks represent the tasks they care about.  Concretely:
>
> - For the failing tasks within the benchmark, are they: realistic, have a proper harness, graded properly, sufficiently disambiguated user intent?
> - Are models and API calls configured properly (ex: inconsistent context windows, reasoning levels).
> - Are the models equipped with a modern harness and minimal retrieval that is sufficiently realistic?
> - Does the score even make sense ex: is it just a LLM judge committee that produces a score on a 0-100 scale that isn't aligned with ground truth?
>
> It's often the case you'll see many of these issues while looking at traces of a failing benchmark tasks, and it doesn't take long! Often the **very first trace you look at** has a serious issue.
>
> I also don't think there is an issue with verified vs. flawed verdict.  It's good to have opinions.  If you look through enough of what's behind their opinions and you find that you usually agree with their verdict, then they have earned your trust, the same way that a benchmark can lose your trust.
>
> I think this eval of benchmarks is a red pill that motivates investing in your own private evals.

- 互动：166 赞 / 1.45 万浏览 / 8 转推
- ID: 2114935968604299552

### T20 · 2026-10-25 · 先看 grader 失败的样本
> I've been looking into public benchmarks and am astounded by the poor quality vs. how much we rely on them as an industry.
>
> @xeophon pointed me to this excellent site https://t.co/xt5uUSyrcA which is an independent third party which scrutinizes benchmarks and "looks at the data" 💪
>
> For example, here are some popular benchmarks we all rely on.   Before trusting a benchmark its worth running them and inspecting examples the grader failed carefully, to get a sense of the quality.
>
> I'm continuing to look more into this, and will write something up eventually once I've collected more data, but I think this is an important subject.

- 互动：703 赞 / 7.97 万浏览 / 75 转推 / 497 收藏
- ID: 2114434195854684330

## 2026-10

### T21 · 2026-10-21 · Data Analyst of Traces
> Career progression
>
> 2003: Data Analyst
> 2010: Data Scientist
> 2016: Machine Learning Engineer
> Now: Data Analyst of Traces 😅

- 同日跟帖："Counting stuff, data viz, etc. has always been underrated. I'm not suprised it has come full circle."
- 互动：324 赞 / 2.21 万浏览 / 9 转推 / 26 收藏
- ID: 2113024734078345568

### T22 · 2026-10-21 · evals on our evals
> BenchmarkGate is a real thing
>
> Don't blindly trust benchmarks even popular ones
>
> We need to be doing evals on our evals

- 互动：153 赞 / 9490 浏览 / 6 转推
- ID: 2112937350070448508

### T23 · 2026-10-21 · 几条 trace 就够震惊
> BenchGate still exists and is very pervasive.
>
> Look at a handful of traces from failing tests in almost any public benchmark you will be shocked.

- 互动：47 赞 / 5690 浏览 / 3 转推
- ID: 2112770876206915903

### T24 · 2026-10-20 · 决策模型要调阈值
> New blog post 🎉: How To Use Decision Models For Evals
>
> In this post, we show you how to choose a decision model for your task, tune its threshold (don't assume the 0.5 default is good!), and interpret its scores.
>
> Lots of cool interactive charts here.

- X Article：与 Antaripa Saha 合著；提到 Jev、Perplexity Decider、Liquid d1、Cloudflare Clef、OpenAI 等决策模型。
- 互动：2297 赞 / 33 万浏览 / 258 转推 / 4524 收藏（本批样本最高收藏）
- ID: 2112588257104216294

### T25 · 2026-10-11 · 没有哪个角色会集体 unicorn
> Marketers:  The next wave of founders will be marketers, distribution is the new moat.
>
> PMs:  Taste is the moat, and its easier than ever to build the wrong thing.  Now is the age of the PM.
>
> Eng: You need systems thinking and technical chops to solve hard problems and wield agents effectively at scale.   Engineers have more leverage than ever.
>
> I suspect good people in each discipline will remain valuable and there isn't one role poised to become unicorns en masse.
>
> I do think its good to be skilled at more than 1 discipline, but I am not sure any one of these disciplines has a leg up over the others in that regard

- 互动：181 赞 / 1.30 万浏览 / 13 转推
- ID: 2109371836056350802

### T26 · 2026-10-10 · 仿真evals与 simulation awareness
> Recently had the chance to interview @benhylak on how he is thinking about simulations in our AI Evals Course 😁
>
> Simulations are incredibly useful for evals when you do them well. Ben discusses what he learned from implementing simulations for evals at several companies. Some fun topics came up, my favorite being "simulation awareness" - when models know they are in a simulation.
>
> Below is a chapter summary:
>
>  Why input/output tests miss agent failures
>  Replay production traces to see what a change breaks
>  Recreate the data and tools around the agent
>  How agents detect simulations and change their behavior
>  Choose scenarios that test the change you made
>  Check answers, costs, and tool behavior across runs
>  Replay known failures to verify a fix
>  Common mistakes that make simulations misleading
>  Check that the simulation reproduces production behavior
>  When to start using simulations

- 互动：133 赞 / 1.06 万浏览 / 14 转推 / 83 收藏
- ID: 2109063317427978553

### T27 · 2026-10-09 · 怎么说服团队投 evals
> Q: How do I make the case for investing in evaluations to my team?
>
> A: Review real user interactions and show your team the problems you find. Fix them, then show what improved.

- 链接：hamel.dev/blog/posts/evals-faq/how-do-i-make-the-case-for-investing-in-evaluations-to-my-team.html
- 互动：50 赞 / 4596 浏览 / 7 转推
- ID: 2108573271503380723

### T28 · 2026-10-08 · 同一个模型能不能当裁判
> Q: Can I use the same model for both the main task and evaluation?
>
> A: Usually, yes. Test whether the judge agrees with human labels on a held-out test set.

- 互动：36 赞 / 4077 浏览 / 6 转推
- ID: 2108210834988032433

### T29 · 2026-10-07 · 现成指标
> Q: Should I use "ready-to-use" evaluation metrics?
>
> A: No.  It's a bad idea in most situations.

- 互动：61 赞 / 4809 浏览 / 10 转推
- ID: 2107848442177364155

### T30 · 2026-10-06 · 相似度指标
> Q: Are similarity metrics useful for evaluating LLM outputs?
>
> A: Similar wording does not tell you whether an answer works for your application. Check specific failures. Similarity metrics can help with retrieval and output diversity.

- 互动：55 赞 / 4626 浏览 / 5 转推
- ID: 2107486073987219784

### T31 · 2026-10-05 · eval 跑多频
> Q: How often should I run my evals?
>
> A: Weigh the cost and how saturated the eval is against the business value of catching the error.

- 互动：83 赞 / 6952 浏览 / 13 转推
- ID: 2107169008046772252

## 2026-09

### T32 · 2026-09-23 · Evals FAQ 指南（置顶）
> This is the most valuable free resource we've created on AI Evals 🎉 (not exaggerating!)
>
> I organized our public materials into this guide.  It allows you to find answers to your eval problems w/o searching  aimlessly.
>
> Humans: pick the row that sounds like you.
>
> Agents: point it at the post
>
> The material draw on 60+ hours of office hours from our Evals course, where @sh_reya and I have taught 5k engineers and PMs Evals.
>
> We add new material often, with 15 FAQs added in the last two weeks. Recent additions are marked with a "New" badge. You can find all of these and more here: https://hamel.dev/blog/posts/evals-faq/#how-to-use-this-faq

- 互动：1275 赞 / 15.27 万浏览 / 136 转推 / 2842 收藏
- ID: 2102807203967365549
