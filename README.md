<div align="center">
  <img src="assets/header.svg" alt="Persona Distill" width="100%">

  <p>
    <a href="https://whykathy.github.io/persona-distill/"><img src="https://img.shields.io/badge/在线首页-live-22c55e?style=for-the-badge&logo=githubpages&logoColor=white" alt="首页"></a>
    <img src="https://img.shields.io/badge/页码锚点-可回溯-0ea5e9?style=for-the-badge" alt="anchored">
    <img src="https://img.shields.io/badge/质检-check__distill.py-10b981?style=for-the-badge" alt="QC">
    <img src="https://img.shields.io/badge/可直接调用-user--invocable-a855f7?style=for-the-badge" alt="invocable">
  </p>

  <p>
    <a href="https://github.com/WhyKathy/persona-distill"><img src="https://img.shields.io/badge/仓库-persona--distill-181717?style=flat-square&logo=github" alt="仓库"></a>
    <a href="https://github.com/WhyKathy/book-sources"><img src="https://img.shields.io/badge/私有原文仓-book--sources-b45309?style=flat-square&logo=github" alt="私有仓"></a>
    <img src="https://img.shields.io/badge/源文本-零原文入库-64748b?style=flat-square" alt="no source">
  </p>
</div>

把一个人的公开表达（X/Twitter、博客、访谈）或一本书，蒸馏成 AI Agent 可直接调用的紧凑 `SKILL.md`。

---

## 🎯 能用来干什么

| | 场景 | 怎么说 |
|:--:|------|--------|
| 🔍 | **视角咨询** | 「用 Karpathy 的视角审我这个 Agent 进化方案」 |
| 🥔 | **工程复盘** | 「用土豆姐的视角看我这个编码循环哪里是瓶颈」 |
| 📊 | **评审计量** | 「用 Hamel 的视角看我这个 eval 能不能信」 |
| ⚙️ | **架构盘点** | 「用 Harrison 的视角看我这个 agent 平台缺什么」 |
| 📡 | **趋势排伪** | 「用 swyx 的视角判断这个模型发布是不是 hype」 |
| 🛠️ | **工具实测** | 「用 Simon 的视角设计一个可复现的评测」 |
| 🧭 | **Agent 架构** | 「用姚顺雨的视角看我该先补 eval 还是先补训练」 |
| 💰 | **算力算账** | 「用 Dylan 的视角审这个云账单和模型选型」 |
| 🔬 | **安全审计** | 「用 Neel 的视角判断这份安全报告能不能信」 |
| ✍️ | **表达重构** | 「按金字塔原理重组这段汇报」 |
| ⚔️ | **多视角质疑** | 装几个 persona，让它们互相 challenge 你的判断 |

> [!NOTE]
> 产物是从有限样本归纳的**解释性框架**，不是本人。用于借一个高质量对抗视角，不用于事实核查或投资建议。边界见文末「局限」。

## 📚 已收录

### 🧠 人物

