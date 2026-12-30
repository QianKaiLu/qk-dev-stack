---
name: qk-principle-migrate-callers-then-delete-legacy-apis
description: 引入新的内部 API 且旧调用方仍存在时使用。在同一波改动里迁移所有调用方并直接删除旧 API，不保留多余的兼容层。
disable-model-invocation: true
---

# 迁完调用方就删旧 API（Migrate Callers Then Delete Legacy APIs）

引入新的内部 API 替代旧接口时，在同一波改动中把全部调用方迁过去，并直接删掉旧 API，不要留长期并存的兼容层或转发壳。

- 同步更新测试以断言新契约，删除只保护重构前实现细节的旧测试。

**适用前提**：
- 没有外部不可控调用方依赖向后兼容。
- 项目能够承受协同的破坏性改动。
- 新 API 属于内部简化或重构目标的一部分。
