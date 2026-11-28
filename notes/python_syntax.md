# Python 刷題語法速查表

每條後面的題號 = 第一次在這個 repo 出現的題目；`(尚未出現)` 表示還沒在任何題目用過。

## 基本

- `True` / `False`：布林值，開頭一定大寫（小寫 `true` 會 NameError）(0217)
  ```python
  return True
  ```

## 迴圈

- `enumerate(nums)`：同時拿到索引和值 (0001)
  ```python
  for i, x in enumerate(nums):  # i=0, x=nums[0] ...
  ```
- `range(a, b)`：產生 a 到 b-1 的整數，不含 b (尚未出現)
  ```python
  for j in range(i + 1, n):  # i+1, i+2, ..., n-1
  ```

## list

（尚無）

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

（尚無）

## collections

- `Counter(iterable)`：建立「元素 → 出現次數」的計數表，需 `from collections import Counter` (0242)
  ```python
  cnt = Counter("aab")  # Counter({'a': 2, 'b': 1})
  ```
- `cnt[k]`：取次數，key 不存在回 0，不會 KeyError (尚未出現)
  ```python
  cnt["z"]  # 0
  ```
- `cnt.most_common(n)`：取出現次數最多的前 n 個，回傳 `[(元素, 次數), ...]` (尚未出現)
  ```python
  Counter("aab").most_common(1)  # [('a', 2)]
  ```
- `Counter(s) == Counter(t)`：比較兩邊每個元素的次數是否完全相同 (0242)
  ```python
  return Counter(s) == Counter(t)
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
