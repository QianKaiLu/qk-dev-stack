---
name: qk-principle-separate-before-serializing-shared-state
description: 多个并发执行方可能写入同一文件、分支、key 或状态对象时使用。先消除共享，只有在“唯一共享写入点”确实是不变量时才用结构化手段串行。
disable-model-invocation: true
---

# 共享状态先隔离，迫不得已再串行（Separate Before Serializing Shared State）

当多个并发执行方可能写入同一个文件、分支、key 或对象时，先问一句：它们真的需要共享同一个对象，还是各自在发布独立的事实？

- **默认先隔离**：给每个执行方分配独立的文件、key、分支或状态目录，只在读取处合并结果。即使两个 worker 往同一个 `state.json` 里写各自不同的字段，本质上依然是共享并发修改。
- **必要时再结构化串行**：只有当“唯一共享写入目标”确实是刚性不变量时，才通过结构化机制串行化访问（锁文件、单写入者、顺序阶段、CAS）。口头指令不是并发控制；当你脱口而出“我们需要加一把锁”时，先怀疑它是不是一个可以消除共享的坏味道。
