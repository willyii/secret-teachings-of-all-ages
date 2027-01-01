# 《古今秘密教义》· 西方神秘学史开源共读与个性化 AI 学习框架

> 精读曼利·P·霍尔（Manly P. Hall, 1928）经典百科全书 ***The Secret Teachings of All Ages***（《古今秘密教义》），以**真实思想史脉络**重组全书 45 章，系统梳理西方神秘学（Western Esotericism）两千年的演变暗线。
>
> 本仓库不仅是一套持续更新的**开源中文图文讲义**，更是一套**可直接 Fork / Clone、按你自己背景动态定制学习节奏的 AI 私教框架**。

---

## 两种打开方式

### 方式一：直接在线当开源中文讲义读（零门槛）
不用配置任何工具，直接在 GitHub 网页版即可顺着读：
1. 先扫一眼 [**西方神秘学核心流派与时代速查表（CHEATSHEET.md）**](./CHEATSHEET.md)——10 秒建立两千年 10 大流派坐标，防晕防乱；
2. 打开 [**总学习大纲（OUTLINE.md）**](./OUTLINE.md)，按历史主线逐讲阅读已完成的图文讲义（如 [`00 导论`](./notes/00-introduction.md)、[`01 古希腊秘仪`](./notes/01-greek-mysteries.md)）。

### 方式二：Fork / Clone 成你自己的“个性化 AI 共读私教”（推荐！）
每个人的知识背景不同——有人是理工科零基础，有人熟读西方哲学，有人喜欢 5 分钟快节奏对话，有人喜欢 15 分钟深度长文配图。本仓库内置了 [`AGENTS.md`](./AGENTS.md) 规则与 [`.agents/skills/prepare-lecture/`](./.agents/skills/prepare-lecture/SKILL.md) 协作备课技能，兼容 **Antigravity、Claude Code、Cursor、Codex、Gemini CLI** 等主流 AI Agent：

1. **Fork 或 Clone 本仓库到本地**：
   ```bash
   git clone https://github.com/willyii/secret-teachings-of-all-ages.git
   cd secret-teachings-of-all-ages
   ```
2. **用你习惯的 AI Agent 打开仓库目录**，直接发送一句开场白：
   > *“请先按照 AGENTS.md 对我做课前摸底，建好我的私有学习档案，然后告诉我有哪些起点模式可选。”*
3. **享受为你量身定制的闭环学习**：
   - **课前摸底 & 隐私隔离**：AI 会先问你 5–6 个简短问题，将你的个人画像保存在 **`.private/learner-profile.md`**（已被 `.gitignore` 忽略，**绝不会上传到你的公开仓库**；格式可参考 [`docs/learner-profile.template.md`](./docs/learner-profile.template.md)）。
   - **按你的背景动态调参**：无论你想从第 `00` 讲按自己熟悉的领域重新定制精学，还是接着现有笔记往后推进，AI 都会动态调整西方通史铺垫深度、单讲篇幅、英文对照比例与类比方式。
   - **多角色考据 + 课后反哺**：备课时自动拆分“1928 原著文本考据”与“现代史学核对”（支持 `swarm` 的客户端自动多智能体并行，其他客户端平滑降级）；每讲聊完还会把你的追问去敏沉淀进讲义 FAQ，让笔记越学越好！

---

## 核心学习法：一条主线 + 双重视角

原书是一部偏主题编排的象征哲学百科，并非严格按时间线写的史学教材。为了避免把“神话传说”和“真实历史”混为一谈，每一讲都采用**双重视角**：

1. **书内视角（传统与象征）**：霍尔在 1928 年原著中如何叙述？这套符号体系内部如何自洽？附忠实原文的英文金句与双语术语。
2. **史学视角（真实脉络）**：在现代学术史中，该流派真正诞生于何时何地？吸收了谁的思想？如何作为“思想史暗线”反向撬动了主流哲学、宗教与科学？

---

## 仓库结构

- [`OUTLINE.md`](./OUTLINE.md) — **总学习大纲与进度打卡表**（全书 45 章按西方神秘学历史重组为 7 个阶段、27 讲，含原书 45 章反查索引）
- [`CHEATSHEET.md`](./CHEATSHEET.md) — **西方神秘学核心流派与时代速查表**（两大源头 + 10 大流派一屏对照、演变地图与易混概念速辨）
- [`timeline.md`](./timeline.md) — **西方神秘学历史总时间线**（随学习进度持续扩充）
- [`glossary.md`](./glossary.md) — **中英核心术语词典**（积累英文原词与白话解释）
- [`notes/`](./notes/) — **每讲图文讲义与讨论 FAQ 存档**（含 `notes/assets/` 下的公有领域插图与文物实拍）
- [`AGENTS.md`](./AGENTS.md) & [`.agents/skills/prepare-lecture/`](./.agents/skills/prepare-lecture/SKILL.md) — **可复用的个性化 AI 共读规则与多角色备课工作流**
- [`docs/learner-profile.template.md`](./docs/learner-profile.template.md) — **私有学习者画像参考模板**（实际私有画像存于 `.gitignore` 忽略的 `.private/learner-profile.md`）

---

## 公共笔记当前更新进度

- **已完成**：`2 / 27` 讲（[`00` 导论](./notes/00-introduction.md)、[`01` 古希腊秘仪](./notes/01-greek-mysteries.md)）
- **下一讲预告**：**`02` 古埃及神话与金字塔之谜：伊西斯、奥西里斯与大金字塔**

---

## 原文公开参考源（1928 公有领域版本）

- [English Wikisource - The Secret Teachings of All Ages](https://en.wikisource.org/wiki/The_Secret_Teachings_of_All_Ages)
- [Internet Sacred Text Archive](https://sacred-texts.com/eso/sta/)
- [Internet Archive (1928 原版扫描件)](https://archive.org/)

---

## License

- 本仓库原创中文笔记、大纲、图表、模板与 AI 工作流规则采用 [MIT License](./LICENSE) 开源分享，欢迎 Fork、魔改与共建。
- 所引用的 1928 年《古今秘密教义》原著文本、原版插图及古典文物实拍素材均属于 **Public Domain（公有领域）**。
