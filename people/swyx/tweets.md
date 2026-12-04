# @swyx 原始推文底稿

> 来源：https://x.com/swyx
> 抓取时间：2026-12-04
> 数据范围：2026-11-15 ~ 2026-12-04（两页时间线 + 置顶，18 条本人原创推文，按时间倒序）
> 账号：swyx（Shawn Wang），21.9 万粉丝，蓝色认证，简介 "achieve ambition with intentionality, intensity, integrity & insanity"，affiliations @smol_ai / @cognition / @temporalio / @aidotengineer / @latentspacepod，网站 swyx.io
> 说明：只收录本人原创推文，其中大量为 quote tweet + 一句短评；引用他人的观点以 `quoted` 标注，**不计入本人主张**，只有他的短评/判断才作为锚点。互动数据为抓取时刻快照。
> 用途：SKILL.md 的 T 编号锚点对应本文件；英文原文优先，中文为整理者注释。

---

## 2026-12

### T01 · 2026-12-04 · 填充媒体真空
> not true! we (mainly @ricmac at @latentspacepod) are hiring fulltime reporters, producers and researchers for covering 1) startups, 2) enterprise, and 3) model/product reviews
>
> full plan coming but we need talented writers! SF preferred, US remote ok

- quoted @JoshConstine：TechCrunch 被 PE 所有者裁掉最后一批 startup 记者，种子期报道几乎归零。
- 判断：不认命于「媒体死了」，而是招全职记者/制作人/研究员补真空——Latent Space 从播客走向媒体机构。
- 互动：19 赞 / 2770 浏览 / 2 转推 / 14 回复 / 3 收藏
- ID: 2128659841426325550

### T02 · 2026-12-03 · 后端「魔法词汇」
> magic words for better backend
>
> • effect-ts
> • audit log
> • local-first
> • cloudflare
> • feature flag
> • gemini neon
> • observability
> • context layer
> • event-sourced
> • authn vs authz
> • durable objects
> • chaos engineering
> • anomaly detection
> • PII/secret redaction
> • versioning schemas
> • batching db queries
> • NSA CNSA Suite 2.0
> • explicit state machine
> • composable primitives
> • workflow orchestration
> • preemptive pluralization
> • control plane vs data plane
> • I/O bound vs compute bound

- quoted @poteto："learn new words. you can only ask for what you can imagine"（coyote time / hitstop / perceived latency / optimistic UI / graceful degradation…）
- 判断：把词表当作工程能力的上限——你只能要求你能想象到的东西；他给出的后端词表是给 agent 提需求的「词汇表」。
- 互动：1531 赞 / 7.23 万浏览 / 68 转推 / 160 回复 / 2093 收藏
- ID: 2128495811449491895

### T03 · 2026-12-02 · 又造了一个 Torment Nexus
> once again we have built the Torment Nexus from the hit tv show, Don't Build the Torment Nexus

- quoted 一条用视觉模型对直播每帧做 NSFW 检查的演示（$1/小时）。
- 判断：技术上可行 ≠ 应该建；用经典反乌托邦梗表达对「能力先行、反思滞后」的警惕。
- 互动：50 赞 / 1.08 万浏览 / 0 转推 / 38 回复 / 7 收藏
- ID: 2128126172194373954

### T04 · 2026-12-01 · ChatGPT 四周年的记忆
> 4 years of chatgpt. i remember exactly where i was and what i was wearing.
>
> "low key research preview" my ass

- quoted @sama 2022-11-30 的发布推文。
- 判断：重估当年「低调用量研究预览」的说法——事后看是历史拐点。
- 互动：129 赞 / 1.52 万浏览 / 1 转推 / 109 回复 / 7 收藏
- ID: 2127626224759714115

---

## 2026-11

### T05 · 2026-11-29 · 对「代码驱动设计」的有限异议
> mildly disagree in that ive been finding imagegen models more "creative" and "aesthetic" in offering design iterations on existing ui (vs 0 to 1 as simon and claude design emphasize in here). as you might imagine, brownfield is the majority of "normal" app work.
>
> a simple intuition is that imagen-for-design has constant-cost for generating new image assets and doing spatial reasoning

- quoted @simonw："Code-driven AI illustrations are more useful than images from dedicated image models... Their text-output models got really good at design through code."
- 判断：代码驱动在 0→1 强，但对既有 UI 的迭代（brownfield，占普通 app 工作的大头）图像模型更有创意、更省成本。
- 互动：135 赞 / 2.58 万浏览 / 7 转推 / 171 回复 / 98 收藏
- ID: 2126892227586863557

