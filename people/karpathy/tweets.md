# @karpathy 原始推文底稿

> 来源：https://x.com/karpathy
> 抓取时间：2026-11-28
> 数据范围：2026-02-24 ~ 2026-11-26（两页，30 条原创推文，按时间倒序）
> 账号：Andrej Karpathy，448 万粉丝，蓝色认证，10179 条推文，加入 Anthropic（2026-05）
> 说明：只收录 karpathy 本人原创推文；引用他人推文的内容仅在标注 `quoted` 时保留上下文，不计入其本人观点。互动数据为抓取时刻快照。

---

## 2026-11

### T01 · 2026-11-26 · 文明地图实验
> I asked Claude to populate a Civilization-style game map with real data from the US. Opus 5.5 downloaded and parse a ton of public data and 7 hours and 45K lines of code later... it works :)

- 31 个真实数据源（Census/BEA/BLS/EIA/NOAA/USGS/DoD/NPS/FAA/FEMA/CDC…），统一到 25km 六边形网格
- 把数据翻译成「文明语言」：Gold yield = GDP，San Jose 得到 Campus，Detroit 是 "Motor city"；1/4 圣何塞工人是工程师/码农/科学家 vs 全国 1/14
- 19 个观察透镜、524 都市 City View、Explorer 支持 3100+ 县任意列转表格/散点
- 用 Claude Code desktop、Opus 5.5 medium + ultracode
- "I don't exactly know where I was going with this but it's really fun to browse and play with."
- 互动：28.6k 赞 / 297 万浏览 / 2.4k 转推 / 16.3k 收藏
- ID: 2125779541952246039

### T02 · 2026-11-07 · TristanTube
> Earlier this week Tristan published his top YouTube channels... Which looked excellent so clearly I had to turn it into TristanTube: 47K super nerdy videos + TV mode for laid back watching. (One-shotted with Claude Code in 3 minutes)

- 互动：9.6k 赞 / 116 万浏览 / 801 转推

### T03 · 2026-11-01 · HackerTube（周末 hack）
> Weekend hack: HackerTube. I was annoyed with YouTube's recommendations so I had Claude filter down 43M comments over 20 years of HN to 6,454 videos that keep being recommended. *Significantly* better viewing experience, ~2 hours with Opus 5.5

- 无登录、状态存在本地浏览器；缩略图取视频中段代表帧而非 A/B 测试封面
- 数据 zip 开放，"point your Claude at it and ask for your own version"
- 亲自说的手动工作只有三件：Google Cloud 建 API key、开 VPS、买域名；其余 IP 给 Claude 让它 update/secure/harden/deploy
- "Many awesome projects that would have normally taken weeks/months even can now be few-shotted for breakfast. What else are we not thinking of."
- 互动：52.9k 赞 / 611 万浏览 / 4.9k 转推 / 43.9k 收藏

---

## 2026-10

### T04 · 2026-10-11 · LLM 能力认知漏斗（重发 4 月推文）
> Dusting off this tweet from April because this gap in shared understanding of LLM capability is *widening*. It's now less "two groups of people speaking past each other" and more a sharp funnel.

- 四层人口分布：~60 亿人（75%）几乎没接触 LLM；10-20 亿（20%）偶尔用免费版、当成更好的搜索/写作助手；~2000 万（0.2%）专业用前沿模型做数学/代码，几周的项目一个 prompt 完成；~5000 人（0.00006%）内部访问前沿系统，看到的是数千 agent 协作数周做软件大工程、挖 0day、机器速度攻防、发现新科学
- 漏斗三因素：① 影响随野心/问题规模/时间跨度放大（消费 vs 专业维度）；② 系统的 jaggedness——能力在数字化、可验证、经济价值高的领域达到峰值，因为 RL 用可验证奖励、按收入潜力策划环境分布（领域维度）；③ 访问权：免费/付费/内部
- "the majority of professionals still see only a modest uplift. And a small sliver of professionals are experiencing the vertigo of the curve going vertical. And it is all happening at the same time."
- 互动：44.5k 赞 / 709 万浏览 / 6k 转推 / 30.3k 收藏

