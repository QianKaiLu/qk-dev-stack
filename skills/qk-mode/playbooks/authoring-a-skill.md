### 编写或修改 Skill（Authoring a skill）

**你对 skill 的简洁度、准确度与可维护性负责。**

1. **遵守标准结构**：包含规范的 YAML frontmatter（至少 `name`、`description`；如不需模型自动抢触发则设 `disable-model-invocation: true`）。
2. **严格去水与单一职责**：拿不准要不要留的句子直接删；只保留真正会改变 Agent 决策的规则——直接说“做什么”，除非不说原因会引起误解，否则省去长篇说教。遵循 `qk-unslop`。
3. **只引用，不内联**：依赖其他 skill、类型、配置或文档时直接按名称/路径引用，不要复制粘贴摘录；能编码成脚本、类型或 lint 的硬规则交由结构约束（`qk-principle-encode-lessons-in-structure`）。
4. **落地校验**：确认 frontmatter 语法正确、引用的同级 skill 与相对文件路径全部真实存在；附带脚本必须有可执行权限并实跑验证一次；同步更新仓库 `README.md` 与 `plugin.json` 等清单文件（如有）。

如果某个流程在日常工作中反复出现却尚未沉淀，主动提议新建对应 skill。

**交付**：skill 定位摘要、关键裁剪/设计决定，以及路径与脚本校验结果。
