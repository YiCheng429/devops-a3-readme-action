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
**最後更新時間（Asia/Taipei）：2026-12-11 22:18:39**

### 最新 5 筆 commit
- [`246e9ea`](https://github.com/YiCheng429/devops-a3-readme-action/commit/246e9ea) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-10 21:48）
- [`d267fdf`](https://github.com/YiCheng429/devops-a3-readme-action/commit/d267fdf) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-09 18:29）
- [`2511ade`](https://github.com/YiCheng429/devops-a3-readme-action/commit/2511ade) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-08 18:24）
- [`a636e59`](https://github.com/YiCheng429/devops-a3-readme-action/commit/a636e59) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-07 15:09）
- [`e411d3c`](https://github.com/YiCheng429/devops-a3-readme-action/commit/e411d3c) chore(readme): auto-update [skip ci] — github-actions[bot]（2026-12-06 14:39）

### Open issues
- [#1](https://github.com/YiCheng429/devops-a3-readme-action/issues/1) [PM] A3：用 GitHub Actions 自動更新 README
<!-- AUTO-UPDATE:END -->
