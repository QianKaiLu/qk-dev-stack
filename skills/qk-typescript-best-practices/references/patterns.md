# TypeScript 实践代码示例

对应 `SKILL.md` 中各条规则的代码范例。底层原则与语言无关，详见 `qk-principle-type-system-discipline` 与 `qk-principle-boundary-discipline`。

## 品牌类型（Branded types）

给语义不同的基础类型包品牌，在边界校验一次，内部直接信任：

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* 内部直接信任 */
}
```

统一采用 `readonly __brand: "X"` 形态，不另造新约定。

## 判别联合（Discriminated unions）

用字面量字段区分变体，让矛盾状态在类型上无法构造：

```ts
// 避免：布尔 + 可选字段允许矛盾组合
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };

// 推荐：只存在合法状态
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

## 构造式建模（Constructive modeling）

用合法部件拼出类型，替代散落的运行时检查：

```ts
type NonEmpty<T> = [T, ...T[]];

function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}

const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;

// 偶数成对
type Pairs<T> = [T, T][];

// 避免用注释维护 start <= end，直接用 start + durationMs
type TimeRange = { start: Date; durationMs: number };
```

## 最小全类型（Simplest total type）

不要盲目收紧所有类型：所有操作在空数组上都安全时保持 `T[]`；只有在宽松类型逼出 `!`、`arr[0] as T` 或无意义 throw 时，再收紧输入为 `NonEmpty<T>`（或放宽返回值为 `T | undefined`）：

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0);

function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

## `unknown` 替代 `any`

外部数据（RPC、JSON.parse、postMessage、IPC、文件内容、环境变量、数据库行）一律标为 `unknown`，收窄后再用：

```ts
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // 编译器已校验访问合法
  }
}
```

## 优先用 Schema 推导，禁用裸 `as`

优先使用仓库已有的 schema 库统一管校验和类型，不额外为单个 guard 引入新依赖：

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

## 穷举检查（Exhaustiveness）

```ts
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}
```

## `satisfies` 替代 `as`

既校验约束又保留精确字面量类型：

```ts
const config = { theme: "dark", cols: 3 } satisfies Config;
```

## 对象参数（Object args）

```ts
// 推荐：顺序无关、自解释（热路径除外）
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```
