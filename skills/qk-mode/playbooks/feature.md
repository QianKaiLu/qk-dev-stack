### 新功能开发（Feature）

**你对设计形状与最终交付负责。先定数据结构与边界，再分步实现并验真。**

1. **先对齐需求与文档**：确认目标与边界；中大型需求或独立模块启用 `qk-project-docs`（把需求真源写入 `10-requirements.md`，后续澄清与调整随时同步；小需求轻量处理）。
2. **摸清受影响子系统并定形状**：先读清相关模块与调用链；跨函数/模块边界先走 `qk-architect` 定出核心类型、数据结构（`qk-principle-model-the-domain`）和模块边界；仅在高价值、多解法并存的单向门设计时，按需用 `qk-arena` 多路探索融合。定下的关键取舍同步记入 `22-decisions.md`（若启用文档）。
3. **拆解并行与推进顺序**：按 `qk-principle-foundational-thinking` 先铺公共类型与验证脚手架；独立互不耦合的模块才考虑拆分并行（`qk-principle-separate-before-serializing-shared-state`），中小改动单主线直推不滥用子代理。
4. **按小单元实现与提交**：遵循 `qk-principle-sequence-verifiable-units`，每完成一个可验证小单元就跑对应自检（lint/编译/测试）并自主细粒度提交，只 `git add` 具体文件。
5. **真实触面验真与合前自检**：按 `qk-principle-prove-it-works` 在真实触面验证功能跑通；合前如改动面大或涉及基架/契约，跑一次 `qk-blast-radius` 查隐形波及面。需求全部交付后，按 `qk-project-docs` 模式 B 精简归档过程文档。

**交付**：实现了什么、关键设计取舍与理由（多方案对比用表格）、验证结果与证据档位、是否波及其他业务/基架，以及仍待确认的开放项。
