# Persona Distill · 人物与书籍蒸馏库

[在线首页](https://whykathy.github.io/persona-distill/) · [GitHub 仓库](https://github.com/WhyKathy/persona-distill)

把一个人的公开表达（X/Twitter、博客、访谈）或一本书，蒸馏成可被 AI Agent 直接调用的紧凑 `SKILL.md`。

## 目录约定

一个蒸馏产物 = 一个自包含目录，复制整个目录到 `~/.workbuddy/skills/` 或 `~/.claude/skills/` 即可使用。

```
people/<slug>/     # 人物人格：SKILL.md + 原始语料（公开表达，可直接放）
books/<slug>/      # 书籍蒸馏：SKILL.md + sources/（只放摘录与指针，不放原文）
```

每份 `SKILL.md` 必须包含：
- frontmatter（`name` / `description` / `version` / `allowed-tools` / `user-invocable`）
- 激活触发词
- 核心思维模型 / 判断框架
- 决策启发（规则表）
- 表达 DNA（风格，人物必需 / 方法论可选）
- 运作协议
- 局限说明

不写金句堆砌，不写长篇背景。目标 60–80 行，上限 100 行。

## 蒸馏准入规则

每条写进 `SKILL.md` 的结论必须同时满足：

1. **可回溯**：人物结论带 T 编号，书籍结论带书页/PDF 页码锚点；`notes.md` 至少 5 处锚点。
2. **一手优先**：从原文/原始推文归纳；网上已有的二手蒸馏只作对照，不直接抄。
3. **区分事实与推断**：原文陈述和我的归纳分开写；推断收进「局限」说明，不混进规则表。
4. **负面清单**：不写金句堆砌、不写无锚点推断、不写背景故事、不写无法回溯的二手概念、不为凑结构灌水。
5. **外部副作用要确认**：本地写入可直接做；push、改仓库描述/topics、公开仓库内容，先确认仓库归属再执行。

## 质检

```bash
python3 scripts/check_distill.py                          # 全部产物
python3 scripts/check_distill.py books/pyramid-principle   # 单个
python3 scripts/check_distill.py --strict                  # 警告也视为失败
```

errors（frontmatter 缺字段、manifest 非法、sha256 格式错、公开仓发现原文 PDF）阻断；warnings（篇幅超限、金句章节、锚点不足）不阻断，但会提示。发布前跑一次，全绿再 push。

## 扫描版 OCR

扫描版 PDF 无文本层时，用 macOS Vision 逐页 OCR（无需 brew/pip 包）：

```bash
bash scripts/ocr_scan.sh <pdf> <output.txt> [start] [end]
# 例：bash scripts/ocr_scan.sh ~/Books/scan.pdf /tmp/book.txt
#     bash scripts/ocr_scan.sh ~/Books/scan.pdf /tmp/toc.txt 5 7
```

输出按 `=== PAGE N ===` 分节，页码可直接做摘录锚点。首次运行会编译 Swift 辅助程序到 `scripts/.ocr_pdf_bin`（已 gitignore）。中文识别语言设为 `zh-Hans` + `en-US`，图表内容可能丢失，需正文交叉验证。

## 蒸馏流程

### 人物（X/Twitter）

1. `username → 数字 ID → 分页推文`：AgentEarth 的 `ae_x_twitter_getusersbyusername` + `ae_x_twitter_getusersposts`
2. 整理 `tweets.md`：只收本人原创，按时间倒序，保留互动数据与引用上下文，编号 T01…
3. 归纳 `SKILL.md`：从推文中抽思维模型 + 启发 + 表达 DNA，每条结论标 T 编号可回溯
4. 安装：`cp -r people/<slug> ~/.workbuddy/skills/<slug>`

### 书籍（原文不进公开仓库）

**原则**：本仓库只放蒸馏产物和摘录，**不放 PDF/EPUB 原文**。原文存私有仓库 [book-sources](https://github.com/WhyKathy/book-sources)，靠 `manifest.json` 的指针 + SHA256 关联。`.gitignore` 已排除 `*.pdf` `*.epub` `*.mobi` `*.azw3`。

两种模式，按书的版权和你的需要选：

| 模式 | 公开仓库放 | 私有仓放 | 适用 |
|------|-----------|---------|------|
| **A 纯摘录** | `SKILL.md` + `sources/notes.md`（摘录 + 章节/页码锚点） | 无（`private_ref: null`） | 不允许留存原文，或不需要复核 |
| **B 指针引用**（推荐） | 同 A + `sources/manifest.json` | PDF 原文，文件名与 `private_ref` 对应 | 需要复核摘录 / 未来重蒸馏 / 多版本比对 |

流程：

1. 原文放私有仓 `book-sources/`，命名 `<book-slug>-<author>-<year>.<ext>`；算好 SHA256（`shasum -a 256 file.pdf`）
2. 在 `books/<slug>/sources/notes.md` 写摘录，每条带锚点（章节/页码）
3. 在 `books/<slug>/sources/manifest.json` 写指针（模板见下）
4. 抽骨架：核心主张、概念定义、方法步骤、案例、作者语境、外部批评
5. 归纳 `SKILL.md`：按「它解决什么问题 / 如何观察 / 如何判断 / 如何表达 / 何时失效」组织，每条结论标锚点可回溯
6. 安装同上

`manifest.json` 模板：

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

`private_ref` 为 `null` 时即模式 A，表示公开仓库无任何原文指向。

## 已收录

### 人物

| slug | 对象 | 语料 | 规模 | 来源 |
|------|------|------|------|------|
| [karpathy](people/karpathy/) | Andrej Karpathy | 30 条原创推文（2026-02~11） | 68 行 | https://x.com/karpathy |

### 书籍

| slug | 书名 | 摘录 | 规模 | 私有原文 |
|------|------|------|------|---------|
| [pyramid-principle](books/pyramid-principle/) | 金字塔原理（Barbara Minto，2010 中译） | 312 页 OCR 摘录 + 9 条锚点 | 88 行 | `book-sources/pyramid-principle-minto-2010.pdf` |

与网上同类蒸馏的差异：多数只做「结论先行 + MECE + SCQA」的表达层，本版补入原书第 3 篇「界定问题（R1/R2 四要素、五问归类）」、第 9 章「诊断框架 vs 逻辑树」、第 7 章「缺乏思想句」、第 5 章「归纳优于演绎 + 工作表旋转法」。

## 安装与使用

```bash
# 安装单个人物/书籍 skill
cp -r people/karpathy ~/.workbuddy/skills/karpathy-persona
cp -r books/pyramid-principle ~/.workbuddy/skills/pyramid-principle

# 使用
# 对话中说「用 Karpathy 的视角看…」或「按金字塔原理重组这段」即可触发
```

## 局限

蒸馏产物是从有限样本归纳的**解释性框架**，不是本人；不用于事实核查或投资建议。人物样本多为高互动时间线精选，存在选择偏差。书籍摘录的锚点（章节/页码）依赖原版本，换版后需重新核对。
