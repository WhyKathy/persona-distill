# Persona Distill · 人物与书籍蒸馏库

把一个人的公开表达（X/Twitter、博客、访谈）或一本书，蒸馏成可被 AI Agent 直接调用的紧凑 `SKILL.md`。

## 目录约定

一个蒸馏产物 = 一个自包含目录，复制整个目录到 `~/.workbuddy/skills/` 或 `~/.claude/skills/` 即可使用。

```
people/<slug>/     # 人物人格：SKILL.md + 原始语料
books/<slug>/      # 书籍蒸馏：SKILL.md + sources/（原始素材）
```

每份 `SKILL.md` 必须包含：
- frontmatter（`name` / `description` / `version` / `allowed-tools` / `user-invocable`）
- 激活触发词
- 核心思维模型 / 判断框架
- 决策启发（规则表）
- 表达 DNA（风格）
- 运作协议
- 局限说明

不写金句堆砌，不写长篇背景。目标 60–80 行。

## 蒸馏流程

### 人物（X/Twitter）

1. `username → 数字 ID → 分页推文`：AgentEarth 的 `ae_x_twitter_getusersbyusername` + `ae_x_twitter_getusersposts`
2. 整理 `tweets.md`：只收本人原创，按时间倒序，保留互动数据与引用上下文，编号 T01…
3. 归纳 `SKILL.md`：从推文中抽思维模型 + 启发 + 表达 DNA，每条结论标 T 编号可回溯
4. 安装：`cp -r people/<slug> ~/.workbuddy/skills/<slug>`

### 书籍

1. 收集一手素材（原文 / 读书笔记）到 `books/<slug>/sources/`
2. 抽骨架：核心主张、概念定义、方法步骤、案例、作者语境、外部批评
3. 归纳 `SKILL.md`：按「它解决什么问题 / 如何观察 / 如何判断 / 如何表达 / 何时失效」组织
4. 安装同上

## 已收录

### 人物

| slug | 对象 | 语料 | 规模 | 来源 |
|------|------|------|------|------|
| [karpathy](people/karpathy/) | Andrej Karpathy | 30 条原创推文（2026-02~11） | 68 行 | https://x.com/karpathy |

### 书籍

（待添加）

## 安装与使用

```bash
# 安装单个人物/书籍 skill
cp -r people/karpathy ~/.workbuddy/skills/karpathy-persona

# 使用
# 对话中说「用 Karpathy 的视角看…」即可触发
```

## 局限

蒸馏产物是从有限样本归纳的**解释性框架**，不是本人；不用于事实核查或投资建议。人物样本多为高互动时间线精选，存在选择偏差。
