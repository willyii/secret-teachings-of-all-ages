---
name: prepare-lecture
description: >-
  Prepare a personalized, historically grounded lecture handout for a lesson in
  Manly P. Hall's The Secret Teachings of All Ages using multi-agent swarm
  collaboration, grounded in the learner's private profile and prior notes.
  Use whenever preparing a new lesson or handout in this study repository.
---

# Prepare Lecture Skill (Swarm 协作备课流程)

本技能明确要求使用 `swarm` 工具编排多角色协作，为《古今秘密教义》共读仓库准备高质量、无背景断层的中文讲义。

---

## Step 1: 备课前置检查（Coordinator 自己完成）

1. 检查 `.private/learner-profile.md` 是否存在：
   - **若不存在**：暂停备课，先向用户发起 5–6 个简短摸底问题并保存 `.private/learner-profile.md`，再继续。
2. 读取以下上下文文件，掌握全部前置背景：
   - `.private/learner-profile.md`
   - `OUTLINE.md`（确定本讲编号、标题及对应的 1928 原书章节）
   - `timeline.md` 与 `glossary.md`
   - `notes/` 中最近 1–3 篇已完成讲义（确认上一讲结尾与已讲概念）

---

## Step 2: 启动 Swarm 多角色并行研究

使用 `swarm` 工具为本讲起一个标题（`action: "title"`），然后并行 `add` 两位专业研究 worker（`workspace: "inherit"`，只读研究不改写文件，将结果汇报给 coordinator）：

1. **`text-scholar`（原著与象征研究员）**
   - **职责**：
     - 获取本讲对应的 1928 英文原章内容（优先通过 English Wikisource MediaWiki API：`https://en.wikisource.org/w/api.php?action=parse&page=The_Secret_Teachings_of_All_Ages/Chapter_N&prop=wikitext&format=json`，或检索公有领域原文）。
     - 提取霍尔在该章的完整论述结构、核心故事与象征体系、重要插图/符号说明。
     - 挑选 2–4 句最具代表性的英文原句，并列出本讲出现的关键英文神秘学术语。
     - 明确标出“哪些内容需要前置背景铺垫”。

2. **`historian`（现代史学考据员）**
   - **职责**：
     - 从现代西方神秘学史（如 Wouter Hanegraaff、Frances Yates 等主流学术视角）考据本讲主题的真实年代、地理背景、关键文献与历史因果。
     - 清晰对比：**「霍尔 1928 年的传统/象征说法」 vs. 「现代学术史共识」**（指出哪些属于后世追溯的传奇、哪些有确凿史料）。
     - 梳理本讲与 `timeline.md` 中**上一讲**和**下一讲**的真实历史传承链条（谁读了谁的书、思想怎么流转的）。
     - 提出可补充进 `timeline.md` 和 `glossary.md` 的候选条目。

*(注：向 worker 下达 brief 时，只传递学习所需的抽象背景要点，例如“读者熟悉工程/系统思维、对古希腊哲学略知一二”，不要把无关的个人隐私原样粘贴到公共简报里。)*

---

## Step 3: 综合编撰讲义草案（Coordinator 完成）

两位 worker 汇报完毕后，Coordinator 结合 `.private/learner-profile.md` 和既往 `notes/` 综合成稿：

1. **检查背景衔接**：
   - 开头写 **「前情提要与历史坐标」**，自然承接上一讲；
   - 凡是前面讲过的术语/人物直接呼应复习，凡是用户画像里偏陌生的历史背景先用 2–3 句话白话补齐。
2. **固定讲义结构**（**深度完整版**，写入 `notes/XX-slug.md` 初稿）：
   - **前情提要与历史坐标**（含 Mermaid 思想传承/时间线图；对首次出现的西方通史/哲学/宗教背景附简明「背景速补」卡片）
   - **一、霍尔书里怎么讲（象征与传统视角）**（大白话深度拆解 + 核心符号/插图解读）
   - **二、真实历史怎么演（现代史学与思想史暗线）**（神话 vs. 史实清晰对比表，讲清这条暗线如何影响后世主流哲学、宗教或科学）
   - **三、原著金句与核心术语**（2–4 句 1928 英文原话双语精译 + 语感/术语拆解）
   - **四、图文可视化（强制要求）**：
     - 至少嵌入 1–2 张 **Mermaid 结构图/思想谱系图**；
     - 准备至少 1 张真实图片素材（优先从 Wikimedia Commons / Internet Archive / Sacred Texts 获取 1928 公有领域原版插图，或通过图像工具绘制清晰概念图解），保存至 `notes/assets/` 并用相对路径嵌入讲义。
   - **五、本讲思考与延伸话题**（1–2 个供课上讨论的启发问题）
3. 清理已完成使命的研究 worker（`swarm` `action: "kill"`）。
4. 在聊天中按用户偏好的篇幅与节奏呈现本讲导读，邀请用户随时提问、讨论。

---

## Step 4: 课后反哺优化与存档（本讲讨论结束后执行）

在用户完成本讲提问、讨论并准备收尾时：

1. **反哺优化讲义**：根据用户的真实追问、疑惑和讨论火花，回头修改 `notes/XX-slug.md`：
   - 补强原本讲得不够清楚的过渡或类比；
   - 新增 **「五、讨论沉淀与延伸追问」** 板块，记录有价值的问答（保持去敏、适合未来公开读者）。
2. **更新公共索引**：
   - 更新 `OUTLINE.md`（打勾、推进 Resume Pointer、挂上笔记链接）；
   - 更新 `timeline.md` 与 `glossary.md`。
3. **静默更新私有画像**：在 `.private/learner-profile.md` 中追加本讲新发现的知识兴趣点、有效类比与仍需后续强化的背景点。
4. **安全提交推送**：
   - 执行 `git status`，**确认 `.private/` 未出现在待提交列表中**；
   - 执行 `git add`、`git commit` 与 `git push`。
