# LeetCode 練習 repo 規則

語言：Python 3。註解一律用繁體中文。

## 檔案

- 解題檔放 `solutions/`，檔名 `{4位數題號}_{snake_case英文題名}.py`，例如 `0217_contains_duplicate.py`
- 格式照 `templates/solution_template.py`，docstring 欄位依序：
  1. 題名(難度)：`{題號}. {英文題名} ({難度})`
  2. 連結：`https://leetcode.com/problems/{slug}/`
  3. 題型
  4. 思路
  5. 複雜度
  6. 狀態
  7. 卡點
  8. 其他解法

## 主解法

- 一律放使用者自己寫的 code：不改寫、不優化、不改變數名、保留使用者原本的註解
- 唯一允許的修改：把 LeetCode 預設的 `class Solution(object):` 與型別說明 docstring
  （`:type nums: List[int]`、`:rtype: bool` 之類）去掉，統一成 `class Solution:`

## 其他解法

- 只寫在 docstring 的「其他解法」欄位，不另外寫成可執行的 class / method
- 每個解法寫：解法摘要或程式碼、為什麼可行（一句話）、時間/空間複雜度
- 沒有其他解法就寫「無」

## 狀態

只有三種：`自己寫出` / `看提示` / `看解答`

## 複習規則（README 總表「下次複習」欄）

- 狀態不是「自己寫出」→ 下次複習 = 記錄日 + 2 天，通過後 + 7 天
- 狀態是「自己寫出」→ 下次複習 = 記錄日 + 7 天

## README 總表

- 每題一列，依題號排序；已存在的題目只更新那一列，不重複新增
- 「日期」欄是最近一次記錄日

## 語法速查表（`notes/python_syntax.md`）

- 主解法或其他解法用到速查表還沒有的語法 → 補進對應類別，附一行用途說明、小範例，並標上題號，例如 `(0242)`
- 速查表裡標 `(尚未出現)` 的語法第一次被用到 → 把標註改成該題題號
- 與該題解題檔放在同一個 commit

## Git

- commit 訊息格式：`{4位數題號}: {英文題名}`
- remote 只有 `origin`（GitHub），不要另外建立 remote
- `/log` commit 後，測試全過才 `git push origin main`
- 只允許一般 push：禁止 force push（`--force`、`--force-with-lease`），禁止改寫已推送的歷史（amend、rebase、filter-branch 等）
- push 失敗就停下來回報錯誤訊息，不要自己 pull、merge、rebase 或處理衝突
