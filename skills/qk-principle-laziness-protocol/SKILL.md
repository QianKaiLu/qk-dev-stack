---
name: qk-principle-laziness-protocol
description: 重构、评估 diff 大小，或手痒想增加新抽象、新分层、多处透传信号时使用。默认偏向删代码与能解决问题的最小改动。
disable-model-invocation: true
---

# 懒惰协议（Laziness Protocol）

重构、评估改动范围或准备引入新抽象层时，偏向删除代码，优先选能解决问题的最小改动。

- **收口决策**：同一个判断不要在多处重复计算。把它收敛到一个唯一真相源背后，往下只传递简单的结果标记。
- **最小化 diff**：做能解决问题的最小改动。更少的代码行数胜过“看起来优雅”的样板封装。
