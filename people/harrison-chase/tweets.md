# @hwchase17 原始推文底稿

> 来源：https://x.com/hwchase17
> 抓取时间：2026-12-04
> 数据范围：2026-11-11 ~ 2026-12-03（两页时间线 + 置顶长文，26 条本人原创推文，按时间倒序）
> 账号：Harrison Chase，14.5 万粉丝，蓝色认证，简介 "@LangChain / Always hiring"，LangChain 联合创始人兼 CEO
> 说明：只收录本人原创推文；引用他人推文以 `quoted` 标注上下文，不计入其本人观点。长文只收 X Articles 标题与预览，不臆测正文。互动数据为抓取时刻快照。
> 用途：SKILL.md 的 T 编号锚点对应本文件；英文原文优先，中文为整理者注释。

---

## 2026-12

### T01 · 2026-12-03 · Engine + Goals：把改进方向写成目标
> engine is our persistent agent that runs over traces and flags things that can improve YOUR agents
>
> with goals, you can explicitly say what you care about and have engine work towards that
>
> theres many different axes you may want to improve your agent on:
> - make it cheaper
> - fix any mistakes it makes
> - see what types of questions people ask that its not qualified to answer
>
> goals lets you be more specific in your desires, and get back better answers

- quoted @LangChain: "New in LangSmith Engine: Goals. Tell Engine what you want to improve in your agent, and it will provide targeted recommendations..."
- 判断：agent 改进的产品形态从「看 dashboard 自己找问题」变成「声明目标 → agent 给改进建议」。
- 互动：27 赞 / 3634 浏览 / 5 转推 / 34 回复 / 12 收藏
- ID: 2128568254939779347

### T02 · 2026-12-02 · 知识工厂需要 webinar 传播
> i wrote a blog on knowledge factories two weeks ago, and since then we've been talking with all our customers about it
>
> we're going to do a webinar next week on knowledge factories - come listen and join!

- 判断：知识工厂不是一次性内容，而是跟客户反复验证后形成的产品叙事。
- 互动：394 赞 / 2.49 万浏览 / 36 转推 / 27 回复 / 471 收藏
- ID: 2128215609968353549

---

## 2026-11

### T03 · 2026-11-29 · 持久化 agent 的当前边界
> This doesn't exist yet, but this is where persistent agents are going

- quoted @anvisha: "For me to consider an agent at par with an 'IC engineer', it'd have to: be assigned a long-term area of ownership / ship changes, monitor success and iterate / proactive comms / deliver measurably positive outcome over time. Are there products that can reliably do this today?"
- 判断：承认产品现状达不到「IC engineer」标准，但认同这是方向；不吹嘘现状。
- 互动：127 赞 / 2.4 万浏览 / 6 转推 / 105 回复 / 86 收藏
- ID: 2127181340609335780

### T04 · 2026-11-28 · 为什么做 smithdb
> Exactly why we built smithdb!

- quoted @YingjunWu: "I still think there's a very good technical opportunity to build yet another database today: one built from scratch for agent traces. Despite all the marketing, existing databases were simply not designed for this kind of workload."
- 判断：agent trace 是新工作负载，通用数据库不是为它设计的。
- 互动：182 赞 / 2.24 万浏览 / 20 转推 / 47 回复 / 126 收藏
- ID: 2126719860633927862

### T05 · 2026-11-25 · persistent-agent 模板
> a fun template/blueprint to build on over the holiday weekend:
>
> persistent-agent, a base for a "muse/instinct for the enterprise"
>
> proactiveness, memory, "playbooks", enterprise connectors
>
> open source, deploys on MDA

- quoted @LiamBush20：Persistent Agent 常驻 Slack，自排任务、携带组织 playbook、持续学习。
- 判断：持久化 agent 的最小构件 = 主动性 + 记忆 + playbook + 企业连接器。
- 互动：113 赞 / 1.3 万浏览 / 8 转推 / 40 回复 / 121 收藏
- ID: 2125657197170610657

### T06 · 2026-11-25 · Agent Lake：存储层 + 智能计算
> agent traces can be a powerful lever to improve agents
>
> at a high level you need:
> - powerful storage layer for efficiency ingesting/storing/querying all these traces (and their associated outcomes!)
> - "intelligent compute" to run on top of those traces and help you make sense of whats going on
>
> this is combo is what were calling an "agent lake"
>
> we launched SmithDB in may as the best agent trace storage layer
>
> over the past few months we've been working on this "intelligent compute". this has looked like:
> - (basic) online evals, jev-as-a-judge, etc
> - ai search: use decision models to filter models in real time
> - insights: cluster traces by usage patterns
> - engine: close loop by identifing and fixing issues

