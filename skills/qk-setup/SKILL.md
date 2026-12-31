---
name: qk-setup
description: qk-dev-stack 本机环境挂载与项目初始化向导：按需将 skills 软链到本机各 Agent 工具目录、可选配置模型预算偏好，并对当前项目体检是否需要初始化文档体系或本地验收 skill。适用于 /qk-setup、“配置 qk-dev-stack”、“把 qk skill 挂载到本机”。
disable-model-invocation: true
---

# qk-setup

引导完成 `qk-dev-stack` 的本机环境挂载、可选模型预算偏好设置以及当前项目初始化体检。

## 1. 本机工具挂载（经用户确认后执行）

1. **检查本机托管方式与目录现状**：先检查是否使用 CC Switch（存在 `~/.cc-switch/skills/`），并探测本机常见全局 skill 目录（如 `~/.gemini/config/skills`、`~/.claude/skills`、`~/.agents/skills`、`~/.cursor/skills`），报告现状与已有同名冲突。
2. **若本机使用 CC Switch（优先走 CC Switch 托管）**：
   - 不要绕过 CC Switch 直接向 `~/.claude/skills` 或 `~/.gemini/config/skills` 手动软链，避免界面失管或同步冲突。
   - 优先将本仓库（`https://github.com/QianKaiLu/qk-dev-stack`）添加为 CC Switch 自定义仓库源安装到 `~/.cc-switch/skills/`，再按工具勾选分发。
   - **按工具控制常驻上下文消耗**：Claude Code / Cursor 识别 `disable-model-invocation: true`（不占常驻系统提示词 token），可按需放开勾选；Antigravity（`~/.gemini/config/skills/`）等未实现该字段的工具会把挂载目录里全部 skill 的 `name + description` 注入每轮系统提示词，**只勾选高频核心 skill**，将 23 条 `qk-principle-*` 留在 `~/.cc-switch/skills/` 不分发——`qk-mode` 仍可沿真实路径 `../qk-principle-*/SKILL.md` 按需读取。
   - 导入前核对 `~/.cc-switch/skills/` 下是否已有同名旧 skill，先处理冲突再启用；若通过 ZIP 方式拉取，检查 `scripts/*.sh` 的可执行位（`+x`）；本地改完仓库推送到 GitHub 后，记得在 CC Switch 刷新同步副本。
3. **若未使用 CC Switch（或用户明确要求直接软链）**：
   - 先让用户确认目标目录，未经确认不修改本机目录。
   - 优先使用附带脚本先做 `--dry-run` 预览，确认无误再执行实际软链：
     ```bash
     scripts/link-skills.sh --dry-run <目标目录>...
     scripts/link-skills.sh <目标目录>...
     # 卸载本仓软链：
     scripts/link-skills.sh --unlink <目标目录>...
     ```
     脚本只管理指向本仓库 `skills/` 的软链，遇到非本仓来源的同名文件或目录时自动跳过并报冲突，绝不静默覆盖。

## 2. 可选：模型与预算偏好

`qk-dev-stack` 默认所有角色**继承当前对话模型**（`inherit-parent`），仅在 `qk-arena` 等多路探索且环境允许时鼓励选用不同模型。只有当用户明确想调整预算或固定角色模型时，才走本步：

- 提供 3 档清晰取舍：**轻量省钱**（子代理统一偏快/轻量模型，默认少扇出）、**均衡默认**（继承主模型）、**重度探索**（多路/评审尽量跨模型）。
- 只使用当前环境已确认可用的模型名或 `inherit-parent`，不写入未验证的模型标识。
- 写入前向用户确认具体落盘位置（当前工具的个人规则文件或用户指定路径）。

## 3. 当前项目初始化体检（各问一次，不强推）

仅当在具体业务项目目录中运行时执行：

1. **文档体系检查**：检查项目是否存在 `docs/00-INDEX.md`（或已有项目文档目录）。若无，询问一次是否按需求规模运行 `/qk-project-docs` 初始化文档模板。
2. **本地验收能力检查**：检查项目是否存在本地验收 skill（如 `.agents/skills/verify-*/`、`.claude/skills/verify-*/`、`.cursor/skills/verify-*/`）或现成自动化驱动脚本。若无，询问一次是否运行 `/qk-create-verification-skill` 生成本地验收 skill。

用户选否即直接结束，不反复追问。汇报遵循 `qk-unslop`。
