"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/
題型：Hash Map

思路：用 dict 記「數字 → 位置」，每次檢查 target - x 有沒有看過
複雜度：時間 O(n)、空間 O(n)
狀態：看提示
卡點：一開始寫成 seen[x]，應為 seen[need]，造成 KeyError
"""

class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, x in enumerate(nums):
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    print("all passed")
