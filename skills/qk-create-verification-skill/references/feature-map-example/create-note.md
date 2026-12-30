# 新建笔记

新建笔记允许用户通过浏览器或 CLI 保存带标题的笔记、取消未完成的草稿，并在另一个用户视角确认笔记已持久化。

## 子功能

- `create-open`：从每个浏览器入口打开空白编辑器。
- `create-save`：持久化保存标题和正文。
- `create-cancel`：放弃未保存的浏览器草稿。
- `create-cli`：从终端创建同等结构的笔记。

## 用户入口

- 点击浏览器工具栏中的 `New note` 按钮。
- 焦点不在可编辑输入框时，在浏览器按 `n`。
- 在终端运行 `notes create --title <title> --body <body>`。

## 使用 control-notes 驱动

前置条件：

- Notes 在 `http://127.0.0.1:4173` 运行正常。
- 当前不存在标题为 `Release checklist` 的笔记。
- `control-notes doctor` 返回预期的 URL 和临时数据目录。

- **打开编辑器**：点击 `New note`。运行 `control-notes browser click --role button --name "New note"`。页面出现名为 `Note editor` 的表单，焦点落在 `Title` 输入框。
- **输入内容**：填写标题和正文。运行 `control-notes browser fill --role textbox --name "Title" --value "Release checklist"` 与 `control-notes browser fill --role textbox --name "Body" --value "Tag and publish"`。`Save note` 按钮变为可点击。
- **保存笔记**：点击 `Save note`。运行 `control-notes browser click --role button --name "Save note"`。状态提示变为 `Note saved`，标题显示为 `Release checklist`。
- **确认持久化**：回到笔记列表再重新打开。运行 `control-notes browser click --role link --name "All notes"` 与 `control-notes browser click --role link --name "Release checklist"`。编辑器完整展示保存后的标题和正文。
- **取消草稿**：新建笔记输入 `Discard me` 后点 `Cancel`。运行 `control-notes browser click --role button --name "New note"`、`control-notes browser fill --role textbox --name "Title" --value "Discard me"` 与 `control-notes browser click --role button --name "Cancel"`。返回列表且不存在 `Discard me`。
- **CLI 入口**：通过终端创建第二条笔记。运行 `control-notes cli -- notes create --title "CLI note" --body "Created from terminal" --format json`。退出码为 `0`，stdout 包含新笔记 ID 与标题。
- **留存证据**：在 `All notes` 列表确认两条笔记都在。运行 `control-notes browser snapshot --aria --path artifacts/create-note/list.aria.txt` 与 `control-notes browser screenshot --path artifacts/create-note/list.png`。产物同时显示 `Release checklist` 和 `CLI note`。

## 注意事项

- 焦点在输入框内按 `n` 只会输入字母，不会打开新编辑器。
- 保存时会自动裁剪标题首尾空格，应断言渲染后的标题而非草稿输入值。
- 仅凭 `Note saved` 提示不足以证明落盘，必须回到列表重新打开确认。
- 清理数据时删除 `Release checklist` 和 `CLI note`，但保留 `artifacts/create-note/` 下的证据产物。