### T05 · 2026-10-02 · Land or Water eval
> Cool eval. Simply ask an LLM "Land or Water?" and give it a latitude and longitude coordinate as text. Ask 16,200 times, plot as image. The models know. From compressing the internet.

- 互动：19.7k 赞 / 166 万浏览

### T06 · 2026-10-02 · 理解 LLM 输出的格式阶梯
> We'll be spending a lot more time trying to understand the outputs of language models. A few thoughts, tips & tricks:

- 阶梯：Writing → Diagrams/images → Web pages（"in HTML"）→ Explainer videos（最看好）
- 技巧：让 LLM 用 ASD-STE100（航空维护文档受控语言）解释，可读性强；"80% of the way to ASD-STE100" 软化
- 最看好的输出：定制解释视频，"Create a 3b1b style video explainer on X. Use my ElevenLabs API key for audio narration"
- "As LLMs get better, they will do more and more of the legwork autonomously, and a lot more of our work will rise up the abstractions into oversight and understanding."
- "you can ask for large, custom, discardable software artifacts (e.g. web apps, video explainers) that would have never made sense to create before"
- 互动：57k 赞 / 829 万浏览 / 6.8k 转推 / 83k 收藏

---

## 2026-07

### T07 · 2026-07-21 · 长时间语音 ramble 工作法
> One pattern I find useful for working with LLMs is a nice long ramble session. Sometimes the LLM needs more bits to understand what you're trying to achieve, but you're too lazy to type them. In these cases I like to lean back, switch to /voice and just ramble for like 10 minutes, total mess, anything goes, full stream of consciousness.

- 有时开头声明 "switching to speech recognition sorry for any typos..."，有时做成几轮小访谈
- "the LLMs are somehow very good at reconstructing long incoherent rambles and often their echo of your own tangle of thoughts comes out quite a bit cleaner than what you started with. The result is that you improve the mind meld and have to correct things less from that point on."
- 互动：50.3k 赞 / 450 万浏览 / 4k 转推

---

## 2026-06

### T08 · 2026-06-23 · LLM UI/UX 第三次重构
> This is a new paradigm for interacting with Claude that is significantly more "inline" with all the other human activity org-wide. Once you do all of the under the hood engineering work to make this "just work" (e.g. across tools, integrations, compute environments, memory, security, etc.), Claude basically joins the team in a seamless way.

- "Imo this is the 3rd major redesign of LLM UIUX. The first paradigm was that the LLM is a website you go to, the second was that it is an app you download to your computer. This third one is that it is a self-contained, persistent, asynchronous entity with org-wide tools and context, working alongside teams of humans."
- quoted: Claude Tag 发布（Slack 里作为团队成员，可 tag 委派任务）
- 互动：23.6k 赞 / 851 万浏览

### T09 · 2026-06-12 · SpaceX
> In awe of SpaceX and its story - past, present and the future. You can think about it in 10+ different ways and continue re-blowing your mind in circles. Huge congrats to the team! 🚀

### T10 · 2026-06-09 · Claude Fable 5 评价
> This is a super exciting release - Claude Fable 5 is the same underlying model as Mythos but with added safeguards. The benchmarks are great and it's SOTA on everything by a margin but I'll add that *qualitatively* also, this is a major-version-bump-deserving step change forward (imo of the same order as Claude 4.5 was in November), peaking especially for long problem-solving sessions on very difficult problems.

- "it's never felt this tempting to stop looking at the code at all (but don't do this in prod!)"
- "The Jevon's paradox kicks in and I feel my own demand for software growing substantially. You can ask for anything - explainers, visualizers, dashboards, bespoke single-use apps... 'Free your mind' (Matrix ref)."
- 互动：25.5k 赞 / 325 万浏览

---

## 2026-05

### T11 · 2026-05-19 · 加入 Anthropic
> Personal update: I've joined Anthropic. I think the next few years at the frontier of LLMs will be especially formative. I am very excited to join the team here and get back to R&D. I remain deeply passionate about education and plan to resume my work on it in time.

