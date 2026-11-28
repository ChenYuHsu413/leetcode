# LeetCode 練習紀錄

重新複習演算法的解題紀錄（Python 3）。

## 關於這個 repo

這是我重新複習演算法、準備面試的刷題紀錄，語言是 Python 3。

所有解法都是我自己手寫、並在 LeetCode 上通過的。卡住時會請 Claude 給分層提示，總表的「狀態」欄會如實標記是「自己寫出」、「看提示」還是「看解答」。

建檔、補齊註解與複雜度、撰寫測試、更新總表與複習排程由 Claude Code 負責，所以 commit 裡會出現 `Co-Authored-By: Claude`。

工作流：

- `/log`：寫完一題後記錄（建檔、測試、更新總表、commit）
- `/review`：列出今天到期要複習的題目
- [`notes/python_syntax.md`](notes/python_syntax.md)：跟著題目累積的 Python 語法速查表

## 檔名規則

`solutions/{4 位數題號}_{snake_case 題名}.py`，例如 `0001_two_sum.py`。新題目從 `templates/solution_template.py` 複製。

## 狀態定義

- **自己寫出**：沒看任何提示獨立完成
- **看提示**：看了提示（題型、關鍵想法）後完成
- **看解答**：看了解答才完成

## 複習規則

- 狀態不是「自己寫出」→ 下次複習 = 記錄日 + 2 天，通過後 + 7 天
- 狀態是「自己寫出」→ 下次複習 = 記錄日 + 7 天

## 題目總表

| 題號 | 題目 | 難度 | 題型 | 日期 | 狀態 | 下次複習 |
|------|------|------|------|------|------|----------|
| 0001 | Two Sum | Easy | Hash Map | 2026-11-28 | 看提示 | 2026-11-30 |
| 0036 | Valid Sudoku | Medium | Hash Set | 2026-11-28 | 看解答 | 2026-11-30 |
| 0049 | Group Anagrams | Medium | Hash Map | 2026-11-28 | 看提示 | 2026-11-30 |
| 0217 | Contains Duplicate | Easy | Hash Set | 2026-11-28 | 自己寫出 | 2026-12-05 |
| 0238 | Product of Array Except Self | Medium | Prefix Product | 2026-11-28 | 看提示 | 2026-11-30 |
| 0242 | Valid Anagram | Easy | Hash Map | 2026-11-28 | 看提示 | 2026-11-30 |
| 0347 | Top K Frequent Elements | Medium | Hash Map + Heap | 2026-11-28 | 自己寫出 | 2026-12-05 |
