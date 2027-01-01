---
name: prepare-lecture
description: >-
  Prepare a personalized, historically grounded lecture handout for a lesson in
  Manly P. Hall's The Secret Teachings of All Ages using multi-agent swarm
  collaboration (with cross-agent fallback), grounded in the learner's private
  profile and prior notes. Use whenever preparing a new lesson or handout in
  this study repository.
---

# Prepare Lecture Skill (多角色协作备课流程)

本技能用于为《古今秘密教义》共读仓库准备高质量、无背景断层、且适配当前学习者画像的中文讲义。在支持 `swarm` 工具的环境（如 Antigravity）中，明确要求使用 `swarm` 编排多角色并行研究；在其他 AI 工具中支持自动降级。

---

## Step 1: 备课前置检查（Coordinator 完成）

1. 检查 `.private/learner-profile.md` 是否存在：
   - **若不存在**：暂停备课，参照 [`docs/learner-profile.template.md`](../../../docs/learner-profile.template.md) 向用户发起 5–6 个简短摸底问题（含 Fork 起点模式 A/B 分流），保存 `.private/learner-profile.md` 后再继续。
2. 读取以下上下文文件，掌握全部前置背景与动态偏好参数：
   - `.private/learner-profile.md`（确认西方史哲起点、篇幅体量、英文比例、偏好类比、阅读明暗模式与个人进度）
   - `OUTLINE.md` 与 `CHEATSHEET.md`（确定本讲编号、对应的 1928 原书章节及速查表坐标）
   - `timeline.md` 与 `glossary.md`
   - `notes/` 中最近 1–3 篇已完成讲义（确认上一讲结尾与已讲概念）

---

## Step 2: 并行研究（Swarm 优先，跨工具自动降级）

### 路径 A：环境支持 `swarm` 工具（优先使用）
使用 `swarm` 工具为本讲起标题（`action: "title"`），并行 `add` 两位只读研究 worker（`workspace: "inherit"`，不改写仓库文件，完成后 `@coordinator` 汇报）：

1. **`scholar-XX`（原著与象征研究员）**
   - 获取本讲对应的 1928 英文原章内容（优先 English Wikisource MediaWiki API 或 Internet Archive 1928 公有领域归档）。
   - 提取霍尔在该章的完整论述结构、核心故事与象征体系、重要插图说明。
   - 精选 3–4 句 100% 忠实 1928 原文的英文金句，并列出关键英文术语及零基础易迷路的典故清单。
   - 寻找 1–3 张**已实测 HTTP 200 且确属 Public Domain**的 Wikimedia Commons 配图直链（原书 1928 版画或高质量古典文物实拍）。

2. **`historian-XX`（现代史学考据员）**
   - 从现代西方神秘学史与古典学主流共识（如 Wouter Hanegraaff、Walter Burkert、Frances Yates 等）考据本讲主题的真实年代、考古实证、文献背景与历史因果。
   - 输出清晰对照：**「霍尔 1928 传统/象征说法」 vs. 「现代学术史共识」**。
   - 梳理本讲与前后讲次的**思想史暗线**（思想如何流转、如何撬动主流哲学/宗教/科学）。
   - 给出建议补充进 `timeline.md` 和 `glossary.md` 的精确条目。

*(隐私要求：向 worker 下达 brief 时，只传递教学所需的抽象背景要点，严禁传递任何个人隐私信息。)*

### 路径 B：环境不支持 `swarm` 工具（Claude Code / Cursor / Codex 等优雅降级）
- 若工具支持通用子智能体（Subagents），按上述两份职责并行派发；
- 若仅支持单智能体，则严格按 **「阶段 1：拉取并核验 1928 原文与公有领域配图 → 阶段 2：核查现代史学脉络与双重视角对照 → 阶段 3：结合私有画像综合成稿」** 依次执行，确保研究深度不缩水。

---

## Step 3: 综合编撰讲义草案（Coordinator 完成）

汇总研究成果，结合 `.private/learner-profile.md` 的动态偏好参数编撰 `notes/XX-slug.md` 初稿：

1. **背景衔接与动态适配**：
   - 开头写 **「前情提要与历史坐标」**，明确标注 `CHEATSHEET.md` 对应格子并承接上一讲悬念；
   - 按学习者画像动态调整“背景速补”密度、篇幅长度、英文比例与直觉类比（公开笔记中保持类比普适去敏）；
   - **神祇与神话人物命名**：默认首次出现写作 `English Name（中文译名与身份）`，后文直接使用英文名（除非画像另有指定），彻底告别冗长中文音译。
2. **标准讲义骨架**：
   - **前情提要与历史坐标**（含 Mermaid 思想传承/暗线图 + 必要背景速补卡）
   - **一、霍尔书里怎么讲（象征与传统视角）**（大白话拆解 + 核心符号/插图解读）
   - **二、真实历史怎么演（现代史学与思想史暗线）**（神话 vs. 史实对照表 + 思想传承因果）
   - **三、原著金句与核心术语**（按画像比例配置中英对照原话 + 术语速查表）
   - **四、图文可视化（全端兼容强制规范）**：
     - 至少 1–2 张 **流程图/思想谱系图**；编写 Mermaid 时凡用 `style` 自定义节点背景色必须显式指定高对比度 `color:#ffffff`，**并必须调用 `scripts/render_mermaid.py` 将每张 Mermaid 预渲染为 2x 高清深底白字 PNG** 存至 `notes/assets/diagrams/`，在 Markdown 中直接嵌入 PNG 图片、将 Mermaid 源码折叠进 `<details><summary>查看 / 编辑 Mermaid 源码</summary>`（并用 `read_file` 目视抽检确保文字无裁切），确保手机端与桌面端 100% 清晰可读；
     - 下载并优化至少 1 张公有领域真实配图至 `notes/assets/`，以相对路径嵌入讲义。
   - **五、本讲思考与延伸话题**（1–3 个启发式讨论问题）
3. 若使用了 `swarm`，在综合完稿后执行 `swarm` `action: "kill"` 清理已完成使命的研究 worker。
4. 向用户呈现本讲导读与重点预告，邀请随时提问、讨论。

---

## Step 4: 课后反哺优化与存档（讨论结束后执行）

1. **反哺优化讲义**：根据用户的真实追问、疑惑与讨论火花，回头优化 `notes/XX-xxx.md` 薄弱段落，并新增 **「五、讨论沉淀与延伸追问（FAQ）」**（严格去敏）。
2. **同步知识库与进度**：
   - 更新 `OUTLINE.md`（或在模式 A 下更新 `.private/learner-profile.md` 个人进度）、`CHEATSHEET.md`、`timeline.md` 与 `glossary.md`。
3. **静默更新私有画像**：在 `.private/learner-profile.md` 中追加本讲新观察到的兴趣点、已补齐背景与有效类比。
4. **安全存档推送**：执行 `git status --ignored` 确认 `.private/` 未被追踪，确认无个人隐私泄露后，执行 `git add`、`git commit` 与 `git push`。