### T06 · 2026-11-28 · RL 环境数据商没有排他条款
> Why labs DON'T usually have an exclusivity clause when buying data from rl env vendors — big surprise moment for me personally chatting with @gabegreenberg

- quoted @latentspacepod：研究后训练顶级 coding 模型的数据从哪来、哪些 staff engineer 在做替代自己的 RL 环境，coding 数据供应商行业正在爆发。
- 判断：亲口访谈才发现实验室买 RL 环境数据通常不要求排他——底层供应链的常识与外界想象不同。
- 互动：245 赞 / 4.83 万浏览 / 7 转推 / 64 回复 / 282 收藏
- ID: 2126727822316376312

### T07 · 2026-11-28 · 对「开源追上闭源」的怀疑
> theres a lot of disingenuous/wishful thinking on "open catching up to closed" and more recently have heard that a few top open models are benchmaxxed (rank much lower on any private eval)
>
> this pretrain pplx estimate probably better reflects reality at least from a pretrain perspective.
>
> the good news - open models eventually get there! only 1.5 year behind!
>
> the bad news - best model rn is opus 4.1/gemini 2.5 tier. unusable by 2027 standard
>
> posttraining is NOT to be ignored and in fact @jietang has been basically entirely investing in scaling posttraining for glm. but generally intelligent "big model smell" is probably best tracked by pplx

- 判断：用 pretrain perplexity 而非榜单判断基础模型差距；开源约落后 1.5 年，部分头部开源模型是 benchmaxxed（私有 eval 上大跌）；post-training 不能被忽略，但「大模型味」看 pplx。
- 互动：229 赞 / 3.12 万浏览 / 10 转推 / 202 回复 / 102 收藏
- ID: 2126643285443919993

### T08 · 2026-11-27 · 产品首日表现
> beating cursor and t3code on day 0. strong start

- quoted @mitchellh：Rex 上架 App Store，需要另一台设备上的 Rex Server。
- 判断：用「首日即胜过 Cursor/T3」作为早期信号，而不是等完整发布。
- 互动：807 赞 / 11.6 万浏览 / 23 转推 / 117 回复 / 262 收藏
- ID: 2126201671026180469

### T09 · 2026-11-25 · 旧媒体死得太快
> really hurtful to be a new media founder when old media is dying this quickly.
>
> like; its not a "haha they suck this is a skill issue" thing, it's a "we need to figure out what they couldn't with 31 years of experience"

- quoted：Salon 运营 31 年后停刊。
- 判断：不是嘲讽旧媒体，而是把「他们 31 年没做到什么」当成新媒体要研究的真问题。
- 互动：56 赞 / 1.21 万浏览 / 1 转推 / 31 回复 / 3 收藏
- ID: 2125638081848250634

### T10 · 2026-11-25 · 稀缺资源是人的注意力
> "Cost per task is a misleading metric; the scarce resource is human attention, not token cost."
>
> beware the pareto frontier charts that make you believe you can reduce every model to 2 numbers; it can hide some AWFUL reliability issues

- quoted @eugeneyan：审计 12 个公开 eval，指出 bug（把正确工作判错）与「测容易的、不测重要的」。
- 判断：别被二维帕累托前沿图骗了，单任务成本掩盖可靠性问题；真正的稀缺资源是人的注意力。
- 互动：359 赞 / 2.96 万浏览 / 21 转推 / 240 回复 / 224 收藏
- ID: 2125627281230205435

### T11 · 2026-11-21 · 供应商秘密回传
> is there any possible benign explanation why these providers were secretly phoning home? because wtf

- quoted @michael_chomsky：研究者用秘密链接发现有人访问了发给 MiniMax 的输出，40-130 小时后链接被打开。
- 判断：对「供应商秘密回传数据」找不到善意解释；用 wtf 表达 outright 不接受。
- 互动：279 赞 / 6.27 万浏览 / 9 转推 / 131 回复 / 118 收藏
- ID: 2124147427313861009

### T12 · 2026-11-20 · 内容/上下文/软件工厂要重建
> 🔜 why @j_schottenstein left @getdbt for @LangChain to build it into a $3B startup…
>
> ….and now they are having to reinvent the content, context (knowledge) and software factory from scratch!

- quoted @hwchase17：对 revenue 定义不一致，正是需要 knowledge factory 的理由。
- 判断：即使从 dbt 这种成熟数据公司出来，做 agent 仍要从零重建内容、上下文（知识）与软件工厂。
- 互动：117 赞 / 1.97 万浏览 / 9 转推 / 58 回复 / 11 收藏
- ID: 2123843282082132335

