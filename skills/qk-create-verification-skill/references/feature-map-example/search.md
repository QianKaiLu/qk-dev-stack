# 搜索笔记

搜索功能允许用户按标题或正文查找笔记、打开命中结果，并区分“无匹配结果”与“搜索不可用”。

## 子功能

- `search-open`：从每个支持的浏览器入口打开搜索框。
- `search-match`：返回标题和正文匹配项且不改动笔记数据。
- `search-open-result`：点击搜索结果在编辑器中打开对应笔记。
- `search-empty`：无命中时展示完整空态。
- `search-clear`：清空关键词后恢复最近笔记视图。
- `search-cli`：从终端返回相同的匹配结果。

## 用户入口

- 点击浏览器工具栏的 `Search` 按钮。
- 焦点不在可编辑区域时，在浏览器按 `/`。
- 在终端运行 `notes search <query>`。

## 使用 control-notes 驱动

前置条件：

- Notes 在 `http://127.0.0.1:4173` 运行正常。
- 临时数据目录中存在 `Quarterly plan`（正文含 `Draft budget`）。
- `control-notes doctor` 返回预期的 URL 和数据目录。

- **工具栏入口**：点击 `Search`。运行 `control-notes browser click --role button --name "Search"`。弹出名为 `Search notes` 的对话框，焦点落在搜索框。
- **快捷键入口**：关闭对话框，将焦点切回页面并按 `/`。运行 `control-notes browser press --key "/"`。同样打开搜索对话框，页面中不插入斜杠字符。
- **标题匹配**：输入 `quarterly`。运行 `control-notes browser fill --role searchbox --name "Search notes" --value "quarterly"`。`Search results` 列表包含 `Quarterly plan`，不包含 `Grocery list`。
- **正文匹配**：将查询替换为 `budget`。运行 `control-notes browser fill --role searchbox --name "Search notes" --value "budget"`。`Quarterly plan` 仍可见并显示正文命中摘要。
- **打开结果**：点击 `Quarterly plan`。运行 `control-notes browser click --role link --name "Quarterly plan"`。对话框关闭，编辑器标题显示 `Quarterly plan`。
- **空态验证**：重新打开搜索并输入 `volcano`。运行 `control-notes browser fill --role searchbox --name "Search notes" --value "volcano"`。搜索完成后显示 `No matching notes`。
- **清空搜索**：点击 `Clear search`。运行 `control-notes browser click --role button --name "Clear search"`。搜索框清空，列表恢复为 `Recent notes`。
- **CLI 命中**：运行 `control-notes cli -- notes search "quarterly" --format json`。退出码为 `0`，stdout 返回包含 `Quarterly plan` 的单条对象数组。
- **CLI 未命中**：运行 `control-notes cli -- notes search "volcano" --format json`。退出码为 `0`，stdout 为 `[]`。
- **留存证据**：在命中状态下抓取证据。运行 `control-notes browser snapshot --aria --path artifacts/search/results.aria.txt` 与 `control-notes browser screenshot --path artifacts/search/results.png`。产物清晰呈现应用标识、查询词和 `Quarterly plan`。

## 注意事项

- 焦点在编辑器或搜索框内按 `/` 只会输入字符，不会触发快捷键。
- 搜索结果有短防抖延迟，应等待结果列表或空态出现，不要写死 `sleep`。
- 归档笔记默认排除，除非勾选 `Include archived`。
- CLI 默认输出面向人类阅读的格式，做稳定断言必须加 `--format json`。
- 打开某条结果会改变页面状态，验证下一个查询词前需重新打开搜索对话框。
