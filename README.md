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
**最後更新時間（Asia/Taipei）：2026-12-08 18:24:08**

### 最新 5 筆 commit
- [`a636e59`](https://github.com/YiCheng429/devops-a3-readme-action/commit/a636e59) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-07 15:09）
- [`e411d3c`](https://github.com/YiCheng429/devops-a3-readme-action/commit/e411d3c) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-06 14:39）
- [`1360310`](https://github.com/YiCheng429/devops-a3-readme-action/commit/1360310) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-05 14:51）
- [`a6837f8`](https://github.com/YiCheng429/devops-a3-readme-action/commit/a6837f8) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-04 21:14）
- [`7eeff3b`](https://github.com/YiCheng429/devops-a3-readme-action/commit/7eeff3b) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-03 18:35）

### Open issues
- [#1](https://github.com/YiCheng429/devops-a3-readme-action/issues/1) [PM] A3：用 GitHub Actions 自動更新 README
<!-- AUTO-UPDATE:END -->
