"""
347. Top K Frequent Elements (Medium)
https://leetcode.com/problems/top-k-frequent-elements/
題型：Hash Map + Heap

思路：用 Counter 數每個數字出現幾次，再用 most_common(k) 取出次數最多的 k 個，只留數字
複雜度：時間 O(n log k)、空間 O(n)（most_common(k) 內部用 heap 取前 k 個）
狀態：自己寫出
卡點：無
其他解法：
1. Bucket sort：
   count = Counter(nums)
   buckets = [[] for _ in range(len(nums) + 1)]  # buckets[c] = 出現 c 次的數字
   for x, c in count.items():
       buckets[c].append(x)
   res = []
   for c in range(len(nums), 0, -1):  # 從次數最多的桶往下拿
       for x in buckets[c]:
           res.append(x)
           if len(res) == k:
               return res
   為什麼可行：出現次數最多只有 n，用次數當索引分桶，從大到小拿就不用排序
   複雜度：時間 O(n)、空間 O(n)
"""

from collections import Counter


class Solution:
    def topKFrequent(self, nums, k):
        count = Counter(nums)
        return [item for item, _ in count.most_common(k)]


if __name__ == "__main__":
    sol = Solution()
    # 題目允許任意順序，比較前先排序
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sorted(sol.topKFrequent([1], 1)) == [1]
    assert sorted(sol.topKFrequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2)) == [1, 2]
    print("all passed")
