---
name: qk-sync-dev-stack
description: 将本地或远端最新的 qk-dev-stack 仓库中的所有 skill 增量同步到本机 CC Switch 托管目录（~/.cc-switch/skills）、数据库（cc-switch.db）及各工具软链目录，重名覆盖并按策略自动分发。适用于 /qk-sync-dev-stack、“同步最新的 qk-dev-stack”、“把刚改的 skill 同步到 ccswitch”。
disable-model-invocation: true
---

# qk-sync-dev-stack

把 `qk-dev-stack` 仓库中最新的全部 skill 幂等同步到本机 CC Switch（`~/.cc-switch/skills/` 与 `~/.cc-switch/cc-switch.db`），并按数据库开关自动把软链同步到各已安装工具的 skills 目录。

## 使用附带脚本同步

优先直接运行附带脚本（可先 `--dry-run` 预览，再执行真实同步）：

```bash
# 常规同步：git pull --ff-only → 增量覆盖 ~/.cc-switch/skills → 同步各工具软链
scripts/sync-to-ccswitch.py --dry-run
scripts/sync-to-ccswitch.py

# 本地刚改完尚未推送、跳过 git pull 直接同步：
scripts/sync-to-ccswitch.py --no-pull

# 按默认策略批量重置本仓库所有 skill 的各工具开关并刷新软链：
scripts/sync-to-ccswitch.py --apply-default-enables

# 仓库里删除或重命名过旧 skill 时，一并清理残留及对应软链：
scripts/sync-to-ccswitch.py --prune
```

## 默认分发策略与安全边界

1. **先拉远端最新代码（除非传 `--no-pull`）**：执行 `git pull --ff-only`。若工作区有未提交改动或无法快进，直接报错停止，不强行覆盖本地代码。
2. **只覆盖有变动的 skill**：按目录内容哈希比对，重名直接覆盖更新，保留脚本可执行权限（`+x`）；未变化的跳过不白写。
3. **跨工具默认开关策略**（新增 skill 自动应用；已有 skill 默认保留你在 CC Switch 里手动调过的开关，除非传 `--apply-default-enables`）：
   - **Claude Code（`~/.claude/skills`）与 dsh（`~/.dsh/skills`）**：原生支持 `disable-model-invocation: true`，**全部开启并软链**（零常驻系统提示词 token 占用）；
   - **Antigravity（`~/.gemini/config/skills`）、Codex（`~/.codex/skills`）、Gemini CLI（`~/.gemini/skills`）**：仅开启**非 `qk-principle-*` 的工作流/工具 skill**，23 条 `qk-principle-*` 留在 `~/.cc-switch/skills/` 不分发（`qk-mode` 仍可沿 `../qk-principle-*/SKILL.md` 按需读取）。
4. **防误删、防覆盖冲突**：只清理指向 `~/.cc-switch/skills/` 的软链，遇到非 CC Switch 管理的同名实体目录/软链自动跳过报 conflict；通过 `~/.cc-switch/.qk-dev-stack-managed.json` 仅追踪本仓库托管项，绝不误删其他 `qk-*` skill。
5. **刷新提示**：若 CC Switch 桌面端正在运行且列表未立刻刷新，重启一次 CC Switch 即可看到最新开关与列表。

汇报遵循 `qk-unslop`，给出本次新增、更新、跳过与各工具软链变化统计。
