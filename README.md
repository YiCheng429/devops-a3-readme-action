# devops-a3-readme-action

DevOps Assignment 3：用 **GitHub Actions** 自動更新 README。

- 作者：張奕誠（YiCheng429）
- PM Issue（專案管理 / 需求追蹤）：<https://github.com/YiCheng429/devops-a3-readme-action/issues/1>
- Workflow：[`.github/workflows/update-readme.yml`](.github/workflows/update-readme.yml)
- 更新腳本：[`scripts/update_readme.py`](scripts/update_readme.py)

## 運作方式

| 觸發條件 | 說明 |
|---|---|
| `schedule` | 每天 00:00 UTC（台北時間 08:00）自動執行 |
| `workflow_dispatch` | 在 Actions 頁面手動按 **Run workflow** |
| `push` | 推送到 `main`（README.md 本身的變更除外，避免無限迴圈） |

Workflow 會執行 `scripts/update_readme.py`，改寫下方兩個標記之間的內容，
再用 `secrets.REPO_TOKEN`（fine-grained PAT，Contents: Read and write）commit 並 push 回 repo。
**標記以外的內容不會被動到。**

## 自動更新區塊

<!-- AUTO-UPDATE:START -->
_尚未執行過 workflow；第一次成功執行後，這裡會被自動取代。_
<!-- AUTO-UPDATE:END -->