- quoted @samecrowder：agent trace 从 4-5 步确定性路径变成数百上千次 LLM/工具调用，且全部非确定。
- 判断：trace 不是日志，是改进 agent 的原材料；必须同时有存储层与跑在其上的「智能计算」，形成闭环。
- 互动：139 赞 / 1.25 万浏览 / 14 转推 / 89 回复 / 90 收藏
- ID: 2125648849553526978

### T07 · 2026-11-24 · 知识缺口要被 agent 主动发现并补齐
> an agent is only as good as the knowledge under it
>
> and company knowledge goes stale fast
>
> so agents flag what they couldn't find
>
> a curator agent fixes it in the background
>
> no agent hits the same gap twice

- 判断：agent 的能力上限由底层知识决定；知识会过期，所以要让 agent 上报缺口，由 curator agent 后台修复。
- 互动：27 赞 / 3046 浏览 / 0 转推 / 59 回复 / 4 收藏
- ID: 2125294123070734784

### T08 · 2026-11-23 · Agent 平台的三支柱
> this is a great article and strongly agree on many dimensions. it is a great vision of the agent *runtime* of the future
>
> but the runtime is just one part of an agent platform. theres two glaring omissions imo:
>
> 1/ observability/evals
> 2/ governance
>
> the future described here (of self improving agents) is spot on. but in order to achieve that, theres three main pillars
>
> first is the runtime, which John nails here... the runtime contains the *intended behavior* of the agent. and as anyone who has built agents knows, they dont always do what you intend
>
> thats why they need to learn/evolve on the job. in order to that, you need:
>
> observability/evals: this is the "observed behavior" of the agent... this is ESPECIALLY important as the agent evolves - you need to keep eyes on how its evolving, and it will probably end up writing tests for itself
>
> governance: no matter how much the agent evolves, there are certain things you want to enforce. who it calls tools on behalf of, how it uses those tools, how much it can spend. this is where governance (best enforced through an llm gateway and tool gateway) are crucial

- quoted @john_ssuh "Agent platform of 2027" 长图（8369 赞）。
- 判断：运行时只定义「意图行为」，agent 实际行为会偏离；自进化必须配可观测/评测（观察行为）与治理（硬约束，LLM 网关 + 工具网关）。
- 互动：320 赞 / 3.51 万浏览 / 37 转推 / 165 回复 / 454 收藏
- ID: 2124654748104302930

### T09 · 2026-11-21 · 公司本体（company ontology）
> "company ontology" is a good way to describe this

- quoted @AnotherCodingX: "Company ontology that is highly configurable and iterative. Imagine future state design that was immediately injected directly into this."
- 判断：把组织知识结构化成可配置、可迭代的本体，是这个方向的准确命名。
- 互动：124 赞 / 1.46 万浏览 / 4 转推 / 20 回复 / 111 收藏
- ID: 2124266060333654423

### T10 · 2026-11-21 · 买了 copilot 却没改变工作方式？
> totally agree with this
>
> a lot of companies will buy copilot or something and then wonder why AI isnt changing how their team works
>
> the knowledge factory is the missing piece

- quoted @AIGuide_: "the model usually isn't the problem, your agents just don't know how your company works... write down what's in your best people's heads..."
- 判断：模型通常不是瓶颈，组织知识缺位才是。
- 互动：125 赞 / 1.42 万浏览 / 6 转推 / 54 回复 / 105 收藏
- ID: 2124265949025235187

### T11 · 2026-11-21 · curator agent 与编辑权分离
> This is pretty common pattern we see - agents (whether main agent or subagents) can't reliably edit the wiki, so you want a separate agent to do all the edits (what I call a curator agent here)

- quoted @himanshutwtxs：不让子 agent 碰 skills/knowledge，子 agent 一改就乱，现在只负责提出修改。
- 判断：知识库的写权限要集中到一个 curator agent，主 agent 与子 agent 只负责读和提出修改。
- 互动：83 赞 / 9227 浏览 / 5 转推 / 52 回复 / 42 收藏
- ID: 2124188957001023548

### T12 · 2026-11-21 · 知识工厂（X Article）
> all our agents at langchain (internal GTM & content agents, LangSmith Engine) have a learning loop with similar pieces
>
> wrote about what we think makes up a "knowledge factory"

