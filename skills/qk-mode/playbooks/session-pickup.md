### 接手已有进度（Session pickup）

**你对“无缝续接点”负责：先读已有轨迹，不重复推倒重做。**

1. **定位前序记录**：优先使用用户指定的会话、分支、恢复笔记、决策日志（`qk-show-me-your-work`）或项目文档（`qk-project-docs` 的 `21-dev-progress.md` / `22-decisions.md`）；需要跨近期会话找回背景时结合 `qk-recall`。长对话记录交由只读子代理压缩提取时间线，不把原始长日志塞进主上下文（`qk-principle-guard-the-context-window`）。
2. **还原真实工作区状态**：核对当前分支、worktree、已落地提交（`git log`、`git diff`）、未提交改动与未完成待办。把前序清晰结论当作有效输入，克制“从零重新推演一遍”的冲动。
3. **对照已完成与待办，定出续接点**：明确哪些步骤已做完且无需重跑，精准定位从哪一步接着干。
4. **交棒给对应剧本**：根据剩余工作切换到 `feature`、`bug-fix`、`refactoring` 或 `qk-figure-it-out`，并在最终交付前按 `qk-principle-prove-it-works` 在真实产物上验证关键继承结论（不盲信历史口头声称）。

**交付**：前序停在何处、直接继承了哪些结论（理想情况下零重复劳动）、确切续接点及后续行动。
