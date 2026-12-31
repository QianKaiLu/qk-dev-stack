---
name: qk-help
description: qk-dev-stack 随身速查向导：解答该用哪个 qk-* skill、区分易混技能、说明 qk-mode 剧本与工程原则用法，并给出可直接发送的示例指令。适用于 /qk-help、“某个场景该用哪个 skill”。
disable-model-invocation: true
---

# qk-help

解答关于 `qk-dev-stack` 的选型与用法问题：直接给出最匹配的 skill、一条可直接复制发送的示例指令，以及对应文件路径。

- **只指路，不擅自开工**：用户问“该用哪个 / 怎么用”时，不要替用户直接开始执行任务，避免白耗 token。
- **区分派活与求助**：如果用户明确是在派活（如“用 qk-mode 帮我修这个 bug”），直接读取 [`../qk-mode/SKILL.md`](../qk-mode/SKILL.md) 执行，不走帮助问答。
- **先核后答**：如果细节拿不准，先读对应 `../<skill>/SKILL.md` 再回答；若同级目录新增了本表未收录的 skill，读其 frontmatter 自动纳入路由。
- 若用户需求模糊，先问 1 个简短多选题明确场景（理解代码 / 架构与开发 / 表达与文档 / 验收与排障 / 沉淀与自检），再只回答对应方向。

## 场景速查路由表

| 你想做什么 | 推荐 Skill |
| --- | --- |
| 按个人标准全流程推进任意非平凡研发任务（自动匹配 12 个剧本） | [`/qk-mode`](../qk-mode/SKILL.md) |
| 无现成套路的开放式大迁移、跨模块复杂重构或长程自主任务 | [`/qk-figure-it-out`](../qk-figure-it-out/SKILL.md) |
| 为长程或无人值守任务记只追加中文 TSV 决策轨迹 | [`/qk-show-me-your-work`](../qk-show-me-your-work/SKILL.md) |
| 动手前让 AI 用自己的话复述目标和核心问题，确认没理解偏 | [`/qk-in-your-own-words`](../qk-in-your-own-words/SKILL.md) |
| 把大白话描述映射到专业术语与跨领域同构解法，并重写描述 | [`/qk-what-experts-would-say`](../qk-what-experts-would-say/SKILL.md) |
| 站在顶级专家视角把任务挖深（一手材料、专业方法、客观证明）并重写 prompt | [`/qk-what-experts-would-do`](../qk-what-experts-would-do/SKILL.md) |
| 只读摸清模块现在怎么运行、代码归属与分层 | [`/qk-how`](../qk-how/SKILL.md) |
| 查历史 commit / MR / 文档，搞清当初为什么这样设计或拍板 | [`/qk-why`](../qk-why/SKILL.md) |
| 用通俗语言和渐进式图解把一个模块或改动彻底讲懂 | [`/qk-teach`](../qk-teach/SKILL.md) |
| 跨近期多场会话 + 本地 git/文档实时状态，一屏找回旧任务上下文 | [`/qk-recall`](../qk-recall/SKILL.md) |
| 拉齐**当前这场对话**自上次发言以来的进展，列出可直接拍板的待办 | [`/qk-catch-up`](../qk-catch-up/SKILL.md) |
| 写代码前勾勒两套类型、签名与模块边界并择优 | [`/qk-architect`](../qk-architect/SKILL.md) |
| 多路并行独立创作同一核心任务，交叉评审选底座并手工嫁接落选精华 | [`/qk-arena`](../qk-arena/SKILL.md) |
| 并行派发 N 个独立子代理做切片全覆盖或赛马对比，合并成一份报告 | [`/qk-swarm`](../qk-swarm/SKILL.md) |
| 合并前评估改动在 diff 之外可能波及的隐形破坏与核心安全前提 | [`/qk-blast-radius`](../qk-blast-radius/SKILL.md) |
| 务实版先红后绿修 bug（有廉价本地测试入口先跑红再修绿，不造烂测试） | [`/qk-tdd`](../qk-tdd/SKILL.md) |
| 为当前项目生成可脚本化的本地端到端验收 skill 与核心功能地图 | [`/qk-create-verification-skill`](../qk-create-verification-skill/SKILL.md) |
| 定期巡检并校准项目的本地验收 skill 与功能地图 | [`/qk-maintain-verification-skill`](../qk-maintain-verification-skill/SKILL.md) |
| TypeScript（`.ts`/`.tsx`）类型与工程最佳实践速查 | [`/qk-typescript-best-practices`](../qk-typescript-best-practices/SKILL.md) |
| 消除任意文本中的 AI 味和多余内容 | [`/qk-unslop`](../qk-unslop/SKILL.md) |
| 用不带黑话的大白话把上一条回复重新讲一遍 | [`/qk-shuorenhua`](../qk-shuorenhua/SKILL.md) |
| 把技术问题、限制或方案翻译成面向产品/运营的业务说明 | [`/qk-explain-to-pm`](../qk-explain-to-pm/SKILL.md) |
| 按 Diátaxis 四分法写 README、RFC、接入指南或 1 分钟 MR 简报 | [`/qk-technical-writing`](../qk-technical-writing/SKILL.md) |
| 初始化分层项目/需求文档模板（含唯一需求真源），开发结束后精简归档 | [`/qk-project-docs`](../qk-project-docs/SKILL.md) |
| 挖出仓库里反复踩的真坑，按“架构 > 类型 > 检查脚本 > 测试 > 文档”加固 | [`/qk-correct`](../qk-correct/SKILL.md) |
| 审计并瘦身膨胀的 `AGENTS.md` / `CLAUDE.md` / rules，压低常驻上下文 | [`/qk-no-prose`](../qk-no-prose/SKILL.md) |
| 复盘当前对话，提炼长期教训并给出已有 skill 的修改提案 | [`/qk-reflect`](../qk-reflect/SKILL.md) |
| 从近期对话与少量问答中提炼或刷新专属个人 `*-mode` skill | [`/qk-automate-me`](../qk-automate-me/SKILL.md) |
| 本机挂载 `qk-dev-stack`、可选配模型预算，以及新项目文档/验收初始化体检 | [`/qk-setup`](../qk-setup/SKILL.md) |
| 拉取最新 `qk-dev-stack` 并增量同步到本机 CC Switch（重名覆盖、保留既有开关） | [`/qk-sync-dev-stack`](../qk-sync-dev-stack/SKILL.md) |
| 查找 `qk-dev-stack` 中的 skill 与用法 | `/qk-help` |

