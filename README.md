# qk-dev-stack

个人开发工作流中使用的 skills、agents 与自动化工具集合，目录结构参考 `pstack`。

## 目录结构

```text
qk-dev-stack/
├── .cursor-plugin/
│   └── plugin.json        # Cursor 插件清单
├── plugin.json            # 通用 Agent 插件清单
├── skills/                # 技能定义，每个技能一个目录，内含 SKILL.md
│   ├── qk-architect/
│   │   └── SKILL.md
│   ├── qk-arena/
│   │   └── SKILL.md
│   ├── qk-automate-me/
│   │   └── SKILL.md
│   ├── qk-blast-radius/
│   │   └── SKILL.md
│   ├── qk-catch-up/
│   │   └── SKILL.md
│   ├── qk-correct/
│   │   └── SKILL.md
│   ├── qk-create-verification-skill/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── qk-explain-to-pm/
│   │   └── SKILL.md
│   ├── qk-figure-it-out/
│   │   └── SKILL.md
│   ├── qk-help/
│   │   └── SKILL.md
│   ├── qk-how/
│   │   └── SKILL.md
│   ├── qk-in-your-own-words/
│   │   └── SKILL.md
│   ├── qk-maintain-verification-skill/
│   │   └── SKILL.md
│   ├── qk-mode/
│   │   ├── SKILL.md
│   │   ├── worker.md
│   │   └── playbooks/
│   ├── qk-no-prose/
│   │   └── SKILL.md
│   ├── qk-principle-*/        # 独立工程原则技能
│   ├── qk-project-docs/
│   │   └── SKILL.md
│   ├── qk-recall/
│   │   └── SKILL.md
│   ├── qk-reflect/
│   │   └── SKILL.md
│   ├── qk-setup/
│   │   ├── SKILL.md
│   │   └── scripts/
│   ├── qk-show-me-your-work/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── scripts/
│   ├── qk-shuorenhua/
│   │   └── SKILL.md
│   ├── qk-swarm/
│   │   └── SKILL.md
│   ├── qk-sync-dev-stack/
│   │   ├── SKILL.md
│   │   └── scripts/
│   ├── qk-tdd/
│   │   └── SKILL.md
│   ├── qk-teach/
│   │   └── SKILL.md
│   ├── qk-technical-writing/
│   │   └── SKILL.md
│   ├── qk-typescript-best-practices/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── qk-unslop/
│   │   └── SKILL.md
│   ├── qk-what-experts-would-do/
│   │   └── SKILL.md
│   ├── qk-what-experts-would-say/
│   │   └── SKILL.md
│   └── qk-why/
│       └── SKILL.md
├── agents/                # 子代理定义（*.md）
├── automations/           # 自动化流程与脚本模板
└── docs/                  # 使用说明与规范文档
```

## Skills

