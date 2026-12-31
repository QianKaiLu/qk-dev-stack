### 清理过期 Worktree 与本地缓存（Worktree cleanup）

**本剧本会删除本地目录且没有代码评审兜底，每一步安全门禁都必须严格执行。**

1. **先记磁盘基线并列出真实列表**：先运行 `df -h /`；**始终以 `git worktree list` 为准**，绝不手写猜测路径，避免漏掉隐藏目录（如 `.claude/worktrees/`、`.cursor/worktrees/` 等）。
2. **逐项盘点状态**：对每个非主 worktree 检查：目录大小、对应分支是否已合入目标基线（如 `main` / `origin/HEAD`）、是否有未提交的已追踪改动（`git status`）或未追踪文件，以及是否仍有正在进行的任务或活跃会话依赖该目录。
3. **不可逆丢失必停下来确认**：
   - **干净 + 已合并 + 确认无活跃使用**：可以直接清理；
   - **含未提交改动（wip）或仍在使用中**：必须先展示 diff 或占用情况，经用户明确确认后才允许删除，绝不擅自清空。
4. **安全删除并回收引用**：逐路径执行 `git worktree remove --force <path>`（若残留被忽略的构建产物目录，确认路径准确后再清理），最后执行 `git worktree prune`（保留分支引用，不丢已提交的 commit）。
5. **按需清理大体积本地缓存（仅清用户未要求保留的）**：
   - iOS 模拟器冗余：`xcrun simctl delete unavailable`、检查旧 runtime（`xcrun simctl runtime list`）；
   - 构建与工具缓存：Xcode `DerivedData` / `iOS DeviceSupport`、包管理器缓存（pnpm / uv / brew 等），删除前先报出各自占用体积。
6. **复核空间**：再次运行 `df -h /` 核对释放空间并复查 `git worktree list`。

**交付**：清理前后 `df -h /` 与释放空间、已删除的 worktree 列表，以及每条保留项的一句话原因（未提交改动或仍在使用）。