- 互动：148.6k 赞 / 2814 万浏览 / 10.8k 转推（全样本互动最高）

### T12 · 2026-05-11 · 输出格式演进 + 人-AI 心流接口
> This works really well btw, at the end of your query ask your LLM to "structure your response as HTML", then view the generated file in your browser.

- "imo audio is the human-preferred input to AIs but vision (images/animations/video) is the preferred output from them. Around a ~third of our brains are a massively parallel processor dedicated to vision, it is the 10-lane superhighway of information into brain."
- 演进链：1) raw text → 2) markdown → 3) HTML → …n) interactive neural videos/simulations；"extrapolation ends in some kind of interactive videos generated directly by a diffusion neural net"
- "I feel a need to point/gesture to things on the screen, similar to all the things you would do with a person physically next to you and your computer screen."
- "the input/output mind meld between humans and AIs is ongoing and there is a lot of work to do and significant progress to be made, way before jumping all the way into neuralink-esque BCIs"
- 互动：19.4k 赞 / 412 万浏览

---

## 2026-04

### T13 · 2026-04-30 · 反复引用的话
> This is the the quote I've been citing a lot recently.
> quoted: "you can outsource your thinking but you cannot outsource your understanding" (@yacineMTB)

### T14 · 2026-04-30 · Sequoia Ascent 2026 炉边谈话要点
> Fireside chat at Sequoia Ascent 2026... The first theme I tried to push on is that LLMs are about a lot more than just speeding up what existed before (e.g. coding). Three examples of new horizons:

- ① menugen：可被 LLM 完全吞掉的应用，无传统代码，输入图像输出图像
- ② install .md skills 而非 install .sh scripts：LLM 是高级英语解释器，能针对你的环境智能安装、就地 debug
- ③ LLM knowledge bases：对非结构化知识做计算，传统代码根本不可能
- "in every new paradigm change, the obvious things are always in the realm of speeding up or improving what existed, but here we have examples of functionality that either suddenly perhaps shouldn't even exist (1,2), or was fundamentally not possible before (3)."
- jaggedness 解释：同一个 artifact 能重构 10 万行代码，却让你走去洗车店洗车。来源是可验证性 + 经济学——revenue/TAM 决定前沿实验室在 RL 训练数据分布里打包什么。"You're either in the data distribution (on the rails of the RL circuits) and flying or you're off-roading in the jungle with a machete."
- 第三主题：agent-native economy——产品服务分解为 sensors / actuators / logic（跨 1.0/2.0/3.0 计算范式），让信息对 LLM 最大程度 legible，agentic engineering 的技能与招聘
- 互动：6.2k 赞 / 137 万浏览

### T15 · 2026-04-04 · Farzapedia / 个人化范式
> Farzapedia, personal wikipedia of Farza, good example following my Wiki LLM tweet. I really like this approach to personalization in a number of ways, compared to "status quo" of an AI that allegedly gets better the more you use it or something:

- ① Explicit：记忆产物显式可导航（wiki），你能看到 AI 知道/不知道什么，可检查管理
- ② Yours：数据在你本地，不在某 AI 提供商系统里无法导出
- ③ File over app：记忆是通用格式文件集合（图像、markdown），可互操作，agent 能对整个 Unix 工具集使用
- ④ BYOAI：Claude/Codex/OpenCode 随便插，甚至可微调开源模型让它"在权重里"知道你
- "imo 'agent proficiency' is a CORE SKILL of the 21st century. These are extremely powerful tools - they speak English and they do all the computer stuff for you."

### T16 · 2026-04-04 · AI 让政府可被反向看见
> Something I've been thinking about - I am bullish on people (empowered by AI) increasing the visibility, legibility and accountability of their governments.