- 文章标题：How to build a knowledge factory
- 预览："In order to make AI work for your company, the missing bit is not better models, it's not just more context - it's better knowledge. It's knowledge of how your company works, what standards for..."
- 判断：缺的不是更好的模型、也不是更多上下文，而是「知识」；LangChain 内部 agent 都有类似学习环。
- 互动：4145 赞 / 103.8 万浏览 / 443 转推 / 320 回复 / 12229 收藏
- ID: 2124181216719151585

### T13 · 2026-11-20 · 大多数 agent 运行不是人触发的
> most agent runs are not triggered by humans (and i expect this trend to continue)

- quoted @caspar_br：部署的 MDA 中，由 schedule 启动的运行占比随时间增长。
- 判断：agent 从「人发一条消息跑一次」转向「自调度持续跑」。
- 互动：80 赞 / 6508 浏览 / 2 转推 / 75 回复 / 15 收藏
- ID: 2123853805276348782

### T14 · 2026-11-19 · 目标导向agent 的工具治理
> as agents get more goal oriented, having detailed control over the tools they use (and how they use them, and with whos auth they use them) is crucial

- quoted @LangChain：Tool Gateway 处理 agent 每次工具调用的凭据、身份与访问。
- 判断：目标导向 agent 越自主，越要细粒度控制「用哪些工具、怎么用、以谁的身份用」。
- 互动：73 赞 / 7859 浏览 / 5 转推 / 80 回复 / 25 收藏
- ID: 2123563652464971838

### T15 · 2026-11-19 · context 与 knowledge 的区别
> Knowledge factories! (They call it Knowledge engine but same thing)
>
> Hex is one of the best agent building companies I know! We did a pod with them a year ago where we chatted a bit on an earlier version of this

- quoted @isidoremiller："there is a fundamental difference between 'context' as we have grown to understand it and 'knowledge', which is what we actually prize and desire and what translates into real-world outcomes."
- 判断：认同 context ≠ knowledge；knowledge 才是转化为现实结果的东西。
- 互动：241 赞 / 3.17 万浏览 / 19 转推 / 28 回复 / 324 收藏
- ID: 2123491665092784224

### T16 · 2026-11-19 · 指标定义不一致就是知识工厂的用例
> having inconsistent ways to define revenue is exactly why you'd need knowledge factory for your company!
>
> centralize tacit or implicit knowledge, make those readily available to everyone
>
> a big part of ours at langchain is a bunch of definitions of metrics/skills for fetching data from different systems

- quoted @RamaswmySridhar：多数公司不需要知识工厂，只需要停止对 revenue 有五种不一致定义；agent 只是让这个问题更贵更快地暴露。
- 判断：把隐性知识（指标定义、取数 skill）集中化，是知识工厂最实在的落点。
- 互动：111 赞 / 2.53 万浏览 / 0 转推 / 50 回复 / 29 收藏
- ID: 2123437513809494349

### T17 · 2026-11-19 · 建 agent 就是建知识工厂
> saas runs on software, so everyone is building a software factory
>
> the hardest part of building agents is the context (or knowledge that they have)
>
> if youre building agents, you should be building a knowledge factory

- 判断：软件公司建「软件工厂」，agent 公司真正要建的是「知识工厂」，因为难点在 agent 拥有的上下文/知识。
- 互动：299 赞 / 3.95 万浏览 / 23 转推 / 171 回复 / 146 收藏
- ID: 2123293504164311419

### T18 · 2026-11-18 · LangSmith 也观测你在用的 coding agent
> Langmsith isn't just for agents your building - it's for agents your using
>
> Everyone is using coding agents so we build a dedicated view for those

- quoted @LangChain：coding agent ROI dashboard，跨 harness 与模型供应商，PR 关联 thread，可看合并 PR 的成本与从未产生 PR 的支出。
- 判断：评测对象从「自建 agent」扩大到「你正在使用的第三方 coding agent」，ROI 要按 PR 口径度量。
- 互动：57 赞 / 7042 浏览 / 7 转推 / 41 回复 / 21 收藏
- ID: 2123127685455249854

### T19 · 2026-11-18 · Deep Agents 是基础 harness
> Deepagents!
>
> Best base harness to build on top of

- quoted @sydneyrunkle：deepagents 5000 万下载，一年多前开始，早于 "harness" 成为行业术语；押注 provider-agnostic、开源、能跑长时复杂任务的生产级 harness。
- 判断：harness 是可复用的底座，不是每个 agent 从零写。
- 互动：62 赞 / 7636 浏览 / 7 转推 / 21 回复 / 16 收藏
- ID: 2123108957560742315