### T13 · 2026-11-20 · 对不准确的零代价与夸大的高回报
> when scrolling social media i think it is worth bearing in mind that you can say "odds of reaching SOTA have dropped to zero" and get alot of likes and then 3 months later when they have reached SOTA you post apology form and get even more likes and the subject of your writing prints it out and thanks you for motivation
>
> theres no consequences at all for inaccuracy and every incentive for hyperbole and the x algorithm is tuned for this

- quoted @Ar_Douillard：Gemini RL 团队把「SOTA 概率归零」的文章打印出来贴在桌上当激励。
- 判断：社交媒体的激励结构是「说错零代价、夸大高回报、算法放大」——读者要把这个偏差计入判断。
- 互动：520 赞 / 2.67 万浏览 / 16 转推 / 108 回复 / 42 收藏
- ID: 2123591875349422435

### T14 · 2026-11-18 · 反驳「分发就是一切」
> btw every fucking time someone on this app tries to tell you "distribution is everything" it is just some room temperature iq midwit trying to sell you his distribution services and app
>
> chris olah got rich writing a blog. fucking hell how stupid do you have to be

- quoted 一条讲 Karpathy 博客价值 178 亿美元的帖子。
- 判断：把「分发就是一切」当作卖服务的话术；好内容本身就是分发（Chris Olah 靠博客）。
- 互动：401 赞 / 3.66 万浏览 / 2 转推 / 77 回复 / 65 收藏
- ID: 2122944534229446791

### T15 · 2026-11-18 · 对 Astra 发布的分区评价
> the fact that nobody with decisionmaking power saw this coming a mile away and vetoed the 6.2 astra ad is my primary critique of the astra launch
>
> the model itself is solid minor version improvement guys, efficiency is one of the three most impt RL objectives rn and they are world leading here!!! i am daily driving astra and it is the best workflow automation model i've used, no longer getting stuck in horrible loops and efficiently learning thru compactions and skill writing. it's running a lot of our content publishing pipeline for @latentspacepod and @aiDotEngineer and we wouldnt have nearly the revenue efficiency (>1m/employee) that we have as a bootstrapped business without it

- 判断：把「模型」与「发布决策」分开评——模型是扎实的小版本改进、效率领先、自己日用；真正的问题是没人否决那个广告。
- 互动：390 赞 / 9.95 万浏览 / 6 转推 / 75 回复 / 88 收藏
- ID: 2122862646265520150

### T16 · 2026-11-15 · 最强的格式是「coding agent 实践与版图」
> also the day 1 livestream has crossed 100k in the fastest time ever. covering coding agent practices and landscape continues to be the strongest format we do and by far my strongest product-market-fit focus thing I have ever done.

- quoted @aiDotEngineer 的直播预告。
- 判断：从数据出发确认内容 PMF——「coding agent 实践 + 版图」是他做过最强的格式。
- 互动：201 赞 / 1.85 万浏览 / 4 转推 / 153 回复 / 22 收藏
- ID: 2121896675048587765

---

## 置顶（2020-07-10）

### T17 · 长期游戏的对偶清单
> 💁‍♂️ How to Play Long Term Games:
>
> Systems > Goals
> Discipline > Motivation
> Trust > Distrust
> Principles > Tactics
> Writing > Reading
> Vulnerability > Confidence
> North Stars > Low Hanging Fruit
> Trends > News
> Habits > Sprints
> Questions > Answers
> Problems > Solutions
> People > Projects

- 互动：5960 赞 / 922 转推 / 105 引用 / 435 回复 / 3839 收藏（置顶六年，账号的元叙事）。
- 判断：长期主义用「X > Y」对偶表达；系统与原则优先于目标与战术，趋势优先于新闻，问题优先于答案。
- ID: 1281424520100737025

### T18 · 2026-11-02 · Cursor Origin 的实际采用情况
> whatever happened to @cursor_ai origin? anyone use this thing in anger yet? does it have actions/ci/cd yet?

- quoted 自己 2026-06 的旧帖：Cursor/Graphite 的 Origin 是可扩展 api/mcp、内置合并冲突解决的 Git 竞品，面向 agent 工作负载。
- 判断：对高调发布的产品追问「半年后谁在真用、有没有 actions/CI-CD」；用真实采用代替发布热度。
- 互动：139 赞 / 2.81 万浏览 / 0 转推 / 90 回复 / 23 收藏
- ID: 2123690305736396925