| 名称 | 说明 | 文件 |
| --- | --- | --- |
| `qk-architect` | 写代码前先勾勒两套设计形态（类型/签名/边界），按三条标尺择优并在实现期把关 | [`skills/qk-architect/SKILL.md`](./skills/qk-architect/SKILL.md) |
| `qk-arena` | 并行派发 N 个独立候选子代理创作同一任务，交叉评审选底座并手工嫁接落选精华 | [`skills/qk-arena/SKILL.md`](./skills/qk-arena/SKILL.md) |
| `qk-automate-me` | 从近期对话与少量结构化问答中提炼或增量刷新专属个人 `*-mode` skill | [`skills/qk-automate-me/SKILL.md`](./skills/qk-automate-me/SKILL.md) |
| `qk-blast-radius` | 合前评估改动在 diff 之外的隐形影响面与核心安全前提，滤掉低价值噪音并标注证据档位 | [`skills/qk-blast-radius/SKILL.md`](./skills/qk-blast-radius/SKILL.md) |
| `qk-catch-up` | 只读快速拉齐自上次发言后的进展，用大白话列出可直接拍板的待决事项清单 | [`skills/qk-catch-up/SKILL.md`](./skills/qk-catch-up/SKILL.md) |
| `qk-correct` | 挖出仓库里 Agent 反复犯的同类错误，按“架构 > 类型 > lint/脚本 > 测试 > 文档”最高层级根治并用历史真错验真 | [`skills/qk-correct/SKILL.md`](./skills/qk-correct/SKILL.md) |
| `qk-create-verification-skill` | 调研当前仓库并生成可执行的项目本地验收 skill 与核心功能地图，实跑通过后交付 | [`skills/qk-create-verification-skill/SKILL.md`](./skills/qk-create-verification-skill/SKILL.md) |
| `qk-explain-to-pm` | 把技术问题、限制或方案翻译成面向产品/运营的业务说明 | [`skills/qk-explain-to-pm/SKILL.md`](./skills/qk-explain-to-pm/SKILL.md) |
| `qk-figure-it-out` | 面向无现成套路的开放式大任务，先设计分阶段工作流，按实验循环推进并留存可审计轨迹 | [`skills/qk-figure-it-out/SKILL.md`](./skills/qk-figure-it-out/SKILL.md) |
| `qk-help` | `qk-dev-stack` 随身速查向导：按场景路由全部 skill、区分易混技能并给示例指令 | [`skills/qk-help/SKILL.md`](./skills/qk-help/SKILL.md) |
| `qk-how` | 只读探索代码库，讲清模块架构、运行链路与归属分层 | [`skills/qk-how/SKILL.md`](./skills/qk-how/SKILL.md) |
| `qk-in-your-own-words` | 用自己的话复述对用户目标和核心问题的理解，用来对齐预期 | [`skills/qk-in-your-own-words/SKILL.md`](./skills/qk-in-your-own-words/SKILL.md) |
| `qk-maintain-verification-skill` | 定期巡检并校准项目的本地验收 skill 与功能地图（并行读源码 + 实跑验证） | [`skills/qk-maintain-verification-skill/SKILL.md`](./skills/qk-maintain-verification-skill/SKILL.md) |
| `qk-mode` | 个人研发总控模式：按任务路由 12 个精选 playbook、按需加载 23 条工程原则与全套 `qk-*` skill，附 `worker.md` 子代理规范 | [`skills/qk-mode/SKILL.md`](./skills/qk-mode/SKILL.md) |
| `qk-no-prose` | 审计并瘦身 `AGENTS.md`/`CLAUDE.md`/rules 等面向 AI 的散文说明，删废话、能编码的转硬约束并压低常驻上下文体积 | [`skills/qk-no-prose/SKILL.md`](./skills/qk-no-prose/SKILL.md) |
| `qk-project-docs` | 初始化分层项目/需求文档模板，立好入口规范，并在开发结束后精简归档为长期技术参考 | [`skills/qk-project-docs/SKILL.md`](./skills/qk-project-docs/SKILL.md) |
| `qk-recall` | 结合近期会话记录与本地 git/文档/MR 实时状态重建工作上下文，输出一屏可接手简报 | [`skills/qk-recall/SKILL.md`](./skills/qk-recall/SKILL.md) |
| `qk-reflect` | 复盘当前对话提炼长期教训，严格过滤后路由为已有 skill 的修改提案（批准后再改） | [`skills/qk-reflect/SKILL.md`](./skills/qk-reflect/SKILL.md) |
| `qk-setup` | 本机环境挂载（幂等软链脚本）、可选模型预算配置与新项目文档/验收初始化体检 | [`skills/qk-setup/SKILL.md`](./skills/qk-setup/SKILL.md) |
| `qk-show-me-your-work` | 为长程或无人值守任务维护只追加的中文 TSV 决策轨迹日志 | [`skills/qk-show-me-your-work/SKILL.md`](./skills/qk-show-me-your-work/SKILL.md) |
| `qk-shuorenhua` | 用不带黑话的大白话把上一条回复重新讲一遍 | [`skills/qk-shuorenhua/SKILL.md`](./skills/qk-shuorenhua/SKILL.md) |
| `qk-swarm` | 并行派发 N 个独立子代理执行切片覆盖或赛马探索，校验并汇总为单份报告 | [`skills/qk-swarm/SKILL.md`](./skills/qk-swarm/SKILL.md) |
| `qk-sync-dev-stack` | 拉取最新 `qk-dev-stack` 并增量同步全部 skill 到本机 CC Switch（重名覆盖、保留既有开关） | [`skills/qk-sync-dev-stack/SKILL.md`](./skills/qk-sync-dev-stack/SKILL.md) |
| `qk-tdd` | 务实版“先红后绿”修 bug 回归工作流，能廉价测则先跑红再修绿，不切实际时绝不硬造烂测试 | [`skills/qk-tdd/SKILL.md`](./skills/qk-tdd/SKILL.md) |
| `qk-teach` | 用渐进式图解和通俗语言讲透模块或改动（复杂问题可按需结合 `qk-how` / `qk-why`） | [`skills/qk-teach/SKILL.md`](./skills/qk-teach/SKILL.md) |
| `qk-technical-writing` | 面向 README、RFC、接入指南与 MR/PR 描述的技术写作规范（Diátaxis 四分法 + 条件前置 + 1 分钟 MR 简报） | [`skills/qk-technical-writing/SKILL.md`](./skills/qk-technical-writing/SKILL.md) |
| `qk-typescript-best-practices` | TypeScript 类型与工程最佳实践速查表（判别联合、品牌类型、`unknown`、`satisfies`、穷举检查等） | [`skills/qk-typescript-best-practices/SKILL.md`](./skills/qk-typescript-best-practices/SKILL.md) |
| `qk-unslop` | 消除文本中的 AI 味和多余内容 | [`skills/qk-unslop/SKILL.md`](./skills/qk-unslop/SKILL.md) |
| `qk-what-experts-would-do` | 用领域顶级专家视角把任务挖深（一手材料、专业方法、客观证明）并重写 prompt | [`skills/qk-what-experts-would-do/SKILL.md`](./skills/qk-what-experts-would-do/SKILL.md) |
| `qk-what-experts-would-say` | 将大白话描述或代码映射到 5～8 个高杠杆专业术语与邻近领域同构解法，并重写需求表述 | [`skills/qk-what-experts-would-say/SKILL.md`](./skills/qk-what-experts-would-say/SKILL.md) |
| `qk-why` | 基于提交、MR/PR 与文档记录，溯源设计动机、取舍与历史回归 | [`skills/qk-why/SKILL.md`](./skills/qk-why/SKILL.md) |