### T20 · 2026-11-17 · Trace 治理的默认值
> trace data contains a ton of valuable insights to mine, but also a lot of sensitive data you need to manage carefully
>
> these three new controls stack up nicely to enable responsible trace governance:
> - by default, trace everything to langsmith, but restrict access to inputs/ouputs. this lets people see number of calls, tools getting invoked, etc; but restricts any sensitive info
> - when a customer complains, get their permission and enable a small set of engineers to see inputs/outputs for their bad traces
>
> sounds simple/basic/boring, but security and governance is really important to get right for data like traces which can contain sensitive info!

- 判断：trace 全采但默认隐藏输入输出；出问题经授权后小范围放开。治理是「无聊但必须做对」的事。
- 互动：46 赞 / 6129 浏览 / 3 转推 / 35 回复 / 13 收藏
- ID: 2122757916398862740

### T21 · 2026-11-17 · 主动式 agent 是下一波
> proactive agents are the next wave

- 互动：426 赞 / 5.2 万浏览 / 28 转推 / 71 回复 / 617 收藏
- ID: 2122738437761757434

### T22 · 2026-11-16 · 从任务到目标（X Article）
> as models get more capable, we see them moving from doing tasks towards pursuing goals
>
> this is changes what an agent does, what it needs, how its built, and we interact with it

- 文章标题：From tasks to goals
- 预览："Tasks are: Write this email / Draft this blog / Fix this bug. Goals are: Reduce my coordination burden while..."
- 判断：任务→目标的转变会同时改变 agent 做什么、需要什么、怎么建、怎么交互。
- 互动：315 赞 / 3.34 万浏览 / 32 转推 / 110 回复 / 384 收藏
- ID: 2122391663889039828

### T23 · 2026-11-14 · 目标要围绕「容易给反馈」来设计
> the key insight i learned from @mgarimella was to design goals around what you can give feedback on more easily
>
> feedback (used to align the agent with your mental model of what it should do) is the hardest thing to extract from users
>
> so the more you can design your system (ui, goals, etc) around making that easy to do - the better!

- quoted 自己的 Goal Engineering 文章（645 赞 / 10.6 万浏览 / 1194 收藏）。
- 判断：反馈是让用户把脑中模型对齐给 agent 的最难环节；UI 与目标设计都要围绕「让反馈容易」。
- 互动：192 赞 / 1.55 万浏览 / 18 转推 / 72 回复 / 208 收藏
- ID: 2121636034303905911

### T24 · 2026-11-14 · Goal Engineering：如何设计目标（X Article）
> as agents move towards working on goals, it becomes important to design those goals correctly
>
> wrote with @mgarimella on some lessons learned at actively!

- 文章标题：Goal Engineering: How to Design Goals
- 预览：与 Actively AI 的 Mihir Garimella、Anshul Gupta 合写；agent 能承担的任务范围近年来急剧扩大。
- 互动：645 赞 / 10.6 万浏览 / 78 转推 / 147 回复 / 1194 收藏
- ID: 2121635683999883577

### T25 · 2026-11-13 · 融资 3 亿美元 / 估值 30 亿
> Today we announced that LangChain raised $300M at a $3B valuation.
>
> We think agents will transform the economy, and the companies that own their intelligence will build lasting competitive advantages.
>
> That's why we're building LangSmith, the framework-agnostic platform to run,

- 判断：持有自身智能（知识/改进闭环）的公司才有持久优势；LangSmith 定位框架无关。
- 互动：1336 赞 / 16.9 万浏览 / 100 转推 / 268 回复 / 272 收藏
- ID: 2121279222912352574

### T26 · 2026-11-11 · 从 context engineering 到 goal engineering
> c̵o̵n̵t̵e̵x̵t̵ ̵e̵n̵g̵i̵n̵e̵e̵r̵i̵n̵g̵
>
> h̵a̵r̵n̵e̵s̵s̵ ̵e̵n̵g̵i̵n̵e̵e̵r̵i̵n̵g̵
>
> goal engineering

- 判断：用删除线表达演进——context engineering → harness engineering → goal engineering，当前落点是目标工程。
- 互动：819 赞 / 9.18 万浏览 / 58 转推 / 246 回复 / 186 收藏
- ID: 2120330156325867529

---

## 置顶长文（2026-08-07）

### P01 · Why managed agents are the next big thing in agent building
- 标题原文见 pinned tweet（2085780032031760694，1036 赞 / 43 万浏览 / 123 转推 / 78 回复 / 1888 收藏）。
- 预览："Today we're launching Managed Deep Agents - the easiest way to build, run and deploy production agents."
- 仅作方向标注，正文未纳入 T 锚点。
