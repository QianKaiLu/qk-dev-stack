---
name: qk-sync-dev-stack
description: 将本地或远端最新的 qk-dev-stack 仓库中的所有 skill 增量同步到本机 CC Switch 托管目录（~/.cc-switch/skills）与数据库（cc-switch.db），重名覆盖并保留已有开关状态。适用于 /qk-sync-dev-stack、“同步最新的 qk-dev-stack”、“把刚改的 skill 同步到 ccswitch”。
disable-model-invocation: true
---

# qk-sync-dev-stack

把 `qk-dev-stack` 仓库中最新的全部 skill 幂等同步到本机 CC Switch（`~/.cc-switch/skills/` 与 `~/.cc-switch/cc-switch.db`），重名直接覆盖更新，同时保留每个 skill 原有的各工具启用开关。

## 使用附带脚本同步

优先直接运行附带脚本（先 `--dry-run` 确认变更，再执行真实同步）：

```bash
# 默认路径为 /Users/qianqian/stock/qk-dev-stack（可用 --repo 或环境变量 QK_DEV_STACK_DIR 覆盖）
scripts/sync-to-ccswitch.py --dry-run
scripts/sync-to-ccswitch.py

# 本地刚改完尚未推送、跳过 git pull 直接同步：
scripts/sync-to-ccswitch.py --no-pull

# 如果仓库里重命名或删除了旧 skill，可加 --prune 一并清理上次由本仓库托管的残留项：
scripts/sync-to-ccswitch.py --prune
```

## 同步行为与安全边界

1. **先拉远端最新代码（除非传 `--no-pull`）**：在 `qk-dev-stack` 仓库执行 `git pull --ff-only`。若工作区有未提交改动或分叉导致无法快进，脚本会直接报错停下，不强行覆盖本地代码。
2. **只覆盖有变动的 skill**：按目录内容哈希比对，重名直接覆盖更新，保留脚本可执行权限（`+x`）；未变化的跳过不白写。
3. **保留既有开关状态**：
   - 已有记录只更新 `name`、`description`、`content_hash` 和 `updated_at`，**保留你在 CC Switch 里已勾好的各工具开关**；
   - 新增 skill 自动以 `local:<name>` 登记入库，各工具开关默认关闭，交由你在 CC Switch 界面按需勾选。
4. **绝不误删其他 `qk-*` skill**：通过 `~/.cc-switch/.qk-dev-stack-managed.json` 仅追踪本仓库同步过的列表；默认只报告已从仓库移除的残留项，仅在显式传 `--prune` 时清理。
5. **刷新提示**：若 CC Switch 桌面端正在运行且列表未立刻刷新，重启一次 CC Switch 即可看到新增或更新后的 skill。

汇报遵循 `qk-unslop`，给出本次新增、更新、跳过与（如有）残留项清单。
