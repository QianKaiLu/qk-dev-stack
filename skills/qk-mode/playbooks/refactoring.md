### 保行为重构（Refactoring）

**你对既有契约负责：结构改变，外部行为绝不变。**（与加行为的 `feature`、改错误行为的 `bug-fix` 严格区分。）

重构中若顺带发现真 bug 或缺失功能，拆分出来另行处理，先守住现有契约交付结构改造。大规模跨模块重写直接转交 `qk-figure-it-out`，本剧本用于聚焦到中等规模的重构。

1. **先钉死现有行为契约**：先梳理受影响模块的现有行为，用表征测试、快照或等价校验脚手架把现状钉住，再动结构；仅靠编译和 lint 通过不算钉住行为。
2. **明确重构要解决的结构病灶**：按 `qk-principle-model-the-domain` 指明要消除哪些散落分支或非法状态；原本局部清晰朴素的代码不要硬抽。
3. **勾勒目标形态**：按 `qk-principle-foundational-thinking` 与 `qk-principle-redesign-from-first-principles` 说清目标模块、类型与调用图；跨函数/模块边界先过 `qk-architect`。
4. **先减后加**：按 `qk-principle-subtract-before-you-add` 与 `qk-principle-laziness-protocol`，先删死代码、折叠单调用方转发层、清冗余校验，再落新形态；臆测性“顺手美化”一律回退。
5. **小步保绿推进，迁完即删旧 API**：每步保持契约校验通过；内部接口调整按 `qk-principle-migrate-callers-then-delete-legacy-apis` 同一波迁完调用方并删旧 API，不留双轨兼容壳；重命名后必扫字符串、配置与文档引用。
6. **验真与收益复核**：按 `qk-principle-prove-it-works` 证明外部行为未变，并按 `qk-principle-minimize-reader-load` 复核——**如果这次重构没有在任何地方真正降低读者心智负担，直接回退**。
7. **有序细粒度提交**：遵循 `qk-principle-sequence-verifiable-units`，按“删减 → 结构调整 → 收尾清理”分步提交。

**交付**：改变了什么结构、用什么契约钉住、等价性验证证据、读者心智负担降低了哪一块，以及确认未夹带新行为。