- "Historically, it is the governments that act to make society legible (e.g. 'Seeing like a state')... but with AI, society can dramatically improve its ability to do this in reverse."
- 瓶颈不是 access（政府发布海量数据），是 intelligence——处理原始数据、结合领域专长、推导洞察的能力；4000 页 omnibus bill 法律上透明，实践中不透明
- 举例：预算核算、立法 diff 追踪、投票与立场对照、游说影响图（lobbyist→firm→client→legislator→committee→vote→regulation）、采购合同、监管俘获预警、司法模式、竞选资金；地方政府更有趣（覆盖少）：市议会、分区、警务、学校、公用事业
- "the same tools can easily cut the other way and it's worth being very mindful of that, but I lean optimistic overall"

### T17 · 2026-04-02 · LLM Knowledge Bases（长文）
> Something I'm finding very useful recently: using LLMs to build personal knowledge bases for various topics of research interest. In this way, a large fraction of my recent token throughput is going less into manipulating code, and more into manipulating knowledge (stored as markdown and images).

- Data ingest：源文档（文章/论文/repo/数据集/图像）进 raw/，LLM 增量"编译"成 wiki（.md 目录结构），含摘要、反向链接、概念分类、文章、互链；用 Obsidian Web Clipper 转 md，热键下载图片到本地
- IDE：Obsidian 作前端看 raw/编译 wiki/可视化；"the LLM writes and maintains all of the data of the wiki, I rarely touch it directly"
- Q&A：wiki 够大后（某研究 ~100 篇 ~40 万词），让 agent 做复杂问答；"I thought I had to reach for fancy RAG, but the LLM has been pretty good about auto-maintaining index files and brief summaries"
- Output：markdown / slides（Marp）/ matplotlib 图，再回 Obsidian；"my own explorations and queries always 'add up' in the knowledge base"
- Linting：LLM 健康检查——找不一致、补缺（联网搜索）、找新文章候选连接
- Further：合成数据 + 微调，让 LLM 在权重里"知道"数据
- "it's the domain of the LLM. I think there is room here for an incredible new product instead of a hacky collection of scripts."
- 互动：61k 赞 / 2205 万浏览 / 7.4k 转推 / 108k 收藏（样本浏览/收藏最高）

---

## 2026-03

### T18 · 2026-03-31 · npm axios 供应链攻击
> New supply chain attack this time for npm axios, the most popular HTTP client library with 300M weekly downloads.

- 扫描自己系统发现 googleworkspace/cli 的依赖未 pin；"if I did this earlier today the code would have resolved to latest and I'd be pwned"
- 可部分用本地设置防御（release-age constraints、容器），但"ultimately the defaults of package management projects (pip, npm etc) have to change so that a single infection does not spread through users at random and at scale via unpinned dependencies"

### T19 · 2026-03-28 · 让 LLM 论证反面
> - Drafted a blog post - Used an LLM to meticulously improve the argument over 4 hours. - Wow, feeling great, it's so convincing! - Fun idea let's ask it to argue the opposite. - LLM demolishes the entire argument and convinces me that the opposite is in fact true. - lol

- "The LLMs may elicit an opinion when asked but are extremely competent in arguing almost any direction. This is actually super useful as a tool for forming your own opinions, just make sure to ask different directions and be careful with the sycophancy."
- 互动：30.9k 赞 / 355 万浏览

### T20 · 2026-03-26 · DevOps 才是真瓶颈
> When I built menugen ~1 year ago, I observed that the hardest part by far was not the code itself, it was the plethora of services you have to assemble like IKEA furniture to make it real, the DevOps: services, payments, auth, database, security, domain names, etc...

- 愿景：告诉 agent "build menugen"，它自己浏览服务、读文档、拿 API key、debug、部署
- "the entire DevOps lifecycle has to become code, in addition to the necessary sensors/actuators of the CLIs/APIs with agent-native ergonomics. And there should be no need to visit web pages, click buttons, or anything like that for the human."

### T21 · 2026-03-24 · litellm PyPI 供应链攻击（长文）
> Software horror: litellm PyPI supply chain attack. Simple `pip install litellm` was enough to exfiltrate SSH keys, AWS/GCP/Azure creds, Kubernetes configs, git credentials, env vars (all your API keys), shell history, crypto wallets, SSL private keys, CI/CD secrets, database passwords.