## 易混 Skill 区分

- **`qk-how` vs `qk-why` vs `qk-teach`**：`qk-how` 讲现在怎么跑；`qk-why` 挖历史为什么这么定；`qk-teach` 按你的节奏用渐进图解讲透（复杂问题可按需结合前两者）。
- **`qk-catch-up` vs `qk-recall`**：`qk-catch-up` 只收拢**当前这一场对话**；`qk-recall` 跨近期多场历史会话并拿当前 git/文档校准现状。
- **`qk-what-experts-would-say` vs `qk-what-experts-would-do`**：前者解决“专业上叫什么”（术语与跨学科映射）；后者解决“专家会怎么挖深做”（一手材料、方法、客观证明与重写 prompt）。
- **`qk-architect` vs `qk-arena` vs `qk-swarm`**：`qk-architect` 轻量勾勒两套设计；`qk-arena` 重型多路创作后选底座并手工嫁接落选精华；`qk-swarm` 侧重切片全覆盖或赛马出单份汇总报告。
- **`qk-unslop` vs `qk-shuorenhua` vs `qk-explain-to-pm` vs `qk-technical-writing`**：`qk-unslop` 是日常通用去 AI 味底线；`qk-shuorenhua` 专门把上一条回复翻成聊天大白话；`qk-explain-to-pm` 彻底去掉技术概念翻译给产品；`qk-technical-writing` 面向正式技术文档、RFC 与 MR 简报。
- **`qk-correct` vs `qk-no-prose` vs `qk-reflect`**：`qk-correct` 从重复踩坑出发升级硬护栏；`qk-no-prose` 自上而下给已有规则文档瘦身；`qk-reflect` 在对话结束时把长期教训变成已有 skill 的修改提案。

## Playbooks 与工程原则

- **Playbooks**：位于 `../qk-mode/playbooks/`（共 12 个：调研、修 bug、新功能、重构、分阶段计划、原型、接手会话、安全暂停、写 skill、性能排查、运行时/离线取证、清理 worktree）。它们不是独立斜杠命令，使用 `/qk-mode` 描述任务时自动匹配。
- **工程原则（23 条 `qk-principle-*`）**：平时无需手动敲斜杠，由 `/qk-mode` 按场景自动引用；需要重点纠偏时可直接点名（如“按 `qk-principle-prove-it-works` 跑真实结果”），或手动 `/qk-principle-<name>` 加载。

## 回复要求

遵循 `qk-unslop`：结论先行，给出最匹配的 skill、1 条可直接套用的示例指令和对应文件路径；除非用户要求看全表，否则保持简短。
