# Python 刷題語法速查表

每條後面的題號 = 第一次在這個 repo 出現的題目；`(尚未出現)` 表示還沒在任何題目用過。

## 基本

- `True` / `False`：布林值，開頭一定大寫（小寫 `true` 會 NameError）(0217)
  ```python
  return True
  ```
- `len(x)`：取得 list、字串、dict 等的長度 (0242)
  ```python
  if len(s) != len(t):
  ```
- `x *= y`：等同 `x = x * y`，`+=`、`-=` 同理 (0238)
  ```python
  right *= nums[i]
  ```
- `a // b`：整數除法（無條件捨去到較小的整數），`/` 會得到 float (0238)
  ```python
  7 // 2  # 3；7 / 2 = 3.5
  ```
- `a if 條件 else b`：一行的 if-else 運算式 (0238)
  ```python
  prod if x == 0 else 0
  ```
- `and` / `or` / `not`：邏輯運算，`or` 只要一個成立就是 True（不是 `||`、`&&`）(0036)
  ```python
  if v in rows[r] or v in cols[c] or v in boxes[b]:
  ```

## 迴圈

- `enumerate(nums)`：同時拿到索引和值 (0001)
  ```python
  for i, x in enumerate(nums):  # i=0, x=nums[0] ...
  ```
- `range(a, b)`：產生 a 到 b-1 的整數，不含 b (0347)
  ```python
  for j in range(i + 1, n):  # i+1, i+2, ..., n-1
  ```
- `range(a, b, -1)`：第三個參數是步長，-1 代表倒著走，從 a 到 b+1（不含 b）(0347)
  ```python
  for c in range(n, 0, -1):  # n, n-1, ..., 1
  ```
- `range(n - 1, -1, -1)`：從最後一個索引倒著走到索引 0（終點要寫 -1 才會包含 0）(0238)
  ```python
  for i in range(n - 1, -1, -1):  # n-1, ..., 1, 0
  ```
- `continue`：跳過這一輪剩下的程式，直接進下一輪 (0036)
  ```python
  if v == ".":
      continue
  ```
- `_`：用不到的變數慣例寫成 `_` (0347)
  ```python
  for item, _ in count.most_common(k):  # 不需要次數
  ```

## list

- `[0] * n`：建立長度 n、全部為 0 的 list (0049)
  ```python
  count = [0] * 26
  ```
- `lst.append(x)`：把 x 加到 list 尾端 (0049)
  ```python
  groups[key].append(s)
  ```
- `list(iterable)`：轉成 list，例如把 `d.values()` 轉成真正的 list (0049)
  ```python
  return list(groups.values())
  ```
- `tuple(lst)`：轉成 tuple；tuple 不可變、可 hash，能當 dict key，list 不行 (0049)
  ```python
  key = tuple(count)
  ```
- `[運算式 for x in iterable]`：list comprehension，一行建立新 list (0347)
  ```python
  [item for item, _ in count.most_common(k)]  # 只取元素
  ```
- `[[] for _ in range(n)]`：建立 n 個獨立的空 list（不能寫 `[[]] * n`，那會是同一個 list 的 n 份參照）(0347)
  ```python
  buckets = [[] for _ in range(len(nums) + 1)]
  ```
- `lst.count(x)`：數 x 在 list 裡出現幾次，O(n) (0238)
  ```python
  zeros = nums.count(0)
  ```
- `grid[r][c]`：二維 list 取第 r 列、第 c 行 (0036)
  ```python
  v = board[r][c]
  ```

## dict

- `{}`：建立空 dict (0001)
  ```python
  seen = {}
  ```
- `d[k] = v`：新增或覆蓋 key 的值 (0001)
  ```python
  seen[x] = i
  ```
- `k in d`：檢查 key 是否存在，O(1) (0001)
  ```python
  if need in seen:
  ```
- `d.values()`：取出所有 value（要當 list 用需再包 `list()`）(0049)
  ```python
  list(groups.values())
  ```
- `d.items()`：同時取出 key 和 value (0347)
  ```python
  for x, c in count.items():
  ```
- `d.get(k, 0)`：取值，key 不存在時回傳預設值 0，不會 KeyError (0242)
  ```python
  count[c] = count.get(c, 0) + 1
  ```

## set

- `set()`：建立空 set（注意 `{}` 是空 dict，不是空 set）(0217)
  ```python
  seen = set()
  ```
- `s.add(x)`：加入元素，重複加入不會變 (0217)
  ```python
  seen.add(x)
  ```
- `x in s`：檢查元素是否存在，O(1) (0217)
  ```python
  if x in seen:
  ```

## 字串

- `''.join(iterable)`：把字元（字串）串接成一個字串 (0049)
  ```python
  ''.join(sorted("bca"))  # 'abc'
  ```
- `ord(c) - ord('a')`：把小寫字母轉成 0~25 的索引 (0049)
  ```python
  count[ord(c) - ord('a')] += 1
  ```

## collections

- `Counter(iterable)`：建立「元素 → 出現次數」的計數表，需 `from collections import Counter` (0242)
  ```python
  cnt = Counter("aab")  # Counter({'a': 2, 'b': 1})
  ```
- `cnt[k]`：取次數，key 不存在回 0，不會 KeyError (尚未出現)
  ```python
  cnt["z"]  # 0
  ```
- `cnt.most_common(n)`：取出現次數最多的前 n 個，回傳 `[(元素, 次數), ...]` (0347)
  ```python
  Counter("aab").most_common(1)  # [('a', 2)]
  ```
- `Counter(s) == Counter(t)`：比較兩邊每個元素的次數是否完全相同 (0242)
  ```python
  return Counter(s) == Counter(t)
  ```
- `defaultdict(list)`：key 不存在時自動建立預設值（這裡是空 list），需 `from collections import defaultdict` (0049)
  ```python
  groups = defaultdict(list)
  groups[key].append(s)  # 不用先檢查 key 在不在
  ```

## 排序

- `sorted(x)`：回傳排序好的新 list，原本的不變；可用在字串等任何 iterable (0242)
  ```python
  sorted("bca")  # ['a', 'b', 'c']
  ```
- `lst.sort()`：原地排序，回傳 None（不要寫 `lst = lst.sort()`）(0217)
  ```python
  nums.sort()
  ```
- `reverse=True`：由大到小排序，`sorted` 和 `.sort()` 都能用 (尚未出現)
  ```python
  sorted(nums, reverse=True)
  ```
- `key=lambda ...`：自訂排序依據 (尚未出現)
  ```python
  pairs.sort(key=lambda p: p[1])  # 依第二個元素排序
  ```