- litellm 9700 万下载/月，且传染依赖它的项目（如 dspy 依赖 litellm>=1.64.0）
- 投毒版本上线 <1 小时；因攻击者 vibe code 的 bug 被发现（MCP 插件拉入 litellm，机器内存爆掉崩溃）
- "Supply chain attacks like this are basically the scariest thing imaginable in modern software. Every time you install any dependency you could be pulling in a poisoned package anywhere deep inside its entire dependency tree."
- "Classical software engineering would have you believe that dependencies are good (we're building pyramids from bricks), but imo this has to be re-evaluated, and it's why I've been so growingly averse to them, preferring to use LLMs to 'yoink' functionality when it's simple enough and possible."
- 互动：27.4k 赞 / 6667 万浏览 / 5.2k 转推 / 13.3k 收藏（浏览最高）

### T22 · 2026-03-21 · 播客致谢
> Thank you Sarah, my pleasure to come on the pod! And happy to do some more Q&A in the replies.
> quoted: NoPriorsPod 新访谈——engineering 相变、AI psychosis、claws、AutoResearch、SETI-at-Home 式运动、模型格局、二阶效应

### T23 · 2026-03-11 · 智能断电
> My autoresearch labs got wiped out in the oauth outage. Have to think through failovers. Intelligence brownouts will be interesting - the planet losing IQ points when frontier AI stutters.

### T24 · 2026-03-08 · autoresearch 的下一步：大规模异步协作
> The next step for autoresearch is that it has to be asynchronously massively collaborative for agents (think: SETI@home style). The goal is not to emulate a single PhD student, it's to emulate a research community of them.

- 现状：同步生长单一 commit 线程；原 repo 更像种子，应能长出各方向/各计算平台的 agent commit
- Git(Hub) "almost but not really suited"——默认假设一个 master 分支，临时 fork 成 PR 再合并；你想要的是"adopt and accumulate branches of commits"，永不真合并
- 原型：让 agent 写 Discussion 总结隔夜运行；或 PR 保留精确 commit 但只"采纳"不合并；让 agent 先读 Discussions/PRs（GitHub CLI）找灵感，再把发现写成小"论文"贡献回去
- "Existing abstractions will accumulate stress as intelligence, attention and tenacity cease to be bottlenecks."

### T25 · 2026-03-05 · 持续学习 / 长期记忆
> My guess is that you can get quite far even in the current paradigm by introducing a number of memory ops as "tools" and throwing them into the mix in RL. E.g. current compaction and memory implementations are crappy, first, early examples that were somewhat bolted on, but both can be fairly easily generalized and made part of the optimization as just another tool during RL.

- "clearly people are capable of some weight-based updates (my personal suspicion - mostly during sleep). So there should be even more room for more exotic approaches for long-term memory that do change the weights, but exactly - the details are not obvious. This is a lot more exciting, but also more into the realm of research outside of the established prod stack."

---

## 2026-02

### T26 · 2026-02-27 · 8 agent 并行研究实验（失败复盘）
> I had the same thought so I've been playing with it in nanochat. E.g. here's 8 agents (4 claude, 4 codex), with 1 GPU each running nanochat experiments... The TLDR is that it doesn't work and it's a mess... but it's still very pretty to look at :)

- 尝试的编排：8 独立研究员 / 1 首席科学家 + 8 初级研究员；每个研究程序 = git branch，科学家 fork feature branch，git worktree 隔离，简单文件通信，跳过 Docker/VM（ instructions 足够防干扰），tmux 网格交互式会话（像 Teams）可"接管"，不用 -p
- 失败根因："the agents' ideas are just pretty bad out of the box, even at highest intelligence. They don't think carefully though experiment design, they run a bit non-sensical variations, they don't create strong baselines and ablate things properly, they don't carefully control for runtime or flops."
- 具体例子：agent 昨天"发现"加大 hidden size 改善 validation loss——在无限数据 regime 下更大网络本来 loss 就更低，且训练更久，纯伪结果，还得他亲自指出
- 关键判断："They are very good at implementing any given well-scoped and described idea but they don't creatively generate them."
- 升华："the goal is that you are now programming an organization (e.g. a 'research org') and its individual agents, so the 'source code' is the collection of prompts, skills, tools, etc. and processes that make it up. E.g. a daily standup in the morning is now part of the 'org code'."
- "given an arbitrary task, how quickly does your research org generate progress on it?"

