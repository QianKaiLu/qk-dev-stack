---
name: qk-typescript-best-practices
description: TypeScript 类型与工程最佳实践速查表。阅读或编辑 .ts / .tsx 文件时使用。
paths: ["**/*.ts", "**/*.tsx"]
disable-model-invocation: true
---

# qk-typescript-best-practices

优先遵循 `qk-principle-type-system-discipline`。

| 规则 | 要点 |
| --- | --- |
| 判别联合（Discriminated unions） | 用字面量判别字段（如 `kind`）建模变体，让不可能的状态无法表达；不写一堆可选字段的松散对象 |
| 品牌类型（Branded types） | 用 `& { readonly __brand: "X" }` 封装同底层但不同业务语义的基础类型，在边界校验一次；品牌只由真实校验的 type guard 产出，绝不用 `as` 强转 |
| 构造式建模（Constructive modeling） | 从结构本身让非法值无法构造：`[T, ...T[]]` 表达非空、`[T, T][]` 表达成对、`start + durationMs` 表达非负区间，而不是事后靠运行时判空 |
| 最小全类型（Simplest total type） | 当所有操作对空数组都安全时保持 `T[]`；只有在宽松类型逼出 `!`、强转或“不可能发生”的 throw 时，才收紧成 `NonEmpty<T>` |
| `unknown` 替代 `any` | 所有外部数据一律用 `unknown`，收窄后再用 |
| 优先 Schema 推导 | 手写逐字段 type guard 前，先用仓库已有的运行时校验库（如 Zod）并从 schema 推导类型（`z.infer`），不维护会漂移的平行定义 |
| 禁用裸 `as` 强转 | 每个 `as` 都是潜在运行时崩溃点，仅在校验通过后才允许断言 |
| 收窄优先级 | 判别联合 `switch` > `in` 运算符 > `typeof`/`instanceof` > 自定义 type guard > `as` |
| 诚实的 Type Guard | type guard 必须真正校验所宣称的条件，撒谎的 guard 比 `as` 更危险；命名为 `isX` 或 `hasX` |
| 穷举检查 | 在 `default` 分支写入 `const _exhaustive: never = x;`，新增变体时由编译器直接报错 |
| `satisfies` 替代 `as` | 既校验结构又保留字面量类型，不把类型放宽 |
| 边界校验 | 数据入边界时解析一次为领域类型，`Record<string, unknown>` 止步于边界，内部信任类型（见 `qk-principle-boundary-discipline`） |
| 从 Schema 派生类型 | 新建接口前优先使用 `Pick` / `Omit` / `Parameters` / `ReturnType` / `Awaited` / `typeof`（为强解耦传输层刻意独立建模时除外） |
| 对象参数 | 多参数或可选参数用对象传参自解释顺序；每帧渲染、词法分析等热路径除外 |
| 真实测试 | 能直接跑就不 mock；优先用框架真实测试原语（含资源释放检查），只在本地确实无法运行的外部依赖处 mock |
| 结构化日志 | 用带追踪 ID 和上下文的结构化日志，生产代码不留裸 `console.log` |

完整代码示例见 [`references/patterns.md`](references/patterns.md)。