| 头像 | slug | 对象 | 语料 | 规模 | 来源 |
|:----:|------|------|------|:----:|------|
| <img src="assets/avatars/karpathy.jpg" width="44" height="44" alt="Andrej Karpathy"> | [`karpathy`](people/karpathy/) | Andrej Karpathy | 30 条原创推文（2026-02~11） | 68 行 | [x.com/karpathy](https://x.com/karpathy) |
| <img src="assets/avatars/poteto.jpg" width="44" height="44" alt="Lauren Tan"> | [`poteto`](people/poteto/) | 🥔 Lauren Tan（土豆姐） | 35 条原创推文（2026-11~12） | 67 行 | [x.com/poteto](https://x.com/poteto) |
| <img src="assets/avatars/hamel-husain.jpg" width="44" height="44" alt="Hamel Husain"> | [`hamel-husain`](people/hamel-husain/) | 📊 Hamel Husain | 32 条原创推文（2026-09~12） | 66 行 | [x.com/HamelHusain](https://x.com/HamelHusain) |
| <img src="assets/avatars/harrison-chase.jpg" width="44" height="44" alt="Harrison Chase"> | [`harrison-chase`](people/harrison-chase/) | ⚙️ Harrison Chase | 26 条原创推文（2026-11~12） | 66 行 | [x.com/hwchase17](https://x.com/hwchase17) |
| <img src="assets/avatars/swyx.jpg" width="44" height="44" alt="swyx"> | [`swyx`](people/swyx/) | 📡 swyx（Shawn Wang） | 18 条原创推文（2026-11~12） | 66 行 | [x.com/swyx](https://x.com/swyx) |
| <img src="assets/avatars/simon-willison.jpg" width="44" height="44" alt="Simon Willison"> | [`simon-willison`](people/simon-willison/) | 🛠️ Simon Willison | 19 条原创推文（2026-10~12） | 66 行 | [x.com/simonw](https://x.com/simonw) |
| <img src="assets/avatars/shunyu-yao.jpg" width="44" height="44" alt="Shunyu Yao"> | [`shunyu-yao`](people/shunyu-yao/) | 🧭 姚顺雨（Shunyu Yao） | 26 条原创推文（2025-01~2026-11） | 66 行 | [x.com/ShunyuYao12](https://x.com/ShunyuYao12) |
| <img src="assets/avatars/dylan-patel.jpg" width="44" height="44" alt="Dylan Patel"> | [`dylan-patel`](people/dylan-patel/) | 💰 Dylan Patel | 20 条原创推文（2026-09~11） | 66 行 | [x.com/dylan522p](https://x.com/dylan522p) |
| <img src="assets/avatars/neel-nanda.jpg" width="44" height="44" alt="Neel Nanda"> | [`neel-nanda`](people/neel-nanda/) | 🔬 Neel Nanda | 24 条原创推文（2026-10~12） | 66 行 | [x.com/NeelNanda5](https://x.com/NeelNanda5) |

<sub>头像抓取自各自公开 X 资料页，版权归本人所有。</sub>

### 📖 书籍

| slug | 书名 | 摘录 | 规模 | 私有原文 |
|------|------|------|:----:|---------|
| [`pyramid-principle`](books/pyramid-principle/) | 🟡 金字塔原理（Minto，2010 中译） | 312 页 🔍OCR + 9 锚点 | 88 行 | `pyramid-principle-minto-2010.pdf` |
| [`difficult-conversations`](books/difficult-conversations/) | 🟢 高难度谈话（Stone/Patton/Heen，1999） | 272 页 📄文本层 + 双锚点 | 78 行 | `difficult-conversations-stone-1999.pdf` |
| [`made-to-stick`](books/made-to-stick/) | 🟠 让创意更有黏性（Heath 兄弟，2007） | 225 页 📄文本层 + 双锚点 | 71 行 | `made-to-stick-heath-2007.pdf` |
| [`thinking-in-bets`](books/thinking-in-bets/) | 🔴 对赌（Annie Duke，2018） | 266 页 📄文本层 + 双锚点 | 75 行 | `thinking-in-bets-duke-2018.pdf` |
| [`thinking-in-systems`](books/thinking-in-systems/) | 🔵 系统之美（Meadows，2008） | 235 页 📄文本层 + 双锚点 | 76 行 | `thinking-in-systems-meadows-2009.pdf` |
| [`mom-test`](books/mom-test/) | 🟣 The Mom Test（Fitzpatrick，2013） | 120 页 📄文本层 + 双锚点 | 75 行 | `mom-test-fitzpatrick-2013.pdf` |

**每一本的差异化**：不是重复网上已有的二手框架，而是补入原书里被集体漏掉的部分。

| 书 | 网上主流 distilled | ✅ 本版补入的原书缺口 |
|---|---|---|
| 金字塔原理 | 结论先行 + MECE + SCQA 表达层 | 界定问题 R1/R2、诊断框架 vs 逻辑树、缺乏思想句 |
| 高难度谈话 | 准备-交付-跟进、SBI、三段话术 | 身份对话 And Stance、第三方故事、接收反馈/道歉 |
| 让创意更有黏性 | SUCCESs checklist + 评分表 | Gap Theory 先开后合、Sinatra Test、Velcro 记忆、Semantic Stretch、三种故事结构 |
| 对赌 | resulting、概率化、Wanna Bet、EV | Buddy System、CUDOS 异议、后悔前置、Ulysses 契约、premortem |
| 系统之美 | 存量流量、回路、基模、12 杠杆点 | 原书附录官方汇总：系统原则、15 条生活准则、陷阱出路清单 |
| The Mom Test | 三规则、坏数据、好坏问题对照 | 承诺与推进、对话货币、找对话/选客户/跑流程、复盘信号清单 |

## ⚡ 安装与使用

```bash
cp -r people/karpathy         ~/.workbuddy/skills/karpathy-persona
cp -r books/pyramid-principle ~/.workbuddy/skills/pyramid-principle
# Claude Code 换用 ~/.claude/skills/
```

安装后直接在对话里说触发词即可，例如「用 Karpathy 的视角看…」「按金字塔原理重组这段」。

> [!TIP]
> 只装你当下要用的。skill 一多，激活判断会互相干扰——按需装、用完删，比一次性装满更有效。

## 🧩 新增蒸馏产物

一个产物 = 一个自包含目录，复制整个目录到 skills 目录即可用。

```text
people/<slug>/     # 人物人格：SKILL.md + tweets.md（公开表达，可直接放）
books/<slug>/      # 书籍蒸馏：SKILL.md + sources/（只放摘录与指针，不放原文）
```

### 👤 人物（X/Twitter）

1. `username → 数字 ID → 分页推文`：AgentEarth 的 `ae_x_twitter_getusersbyusername` + `ae_x_twitter_getusersposts`
2. 整理 `tweets.md`：只收本人原创，按时间倒序，保留互动数据与引用上下文，编号 T01…
3. 归纳 `SKILL.md`：抽思维模型 + 启发 + 表达 DNA，每条结论标 T 编号
4. 安装：`cp -r people/<slug> ~/.workbuddy/skills/<slug>`

### 📗 书籍（原文不进公开仓）

本仓库只放蒸馏产物和摘录，**不放 PDF/EPUB 原文**。原文存私有仓 `book-sources`，靠 `manifest.json` 的指针 + SHA256 关联。`.gitignore` 已排除 `*.pdf` `*.epub` `*.mobi` `*.azw3`。

| 模式 | 公开仓库放 | 私有仓放 | 适用 |
|:----:|-----------|---------|------|
| **A** 纯摘录 | `SKILL.md` + `sources/notes.md`（摘录 + 页码锚点） | 无（`private_ref: null`） | 不允许留存原文，或不需要复核 |
| **B** 指针引用 ⭐ | 同 A + `sources/manifest.json` | PDF 原文，文件名与 `private_ref` 对应 | 需要复核 / 未来重蒸馏 / 多版本比对 |

流程：

1. 原文放私有仓，命名 `<book-slug>-<author>-<year>.<ext>`；算 SHA256（`shasum -a 256 file.pdf`）
2. 在 `books/<slug>/sources/notes.md` 写摘录，每条带章节/页码锚点
3. 在 `books/<slug>/sources/manifest.json` 写指针（模板见下）
4. 抽骨架：核心主张、概念定义、方法步骤、案例、作者语境、外部批评
5. 归纳 `SKILL.md`：按「它解决什么问题 / 如何观察 / 如何判断 / 如何表达 / 何时失效」组织，每条结论标锚点
6. 安装：`cp -r books/<slug> ~/.workbuddy/skills/<slug>`

`manifest.json` 模板（`private_ref: null` 即模式 A）：

```json
{
  "source": {
    "title": "Influence: The Psychology of Persuasion",
    "author": "Robert Cialdini",
    "edition": "2019 Revised",
    "private_ref": "influence-cialdini-2019.pdf",
    "sha256": "<shasum -a 256 的结果>",
    "access": "private - author only"
  },
  "excerpts": [
    { "anchor": "Ch.1 p.21", "claim": "..." }
  ]
}
```

## 📐 产物规范

`SKILL.md` 必含：frontmatter（`name` / `description` / `version` / `allowed-tools` / `user-invocable`）、激活触发词、核心思维模型/判断框架、决策启发（规则表）、表达 DNA（人物必需 / 方法论可选）、运作协议、局限说明。不写金句堆砌，不写长篇背景。目标 60–80 行，上限 100 行。

准入规则——每条写进 `SKILL.md` 的结论都要满足：

| | 规则 | 要求 |
|:--:|------|------|
| 🎯 | **可回溯** | 人物结论带 T 编号，书籍结论带书页/PDF 锚点；`notes.md` 至少 5 处锚点 |
| 📚 | **一手优先** | 从原文/原始推文归纳；网上二手蒸馏只作对照，不直接抄 |
| 🔀 | **事实与推断分开** | 原文陈述和归纳分层写；推断收进「局限」，不混进规则表 |
| 🚫 | **负面清单** | 不写金句堆砌、无锚点推断、背景故事、无法回溯的二手概念，不为凑结构灌水 |
| ✋ | **副作用先确认** | 本地写入可直接做；push、改仓库描述/topics、公开仓库内容先确认 |

## 🔧 质检与工具

```bash
python3 scripts/check_distill.py                          # 全部产物
python3 scripts/check_distill.py books/pyramid-principle   # 单个
python3 scripts/check_distill.py --strict                  # 警告也视为失败
```

🛑 **errors**（frontmatter 缺字段、manifest 非法、sha256 格式错、公开仓发现原文 PDF）阻断；⚠️ **warnings**（篇幅超限、金句章节、锚点不足）不阻断。发布前跑一次，全绿再 push。

扫描版 PDF 无文本层时，用 macOS Vision 逐页 OCR（无需 brew/pip 包）：

```bash
bash scripts/ocr_scan.sh <pdf> <output.txt> [start] [end]
# 例：bash scripts/ocr_scan.sh ~/Books/scan.pdf /tmp/book.txt
#     bash scripts/ocr_scan.sh ~/Books/scan.pdf /tmp/toc.txt 5 7
```

输出按 `=== PAGE N ===` 分节，页码可直接做锚点。首次运行编译 Swift 辅助程序到 `scripts/.ocr_pdf_bin`（已 gitignore）。识别语言 `zh-Hans` + `en-US`。

> [!WARNING]
> OCR 对图表、脚注、公式的识别不可靠，关键结论需回原文交叉验证。新增产物后记得重跑 `python3 scripts/build_index.py`，否则首页卡片不会更新。

## ⚠️ 局限

蒸馏产物是从有限样本归纳的解释性框架，不是本人。人物样本多为高互动时间线精选，存在选择偏差。书籍摘录锚点（章节/页码）依赖原版本，换版后需重新核对。

<div align="center">
  <sub>Built for agent-augmented thinking · 摘录可回溯，推断有边界</sub>
</div>