### T27 · 2026-02-27 · 人机协作比例的 80/20
> Cool chart showing the ratio of Tab complete requests to Agent requests in Cursor. With improving capability, every point in time has an optimal setup that keeps changing and evolving and the community average tracks the point. None -> Tab -> Agent -> Parallel agents -> Agent Teams (?) -> ???

- "If you're too conservative, you're leaving leverage on the table. If you're too aggressive, you're net creating more chaos than doing useful work."
- "The art of the process is spending 80% of the time getting work done in the setup you're comfortable with and that actually works, and 20% exploration of what might be the next step up even if it doesn't work yet."

### T28 · 2026-02-25 · 编程已面目全非 / 12 月拐点
> It is hard to communicate how much programming has changed due to AI in the last 2 months: not gradually and over time in the "progress as usual" way, but specifically this last December. There are a number of asterisks but imo coding agents basically didn't work before December and basically work since.

- 实例：给 agent 本地 DGX Spark 的 IP 和账密，让它 ssh keys、vLLM、下载 bench Qwen3-VL、视频推理服务端点、web UI dashboard、systemd、记忆笔记、markdown 报告——30 分钟自己跑完，中途遇问题自己查资料解决，"I didn't touch anything"
- "You're not typing computer code into an editor like the way things were since computers were invented, that era is over. You're spinning up AI agents, giving them tasks *in English* and managing and reviewing their work in parallel."
- "The biggest prize is in figuring out how you can keep ascending the layers of abstraction to set up long-running orchestrator Claws with all of the right tools, memory and instructions that productively manage multiple parallel Code instances for you."
- "It's not perfect, it needs high-level direction, judgement, taste, oversight, iteration and hints and ideas... especially for tasks that are well-specified and where you can verify/test functionality. The key is to build intuition to decompose the task just right."
- "this is nowhere near 'business as usual' time in software."
- 互动：36.7k 赞 / 518 万浏览 / 4.6k 转推

### T29 · 2026-02-25 · MatX / 内存-计算编排
> With the coming tsunami of demand for tokens, there are significant opportunities to orchestrate the underlying memory+compute *just right* for LLMs.

- 芯片制造带来两个截然不同的内存池：片上 SRAM（紧邻计算单元、极快、容量极低）vs 片外 DRAM（容量极高、但要通过长吸管吸）；叠加 systolic arrays、numerics 等架构细节
- "The design of the optimal physical substrate and then the orchestration of memory+compute across the top volume workflows of LLMs (inference prefill/decode, training/finetuning, etc.) with the best throughput/latency/$ is probably today's most interesting intellectual puzzle with the highest rewards (\cite 4.6T of NVDA)."
- 最关键的 workflow（inference decode + 长上下文紧 agentic loop）恰好是现有两大阵营（HBM-first NVIDIA / SRAM-first Cerebras）都最难同时做到的

### T30 · 2026-02-24 · CLI 与 Build for Agents
> CLIs are super exciting precisely because they are a "legacy" technology, which means AI agents can natively and easily use them, combine them, interact with them via the entire terminal toolkit.

- 例：Polymarket CLI + GitHub CLI；让 agent 建终端 dashboard（~3 分钟）或 web app，作为更大 pipeline 的模块
- 产品自检清单："are your legacy docs (for humans) at least exportable in markdown? have you written Skills for your product? can your product/service be usable via CLI? Or MCP?"
- "It's 2026. Build. For. Agents."
- 互动：11.7k 赞 / 218 万浏览