### 工程原则（Principles）

| 名称 | 说明 | 文件 |
| --- | --- | --- |
| `qk-principle-attack-the-premise` | 同一前提连败两次以上时停手，先写下并证伪前提再修 | [`skills/qk-principle-attack-the-premise/SKILL.md`](./skills/qk-principle-attack-the-premise/SKILL.md) |
| `qk-principle-boundary-discipline` | 校验收口在系统边界，内部信任领域类型，业务逻辑写纯函数 | [`skills/qk-principle-boundary-discipline/SKILL.md`](./skills/qk-principle-boundary-discipline/SKILL.md) |
| `qk-principle-build-the-lever` | 非平凡任务先写最小确定性工具去执行或证明，不纯手工硬干 | [`skills/qk-principle-build-the-lever/SKILL.md`](./skills/qk-principle-build-the-lever/SKILL.md) |
| `qk-principle-encode-lessons-in-structure` | 同一纠偏出现第二遍时固化为硬约束（lint/类型/脚本），不堆警告文字 | [`skills/qk-principle-encode-lessons-in-structure/SKILL.md`](./skills/qk-principle-encode-lessons-in-structure/SKILL.md) |
| `qk-principle-exhaust-the-design-space` | 无先例的新交互或架构决策先给 2～3 个竞争方案横向对比，讨论后再进原型或编码 | [`skills/qk-principle-exhaust-the-design-space/SKILL.md`](./skills/qk-principle-exhaust-the-design-space/SKILL.md) |
| `qk-principle-experience-first` | 实现省事与使用体验冲突时选体验，少而精，覆盖终端用户、调用方与维护者 | [`skills/qk-principle-experience-first/SKILL.md`](./skills/qk-principle-experience-first/SKILL.md) |
| `qk-principle-fix-root-causes` | 追溯并修复系统第一次出错的位置，不靠现场判空/重试/吞异常隐藏非法状态 | [`skills/qk-principle-fix-root-causes/SKILL.md`](./skills/qk-principle-fix-root-causes/SKILL.md) |
| `qk-principle-foundational-thinking` | 写逻辑前先定核心数据结构、隔离并发共享状态、先铺服务全流程的脚手架 | [`skills/qk-principle-foundational-thinking/SKILL.md`](./skills/qk-principle-foundational-thinking/SKILL.md) |
| `qk-principle-guard-the-context-window` | 把大输出和宽范围读取路由给子代理，主线程只留摘要，控制阶段体量 | [`skills/qk-principle-guard-the-context-window/SKILL.md`](./skills/qk-principle-guard-the-context-window/SKILL.md) |
| `qk-principle-laziness-protocol` | 收口重复判断、最小化 diff，默认偏向删代码而非堆样板抽象 | [`skills/qk-principle-laziness-protocol/SKILL.md`](./skills/qk-principle-laziness-protocol/SKILL.md) |
| `qk-principle-make-operations-idempotent` | 状态变更操作基于现状算差量、可识别崩溃残留，重试必收敛到同一终态 | [`skills/qk-principle-make-operations-idempotent/SKILL.md`](./skills/qk-principle-make-operations-idempotent/SKILL.md) |
| `qk-principle-migrate-callers-then-delete-legacy-apis` | 内部重构在同一波改动迁完调用方并直接删旧 API，不留兼容层 | [`skills/qk-principle-migrate-callers-then-delete-legacy-apis/SKILL.md`](./skills/qk-principle-migrate-callers-then-delete-legacy-apis/SKILL.md) |
| `qk-principle-minimize-reader-load` | 折叠纯转发层、缩小状态作用域，确保新人 30 秒内看清数据来源与修改点 | [`skills/qk-principle-minimize-reader-load/SKILL.md`](./skills/qk-principle-minimize-reader-load/SKILL.md) |
| `qk-principle-model-the-domain` | 用状态机、强类型或密封联合类型建模领域规则，消灭散落分支与非法状态 | [`skills/qk-principle-model-the-domain/SKILL.md`](./skills/qk-principle-model-the-domain/SKILL.md) |
| `qk-principle-never-block-on-the-human` | 可逆执行细节先合理判断推进再呈报结果，仅在主干 force-push/删生产数据/对外发消息等不可逆操作前确认 | [`skills/qk-principle-never-block-on-the-human/SKILL.md`](./skills/qk-principle-never-block-on-the-human/SKILL.md) |
| `qk-principle-outcome-oriented-execution` | 计划性重写与迁移直奔目标终态，不靠一次性兼容代码勉强维持中间态平滑 | [`skills/qk-principle-outcome-oriented-execution/SKILL.md`](./skills/qk-principle-outcome-oriented-execution/SKILL.md) |
| `qk-principle-prove-it-works` | 宣告完成前直接验证真实运行结果与 diff，不拿“编译通过”或口头声称当证明 | [`skills/qk-principle-prove-it-works/SKILL.md`](./skills/qk-principle-prove-it-works/SKILL.md) |
| `qk-principle-redesign-from-first-principles` | 新需求融入旧设计时不硬挂补丁，按“从零带着该需求重写”的视角通盘重设计再分步交付 | [`skills/qk-principle-redesign-from-first-principles/SKILL.md`](./skills/qk-principle-redesign-from-first-principles/SKILL.md) |
| `qk-principle-separate-before-serializing-shared-state` | 并发写同一目标时默认先隔离各自路径、读时合并，仅在共享写是刚性不变量时才结构化串行 | [`skills/qk-principle-separate-before-serializing-shared-state/SKILL.md`](./skills/qk-principle-separate-before-serializing-shared-state/SKILL.md) |
| `qk-principle-sequence-verifiable-units` | 把多步修改与提交拆成逐个可验证的小单元，验证通过再推进，交付顺序本身自证 | [`skills/qk-principle-sequence-verifiable-units/SKILL.md`](./skills/qk-principle-sequence-verifiable-units/SKILL.md) |
| `qk-principle-subtract-before-you-add` | 先清死代码、多余校验和空壳引用再加新功能，按真实用法设计，不臆测堆复杂度 | [`skills/qk-principle-subtract-before-you-add/SKILL.md`](./skills/qk-principle-subtract-before-you-add/SKILL.md) |
| `qk-principle-test-behavior-not-implementation` | 只断言外部可观察行为，保证破坏行为必挂、重构内部实现不挂 | [`skills/qk-principle-test-behavior-not-implementation/SKILL.md`](./skills/qk-principle-test-behavior-not-implementation/SKILL.md) |
| `qk-principle-type-system-discipline` | 用强类型封装业务语义、边界解析外部数据、编译期穷举变体，让非法状态无法表达 | [`skills/qk-principle-type-system-discipline/SKILL.md`](./skills/qk-principle-type-system-discipline/SKILL.md) |

## Agents

待补充。
